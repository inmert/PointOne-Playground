# Jetson setup

Tested on a Jetson Orin Nano Developer Kit, L4T R39.2.1, kernel `6.8.12-1021-tegra`.

Do steps 1 and 2 **before** plugging in the puck.

## 1. Turn off ModemManager

It inspects new serial devices and may send them modem commands. Point One's
[Linux guide](https://docs.pointonenav.com/docs/smart-antenna/linux) also says to disable it.

```bash
sudo systemctl disable --now ModemManager
```

Skip this only if the Jetson uses a cellular modem. To undo it, use `enable --now`.

## 2. Install the USB driver

NVIDIA's kernel does not include the CH341 driver that the puck's CH340 chip needs.
This script builds it from the matching Linux source and installs it:

```bash
./scripts/install-ch341-jetson.sh
```

Run it again after a kernel update.

## 3. Plug in the puck

`lsusb` should show `1a86:7523`, and `/dev/ttyUSB0` should exist. If the USB-C port does not
detect it, turn the plug over or use a USB-A port.

## 4. Client and Python tools

Same as [WSL](setup-wsl.md#client), without the usbipd steps.
