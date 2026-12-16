# Troubleshooting

| Symptom | Cause and fix |
|---|---|
| `Permission denied` on `/dev/ttyUSB0` | Join the `dialout` group, then open a new terminal. Avoid `sudo`, which leaves log files owned by root. |
| `Error opening serial port` on Windows | `serial_port` must be a COM port, not `/dev/ttyUSB0`. Or another program has the port open. |
| No `/dev/ttyUSB0` in WSL | Run `usbipd attach` again. It is needed after every replug or WSL restart. |
| `lsusb` shows the puck, but there is no `/dev/ttyUSB0` | The CH341 driver is missing. See [Jetson setup](setup-jetson.md). |
| `No data received for 30s` and no `Sending GGA` lines | The puck is not sending data. See below. |
| Stuck on standard GPS | Needs open sky. Look for 20 or more satellites and several signals at 40+ dB-Hz, and allow 5 to 10 minutes. |
| Stuck on RTK float | Move away from walls and trees, and check that corrections are still arriving. |
| HTTP 401 | Wrong NTRIP username, password or mountpoint. |

## The puck is detected but sends nothing

A working puck sends data every second, even indoors with no satellites. To check, stop the
client and run `puck-probe`. If every speed shows 0 bytes:

1. Unplug the puck and leave it alone for **at least 30 minutes**.
2. On Linux, make sure ModemManager is off.
3. Plug it back in and run `puck-probe` again.

This happened on 2026-12-15, after the puck was first plugged into a Jetson with ModemManager
running. Short replugs, a 10-minute power-off and USB resets did not help. It worked again
after about 30 minutes. The cause is not confirmed.

## Keep the puck safe

- Let only `ntrip_client` write to the puck.
- Only one program can use the serial port. Everything else should read from TCP port 5000.
- The client's TCP feed has no password, and other computers on the network may be able to
  read your position from it. Set `tcp_port` to `0` to turn it off.
