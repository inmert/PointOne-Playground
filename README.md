# PointOne-Playground

Experiments with a GNSS antenna puck on Windows.

## Device

- USB serial adapter: CH340 (Windows driver already present), seen as COM6
- 115200 baud, NMEA output once per second
- Firmware (from `$PAIR020`): `AG3335A_V3.2.2.AG3335_20260128`, an Airoha AG3335A chip
- No FusionEngine messages seen, so `fusion-engine-client` is installed but not used yet
- Exact product model and RTK support are not confirmed

## Setup

    py -3.12 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt

## Use

    .\.venv\Scripts\python.exe monitor.py --seconds 60
    .\.venv\Scripts\python.exe probe_serial.py COM6

`monitor.py` shows fix status, position and signal. `probe_serial.py` finds the baud rate.
Only one program can have the COM port open at a time.
