"""Parse the NMEA sentences the puck sends."""
from __future__ import annotations

from dataclasses import dataclass

QUALITY = {
    0: "no fix",
    1: "GPS",
    2: "DGPS",
    4: "RTK fixed",
    5: "RTK float",
    6: "dead reckoning",
}


@dataclass(frozen=True)
class Fix:
    """One position report (GGA). Position fields are None when there is no fix."""

    time_utc: str
    latitude: float | None
    longitude: float | None
    altitude_m: float | None
    quality: int
    satellites: int
    hdop: float | None
    correction_age_s: float | None
    station_id: str

    @property
    def quality_name(self) -> str:
        return QUALITY.get(self.quality, str(self.quality))

    @property
    def is_rtk_fixed(self) -> bool:
        return self.quality == 4


def split_sentence(line: str) -> list[str] | None:
    """Return the fields of a sentence, or None if it is malformed or fails its checksum."""
    if not line.startswith("$") or "*" not in line:
        return None
    body, _, given = line[1:].partition("*")
    checksum = 0
    for char in body.encode("ascii", "replace"):
        checksum ^= char
    try:
        if checksum != int(given[:2], 16):
            return None
    except ValueError:
        return None
    return body.split(",")


def _degrees(value: str, hemisphere: str) -> float | None:
    """Convert NMEA (d)ddmm.mmmm to signed decimal degrees."""
    if not value or not hemisphere:
        return None
    minutes_start = value.index(".") - 2
    degrees = int(value[:minutes_start]) + float(value[minutes_start:]) / 60
    return -degrees if hemisphere in "SW" else degrees


def _number(value: str) -> float | None:
    return float(value) if value else None


def parse_gga(fields: list[str]) -> Fix | None:
    """Build a Fix from the fields of a GGA sentence, or None for any other sentence."""
    if not fields[0].endswith("GGA") or len(fields) < 15:
        return None
    return Fix(
        time_utc=fields[1],
        latitude=_degrees(fields[2], fields[3]),
        longitude=_degrees(fields[4], fields[5]),
        altitude_m=_number(fields[9]),
        quality=int(fields[6] or 0),
        satellites=int(fields[7] or 0),
        hdop=_number(fields[8]),
        correction_age_s=_number(fields[13]),
        station_id=fields[14],
    )


def parse_gsv(fields: list[str]) -> dict[tuple[str, str, str], int]:
    """Return {(constellation, satellite, signal id): C/N0 in dB-Hz} from a GSV sentence."""
    if not fields[0].endswith("GSV"):
        return {}
    return {
        (fields[0][:2], fields[i], fields[-1]): int(fields[i + 3])
        for i in range(4, len(fields) - 4, 4)
        if fields[i + 3]
    }
