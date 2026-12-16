# Windows setup

Follows Point One's [Windows guide](https://docs.pointonenav.com/docs/smart-antenna/windows).

## Client

1. Install Visual Studio Build Tools with the "Desktop development with C++" workload.
2. In the repo folder, clone the client and create its config:

   ```powershell
   git clone https://github.com/PointOneNav/ntrip-example.git
   Copy-Item config\ntrip.example.json ntrip-example\config.json
   ```

3. Edit `ntrip-example\config.json`: add your NTRIP username and password, and set
   `serial_port` to the puck's port, such as `COM6`. Device Manager lists it under
   Ports (COM & LPT) as `USB-SERIAL CH340`.
4. Open Developer Command Prompt for VS, go to the repo folder, then build and run:

   ```
   cd ntrip-example
   cl /EHsc /std:c++17 /O2 ntrip_client.cpp ws2_32.lib
   ntrip_client.exe config.json
   ```

If the repo is in OneDrive, `config.json` may be synced there even though git ignores it.

## Python tools

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e .
```
