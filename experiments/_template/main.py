"""{{title}}. Replace this summary with the question being tested."""
import argparse

from puck.source import add_source_arguments, fixes, source_options


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_source_arguments(parser, required=True)
    args = parser.parse_args()

    for fix in fixes(**source_options(args)):
        # fix.latitude, fix.longitude and fix.altitude_m are None when there is no fix.
        print(fix.time_utc, fix.quality_name, fix.satellites, "satellites")


if __name__ == "__main__":
    main()
