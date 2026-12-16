"""What this experiment does, in one line."""
import argparse

from puck.source import add_source_arguments, fixes, source_options


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_source_arguments(parser)
    args = parser.parse_args()

    for fix in fixes(**source_options(args)):
        # fix.latitude, fix.longitude and fix.altitude_m are None when there is no fix.
        print(fix.quality_name, fix.satellites, "satellites", "centimeter-level" if fix.is_rtk_fixed else "")


if __name__ == "__main__":
    main()
