"""Shared code for reading the Point One USB-C Smart Antenna (Puck)."""
from puck.nmea import Fix, parse_gga
from puck.source import fixes, read_lines

__all__ = ["Fix", "fixes", "parse_gga", "read_lines"]
