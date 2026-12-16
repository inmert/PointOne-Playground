# Fix quality

What share of valid GGA reports is RTK fixed? Use this to compare antenna
placements or correction availability with the same reporting cadence.

```sh
python experiments/fix-quality/main.py --file tests/fixtures/synthetic.nmea
python experiments/fix-quality/main.py --tcp localhost --seconds 120
```

Choose one input. The summary counts every parsed GGA report, including
no-fix reports. It measures sample share. Gaps in reception are absent from
the denominator, so this does not measure elapsed uptime.

**Synthetic check:** Six reports, of which three are RTK fixed (50%).
The other three are one each of no fix, GPS and RTK float.
