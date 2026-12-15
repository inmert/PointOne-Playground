"""Show live fix status, position and satellite signal from an NMEA receiver.

Usage: python monitor.py [--port COM6] [--baud 115200] [--seconds 30] [--version]

--version sends the Quectel $PQTMVERNO query, which reads the firmware version
and changes no settings. Nothing else is ever written to the device.
"""
import argparse
import time

import serial

FIX = {"0": "no fix", "1": "GNSS", "2": "DGNSS", "4": "RTK fixed", "5": "RTK float", "6": "dead reckoning"}


def checksum(body):
    calc = 0
    for char in body.encode("ascii", "replace"):
        calc ^= char
    return calc


def parse(line):
    """Return the fields of a checksum-valid NMEA sentence, else None."""
    if not line.startswith("$") or "*" not in line:
        return None
    body, _, given = line[1:].partition("*")
    try:
        if checksum(body) != int(given[:2], 16):
            return None
    except ValueError:
        return None
    return body.split(",")


def degrees(value, hemisphere):
    if not value:
        return None
    dot = value.index(".")
    result = int(value[:dot - 2]) + float(value[dot - 2:]) / 60
    return -result if hemisphere in "SW" else result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", default="COM6")
    ap.add_argument("--baud", type=int, default=115200)
    ap.add_argument("--seconds", type=float, default=30)
    ap.add_argument("--version", action="store_true")
    args = ap.parse_args()

    ser = serial.Serial()
    ser.port, ser.baudrate, ser.timeout = args.port, args.baud, 0.5
    ser.dtr = ser.rts = False
    signals = {}  # (constellation, satellite, signal id) -> C/N0 in dB-Hz, since the last GGA
    with ser:
        if args.version:
            ser.write(f"$PQTMVERNO*{checksum('PQTMVERNO'):02X}\r\n".encode())
        end = time.monotonic() + args.seconds
        while time.monotonic() < end:
            fields = parse(ser.readline().decode("ascii", "replace").strip())
            if not fields:
                continue
            kind = fields[0]
            if kind.startswith("P"):
                print("device:", ",".join(fields))
            elif kind.endswith("GSV"):
                # Groups of (id, elevation, azimuth, C/N0), then a trailing signal id.
                for i in range(4, len(fields) - 4, 4):
                    if fields[i + 3]:
                        signals[kind[:2], fields[i], fields[-1]] = int(fields[i + 3])
            elif kind.endswith("GGA"):
                lat, lon = degrees(fields[2], fields[3]), degrees(fields[4], fields[5])
                position = f"{lat:.7f}, {lon:.7f}, alt {fields[9]} m" if lat is not None else "-"
                best = max(signals.values(), default=0)
                print(f"{fields[1]} UTC | {FIX.get(fields[6], fields[6])} | used {fields[7]} sats | "
                      f"hearing {len({key[:2] for key in signals})}, best {best} dB-Hz | {position}", flush=True)
                signals.clear()


if __name__ == "__main__":
    main()
