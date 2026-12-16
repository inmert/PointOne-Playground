# Stationary height

How repeatable is the reported altitude with the antenna held still?
Keep the mount fixed throughout a session. Record sky visibility and session
length so repeat measurements are comparable.

```sh
python experiments/stationary-height/main.py --file tests/fixtures/synthetic.nmea
python experiments/stationary-height/main.py --tcp localhost --seconds 300
```

Choose one input. The summary uses only finite altitude values with RTK-fixed
quality and needs at least two. It reports the included count, peak-to-peak
range, population standard deviation and median absolute deviation in centimeters.
A stable result alone cannot establish absolute accuracy.

**Synthetic check:** Three usable heights out of six reports. The range is
2.00 cm, standard deviation 0.82 cm and median absolute deviation 1.00 cm.
