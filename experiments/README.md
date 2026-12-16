# Experiments

Run all commands from the repository root with the Python package installed.
Each experiment has a `main.py` and a short README. The catalog reads the first
heading in each README, so new experiments appear without editing a registry.

```sh
python scripts/experiment.py list
python scripts/experiment.py new path-logger
```

The second command copies the [template](_template/) into `experiments/path-logger/`.
It refuses to overwrite an existing folder. Describe the question, edit the code,
then choose one input:

| Source | Example | Behavior |
| --- | --- | --- |
| Recording | `--file tests/fixtures/synthetic.nmea` | Read raw NMEA once, as fast as possible, then exit |
| Client | `--tcp localhost --seconds 60` | Listen to the running client for a minute |
| Direct USB | `--port COM6 --seconds 60` | Use the serial port only when the client is stopped |

For Linux serial input use a device path such as `/dev/ttyUSB0`. For a remote
client use `--tcp HOST:PORT`. Without `--seconds`, live input continues until
interrupted or disconnected. File input cannot be combined with a time limit.

## Keep it reproducible

1. Start offline with the synthetic sample, then use a completed raw recording.
2. Keep use-case logic in the experiment. Share reusable parsers and input
   handling in [src/puck](../src/puck/) and add offline checks in [tests](../tests/).
3. Store private files by session under [data/](../data/README.md). Include the
   configuration and acceptance criteria in the experiment README without credentials.
4. Record the measured result separately from any expected or synthetic values.
