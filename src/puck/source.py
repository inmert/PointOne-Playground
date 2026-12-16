"""Read NMEA from a recording, a TCP feed, or a serial port."""
from __future__ import annotations

import argparse
import socket
import time
from collections.abc import Iterator
from pathlib import Path

import serial
from serial.tools import list_ports

from puck.nmea import Fix, parse_gga, split_sentence

USB_ID = (0x1A86, 0x7523)  # CH340 USB-serial chip inside the puck
BAUD = 115200
TCP_PORT = 5000  # tcp_port in the ntrip-example config


def find_port() -> str:
    """Return the serial port of the first connected CH340 device."""
    for port in list_ports.comports():
        if (port.vid, port.pid) == USB_ID:
            return port.device
    raise SystemExit("No puck found on USB. See docs/troubleshooting.md.")


def open_serial(port: str, baud: int = BAUD, timeout: float = 0.5) -> serial.Serial:
    device = serial.Serial()
    device.port, device.baudrate, device.timeout = port, baud, timeout
    device.dtr = device.rts = False
    device.open()
    return device


def _serial_chunks(port: str) -> Iterator[bytes]:
    with open_serial(port) as device:
        while True:
            yield device.read(device.in_waiting or 1)


def _tcp_chunks(address: str) -> Iterator[bytes]:
    host, _, port = address.partition(":")
    with socket.create_connection((host, int(port or TCP_PORT)), timeout=5) as sock:
        sock.settimeout(0.5)
        while True:
            try:
                chunk = sock.recv(4096)
            except TimeoutError:
                yield b""
                continue
            if not chunk:
                return
            yield chunk


def read_lines(
    tcp: str | None = None,
    port: str | None = None,
    seconds: float | None = None,
    recording: Path | None = None,
) -> Iterator[str]:
    """Read a file once at full speed, or stream live NMEA for up to `seconds`.

    Without a source, retain the monitor's serial auto-detection behavior.
    """
    if recording is not None:
        if tcp is not None or port is not None or seconds is not None:
            raise ValueError("Recordings cannot be combined with live input or a time limit.")
        with Path(recording).open(encoding="ascii", errors="replace") as stream:
            for line in stream:
                yield line.strip()
        return

    if tcp is not None and not tcp.strip() or port is not None and not port.strip():
        raise ValueError("An explicit source must not be empty.")
    chunks = _tcp_chunks(tcp) if tcp else _serial_chunks(port or find_port())
    end = None if seconds is None else time.monotonic() + seconds
    buffer = b""
    for chunk in chunks:
        buffer += chunk
        *lines, buffer = buffer.split(b"\n")
        for line in lines:
            yield line.decode("ascii", "replace").strip()
        if end is not None and time.monotonic() >= end:
            return


def fixes(**source) -> Iterator[Fix]:
    """Yield each position report. Takes the same arguments as read_lines."""
    for line in read_lines(**source):
        fields = split_sentence(line)
        fix = parse_gga(fields) if fields else None
        if fix:
            yield fix


def add_source_arguments(parser: argparse.ArgumentParser, *, required: bool = False) -> None:
    group = parser.add_mutually_exclusive_group(required=required)
    group.add_argument(
        "--file", dest="recording", type=Path, metavar="PATH",
        help="read a raw NMEA log once, without accessing hardware or TCP",
    )
    group.add_argument("--tcp", metavar="HOST[:PORT]", help="read from a running ntrip_client")
    group.add_argument("--port", help="direct serial port, only when the client is stopped")
    parser.add_argument("--seconds", type=float, help="limit live input to this many seconds")


def source_options(args: argparse.Namespace) -> dict:
    if args.recording is not None:
        if args.seconds is not None:
            raise SystemExit("--seconds is only for live input. Omit it when using --file.")
        if not args.recording.is_file():
            raise SystemExit(f"Recording not found: {args.recording}")
        return {"recording": args.recording}
    return {"tcp": args.tcp, "port": args.port, "seconds": args.seconds}
