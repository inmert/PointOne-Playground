# Hardware

Official pages: [overview](https://docs.pointonenav.com/docs/smart-antenna),
[Windows](https://docs.pointonenav.com/docs/smart-antenna/windows),
[Linux](https://docs.pointonenav.com/docs/smart-antenna/linux),
[macOS](https://docs.pointonenav.com/docs/smart-antenna/mac),
[Android](https://docs.pointonenav.com/docs/smart-antenna/android)

| | |
|---|---|
| Device | Point One USB-C Smart Antenna (Puck), with a fixed cable |
| USB chip | CH340 serial converter, USB ID `1a86:7523` |
| Receiver | Airoha AG3335A, firmware `AG3335A_V3.2.2.AG3335_20260128` |
| Serial | 115200 baud, NMEA, one position per second |
| Corrections | NTRIP, `truertk.pointonenav.com:2101`, mountpoint `AUTO` |

## Fix quality

The GGA sentence reports one of these, right after the longitude and its `E` or `W`:

| Value | Meaning |
|---|---|
| 0 | No fix |
| 1 | Standard GPS |
| 2 | DGPS |
| 5 | RTK float: using corrections, not yet centimeter-level |
| 4 | RTK fixed: centimeter-level |

RTK needs open sky and a constant stream of corrections. It is not a one-time activation,
so it is lost indoors or when the client stops.
