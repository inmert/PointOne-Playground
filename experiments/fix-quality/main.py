"""Measure the share of position reports at each fix quality."""
import argparse
from collections import Counter

from puck.source import add_source_arguments, fixes, source_options


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_source_arguments(parser, required=True)
    args = parser.parse_args()
    counts = Counter()
    try:
        for fix in fixes(**source_options(args)):
            counts[fix.quality_name] += 1
    except KeyboardInterrupt:
        pass

    total = sum(counts.values())
    if not total:
        raise SystemExit("No valid GGA reports. Check the selected input.")
    print(f"{total} GGA reports")
    for label, count in counts.most_common():
        print(f"{label:16} {count:6}  {count / total:6.1%}")


if __name__ == "__main__":
    main()
