# WSL setup

Follows Point One's [Linux guide](https://docs.pointonenav.com/docs/smart-antenna/linux).
Tested with Ubuntu on WSL 2.

## Pass the puck through from Windows

WSL cannot see USB devices on its own. Install
[usbipd-win](https://github.com/dorssel/usbipd-win) (tested with 5.3.0), then in PowerShell:

```powershell
usbipd list                        # find the bus ID of USB-SERIAL CH340, such as 2-4
usbipd bind --busid 2-4            # once, as administrator
usbipd attach --wsl --busid 2-4    # after every replug or WSL restart
```

The bus ID changes with the USB port. While attached, the puck disappears from Windows.
`usbipd detach --busid 2-4` gives it back.

## Client

```bash
sudo apt update && sudo apt install -y build-essential git python3-venv
sudo usermod -aG dialout $USER     # then open a new terminal
git clone https://github.com/PointOneNav/ntrip-example.git
install -m 600 config/ntrip.example.json ntrip-example/config.json
nano ntrip-example/config.json     # add your NTRIP username and password
cd ntrip-example && make
./ntrip_client config.json
```

The puck is normally `/dev/ttyUSB0`.

## Python tools

```bash
python3 -m venv .venv && . .venv/bin/activate
python -m pip install -e .
```
