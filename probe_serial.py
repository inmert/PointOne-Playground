"""Listen on a serial port at several baud rates and report what is heard.

Receive-only: never writes to the device.
Usage: python probe_serial.py COM6 [seconds_per_baud]
"""
import re
import sys
import time

import serial

BAUDS = [460800, 115200, 921600, 230400, 57600, 38400, 9600]
NMEA = re.compile(rb"\$([A-Z0-9,.\-]+[^*\r\n]*)\*([0-9A-Fa-f]{2})")


def valid_nmea(data):
    out = []
    for body, checksum in NMEA.findall(data):
        calc = 0
        for byte in body:
            calc ^= byte
        if calc == int(checksum, 16):
            out.append("$" + body.decode("ascii", "replace"))
    return out


def listen(port, baud, seconds):
    ser = serial.Serial()
    ser.port, ser.baudrate, ser.timeout = port, baud, 0.2
    # Keep control lines released so opening the port is less likely to reset the device.
    ser.dtr = ser.rts = False
    with ser:
        data = bytearray()
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            data += ser.read(4096)
    return bytes(data)


def main():
    port = sys.argv[1]
    seconds = float(sys.argv[2]) if len(sys.argv) > 2 else 4
    for baud in BAUDS:
        data = listen(port, baud, seconds)
        nmea = valid_nmea(data)
        print(f"{baud}: {len(data)} bytes, {len(nmea)} valid NMEA, "
              f"{data.count(b'.1')} FusionEngine sync, {data.count(bytes([0xD3, 0x00]))} RTCM-like")
        if data:
            print("   head:", data[:80])
        for line in nmea[:12]:
            print("  ", line)


if __name__ == "__main__":
    main()
