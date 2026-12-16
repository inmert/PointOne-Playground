# PointOne-Playground

Experiments with the Point One USB-C Smart Antenna (Puck). Each use case lives
in its own folder and reads the same position reports, whether they come from
a recorded file or a live receiver.

## Start with a recording

Use Python 3.10+ in a virtual environment. From the repository root:

```sh
python -m pip install -e .
python scripts/experiment.py list
python experiments/fix-quality/main.py --file tests/fixtures/synthetic.nmea
```

The synthetic sample contains six reports, three of them RTK fixed. File input
does not open a serial port or network connection.

## Choose a use case

| Experiment | Question |
| --- | --- |
| [Fix quality](experiments/fix-quality/) | What fraction of reports are RTK fixed? |
| [Stationary height](experiments/stationary-height/) | How much does altitude vary while the antenna stays put? |

[Create another experiment](experiments/README.md) with
`python scripts/experiment.py new path-logger`. This creates files only.

## Connect a live antenna

Set up [Windows](docs/setup-windows.md), [WSL](docs/setup-wsl.md) or
[Jetson](docs/setup-jetson.md). Point One's [NTRIP client](https://github.com/PointOneNav/ntrip-example)
owns the USB port and forwards receiver output over TCP.

```text
Antenna <-- USB --> ntrip_client <-- Internet --> Point One
                         |
                         +-- TCP :5000 --> monitor and experiments
```

If the client is already running, leave it running. Otherwise start it from
`ntrip-example/` with `.\ntrip_client.exe config.json` on Windows or
`./ntrip_client config.json` on Linux. Use a separate terminal at the repo root
for the reader. Keep the TCP feed on a trusted network because it includes position data.

| Task | Command |
| --- | --- |
| Inspect the running feed | `puck-monitor --tcp localhost --hide-position` |
| Inspect a remote feed | `puck-monitor --tcp base-orin` |
| Save a local CSV | `puck-monitor --tcp localhost --csv data/walk.csv` |
| Read a raw NMEA log | `puck-monitor --file data/walk.log` |
| Inspect USB with the client stopped | `puck-monitor` |
| Check baud rates with the client stopped | `puck-probe` |

## Where things belong

| Path | Purpose |
| --- | --- |
| [experiments/](experiments/) | One question, entry point and README per use case |
| [src/puck/](src/puck/) | Shared NMEA parsing, input sources and device tools |
| [data/](data/) | Private recordings, exports and field notes, ignored by Git |
| [config/](config/) | Example configuration only. Keep real credentials local |
| [docs/](docs/README.md) | Hardware, platform setup and troubleshooting |
| [scripts/](scripts/) | Project and machine setup utilities |
| [tests/](tests/) | Offline checks and synthetic input |
| `ntrip-example/` | Separate vendor checkout with its own Git history and local config |

Run the offline unit tests with `python -m unittest discover -s tests`.
