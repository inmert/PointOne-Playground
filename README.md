# PointOne-Playground

Experiments with the Point One USB-C Smart Antenna (Puck) on Windows and WSL.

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

Fill in the NTRIP username and password in its config file. Never commit them.

### Windows

Needs Visual Studio Build Tools with "Desktop development with C++".
In Developer Command Prompt for VS, with `serial_port` set to `COM6` in `config.json`:

    cd ntrip-example
    cl /EHsc /std:c++17 /O2 ntrip_client.cpp ws2_32.lib
    ntrip_client.exe config.json

### WSL

WSL cannot see USB devices until they are passed through with
[usbipd-win](https://github.com/dorssel/usbipd-win). While attached to WSL, the puck
disappears from Windows. `usbipd list` shows the bus ID.

    usbipd bind --busid <id>                (admin PowerShell, once)
    usbipd attach --wsl --busid <id>        (after each plug-in)

Then in WSL, with `serial_port` set to `/dev/ttyUSB0` in `config.linux.json`:

    sudo usermod -aG dialout $USER          (once, then restart WSL)
    cd ntrip-example && make
    ./ntrip_client config.linux.json

## Diagnostics without corrections

    py -3.12 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe monitor.py --seconds 60

`monitor.py` shows fix status and signal. `probe_serial.py` finds the baud rate.
Only one program can have the port open at a time.
