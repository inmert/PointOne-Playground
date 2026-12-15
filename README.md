# PointOne-Playground

Experiments with the Point One USB-C Smart Antenna (Puck) on WSL (Ubuntu).

Official guides: [overview](https://docs.pointonenav.com/docs/smart-antenna),
[Windows](https://docs.pointonenav.com/docs/smart-antenna/windows),
[Linux](https://docs.pointonenav.com/docs/smart-antenna/linux)

## Device

- 115200 baud, NMEA output, COM6 on this laptop (CH340 USB serial)
- Firmware (from `$PAIR020`): `AG3335A_V3.2.2.AG3335_20260128`
- GGA fix quality: 0 none, 1 GPS, 2 DGPS, 4 RTK fixed, 5 RTK float

## RTK client

Clone Point One's client into this folder (git ignores it):

    git clone https://github.com/PointOneNav/ntrip-example.git

WSL cannot see USB devices until they are passed through with
[usbipd-win](https://github.com/dorssel/usbipd-win) (tested with 5.3.0). While attached
to WSL, the puck disappears from Windows. `usbipd list` shows the bus ID (2-4 here).

In Windows PowerShell:

    usbipd bind --busid 2-4             (as administrator, once)
    usbipd attach --wsl --busid 2-4     (after each plug-in or WSL restart)

In WSL:

    sudo usermod -aG dialout $USER      (once, then restart WSL)
    cd ntrip-example && make

Create `config.json` there from the [Linux guide](https://docs.pointonenav.com/docs/smart-antenna/linux),
with `serial_port` set to `/dev/ttyUSB0` and your NTRIP username and password. Never commit it. Then:

    ./ntrip_client config.json
## Windows diagnostics without corrections

    py -3.12 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe monitor.py --seconds 60

`monitor.py` shows fix status and signal. `probe_serial.py` finds the baud rate.
Only one program can have the port open at a time.
