"""Listen on the puck's serial port at several baud rates. Receive-only."""
from __future__ import annotations

import argparse
import time

from puck.nmea import split_sentence
from puck.source import find_port, open_serial

BAUDS = [115200, 460800, 921600, 230400, 57600, 38400, 9600]


def listen(port: str, baud: int, seconds: float) -> bytes:
    data = b""
    with open_serial(port, baud, timeout=0.2) as device:
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            data += device.read(4096)
    return data


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", help="serial port (default: find the puck)")
    parser.add_argument("--seconds", type=float, default=4, help="time to listen at each speed")
    args = parser.parse_args()
    port = args.port or find_port()
    for baud in BAUDS:
        data = listen(port, baud, args.seconds)
        lines = data.decode("ascii", "replace").splitlines()
        valid = sum(split_sentence(line.strip()) is not None for line in lines)
        print(f"{port} at {baud}: {len(data)} bytes, {valid} valid NMEA sentences")


if __name__ == "__main__":
    main()
