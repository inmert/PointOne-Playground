# PointOne-Playground

A place to try out use cases for the Point One USB-C Smart Antenna (Puck), a GNSS
receiver that can reach centimeter-level (RTK) accuracy with Point One's corrections.

## How it fits together

```
puck --USB--> ntrip_client <--internet--> Point One corrections
                   |
                   +--TCP port 5000--> puck-monitor and your experiments
```

`ntrip_client` is Point One's own [ntrip-example](https://github.com/PointOneNav/ntrip-example).
It is the only program that should write to the puck. Everything in this repo only reads.

## Quick start

1. Set up your computer: [Windows](docs/setup-windows.md), [WSL](docs/setup-wsl.md) or
   [Jetson](docs/setup-jetson.md).
2. Start the client from the `ntrip-example` folder and leave it running:
   `./ntrip_client config.json` (Windows: `.\ntrip_client.exe config.json`).
3. In a second terminal with the Python environment active, watch the fix:

   ```
   puck-monitor --tcp localhost
   ```

Outside with a clear view of the sky, the fix should go from `GPS` to `RTK float` to
`RTK fixed`. Only `RTK fixed` is centimeter-level.

## Layout

| Path | Contents |
|---|---|
| `src/puck/` | Shared code: NMEA parsing, live reading, `puck-monitor`, `puck-probe` |
| `experiments/` | One folder per use case. Start from [`_template`](experiments/README.md) |
| `config/` | Example client config, without a login |
| `docs/` | Hardware notes, setup guides, [troubleshooting](docs/troubleshooting.md) |
| `scripts/` | Machine setup scripts |
| `tests/` | Unit tests: `python -m unittest discover -s tests` |
| `ntrip-example/` | Your clone of Point One's client. Ignored by git |
| `data/` | Your recordings. Ignored by git, because they contain your location |

## Tools

| Command | Use |
|---|---|
| `puck-monitor --tcp localhost` | Live fix, satellites and signal, through the running client |
| `puck-monitor --tcp base-orin` | The same, from another computer on the network |
| `puck-monitor` | Straight from USB, when the client is not running |
| `puck-monitor --tcp localhost --csv data/walk.csv` | Also record every fix |
| `puck-probe` | Check for data at common baud rates, when the client is not running |

Add `--hide-position` before sharing output.
