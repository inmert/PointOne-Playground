"""Show live fix quality, position and signal strength, and optionally record them to CSV."""
from __future__ import annotations

import argparse
import csv
from collections import Counter
from dataclasses import asdict, fields as dataclass_fields
from pathlib import Path

from puck.nmea import QUALITY, Fix, parse_gga, parse_gsv, split_sentence
from puck.source import add_source_arguments, read_lines, source_options


def describe(fix: Fix, signals: dict, hide_position: bool) -> str:
    if fix.latitude is None or fix.longitude is None:
        position = "no position"
    elif hide_position:
        position = "position hidden"
    else:
        position = f"{fix.latitude:.8f}, {fix.longitude:.8f}, {fix.altitude_m} m"
    age = "none" if fix.correction_age_s is None else f"{fix.correction_age_s:.0f} s"
    return (
        f"{fix.time_utc} UTC | {fix.quality_name:9} | {fix.satellites:2} sats | "
        f"best signal {max(signals.values(), default=0)} dB-Hz, "
        f"{sum(v >= 40 for v in signals.values())} at 40+ | corrections {age} | {position}"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_source_arguments(parser)
    parser.add_argument("--csv", type=Path, help="also record every fix to this file")
    parser.add_argument("--hide-position", action="store_true", help="do not print coordinates")
    args = parser.parse_args()
    source = source_options(args)

    seen: Counter[int] = Counter()
    signals: dict = {}
    output = None
    if args.csv:
        if args.recording is not None and args.csv.exists() and args.csv.samefile(args.recording):
            parser.error("The CSV output must be different from the input recording.")
        args.csv.parent.mkdir(parents=True, exist_ok=True)
        output = args.csv.open("w", newline="", encoding="utf-8")
        writer = csv.DictWriter(output, [f.name for f in dataclass_fields(Fix)])
        writer.writeheader()
    try:
        for line in read_lines(**source):
            sentence = split_sentence(line)
            if not sentence:
                continue
            signals.update(parse_gsv(sentence))
            fix = parse_gga(sentence)
            if fix:
                print(describe(fix, signals, args.hide_position), flush=True)
                seen[fix.quality] += 1
                signals = {}
                if output:
                    writer.writerow(asdict(fix))
    except KeyboardInterrupt:
        pass
    finally:
        if output:
            output.close()
    if seen:
        print("Reports at each quality:", {QUALITY.get(q, q): n for q, n in seen.items()})
    else:
        print("No position messages received. See docs/troubleshooting.md.")


if __name__ == "__main__":
    main()
