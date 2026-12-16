"""Measure the repeatability of RTK-fixed altitude with the antenna stationary."""
import argparse
from math import isfinite
from statistics import median, pstdev

from puck.source import add_source_arguments, fixes, source_options


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_source_arguments(parser, required=True)
    args = parser.parse_args()
    heights = []
    reports = 0
    try:
        for fix in fixes(**source_options(args)):
            reports += 1
            height = fix.altitude_m
            if fix.is_rtk_fixed and height is not None and isfinite(height):
                heights.append(height)
    except KeyboardInterrupt:
        pass

    print(f"Usable RTK-fixed heights: {len(heights)} of {reports} reports")
    if len(heights) < 2:
        raise SystemExit("Need at least two RTK-fixed heights to measure variation.")
    center = median(heights)
    print(f"Peak-to-peak range: {100 * (max(heights) - min(heights)):.2f} cm")
    print(f"Standard deviation: {100 * pstdev(heights):.2f} cm")
    print(f"Median absolute deviation: {100 * median(abs(h - center) for h in heights):.2f} cm")


if __name__ == "__main__":
    main()
