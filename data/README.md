# Local experiment data

Group each capture by experiment and session, for example:

```text
data/
  stationary-height/
    YYYY-MM-DD-rooftop/
      receiver.log
      fixes.csv
      notes.md
```

Only this README is tracked in this directory. Use a new session name for each
capture. Leave an active client's log in place until it has closed.

- **Raw input:** `--file` accepts newline-delimited NMEA, including raw logs from the NTRIP client.
- **Export:** `puck-monitor --csv` writes a table of parsed fixes including coordinates.
  Use a new filename, since an existing export will be replaced. `--hide-position`
  hides console coordinates only.
- **Notes:** Record the mount, sky visibility, duration and configuration. Keep exact
  locations and raw measurements here. Share only reviewed summaries in experiment READMEs.

Git ignores these files, but OneDrive can still sync them. Use a folder outside
OneDrive if recordings must stay on this computer.
