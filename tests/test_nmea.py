import unittest

from puck.nmea import parse_gga, parse_gsv, split_sentence


def sentence(body):
    checksum = 0
    for char in body.encode():
        checksum ^= char
    return f"${body}*{checksum:02X}"


class NmeaTest(unittest.TestCase):
    def test_rtk_float_gga(self):
        # Example values from Point One's smart antenna overview page.
        line = sentence("GNGGA,212418.000,3745.250501,N,12224.942773,W,5,21,0.83,10.5,M,-23.157,M,1.0,1056")
        fix = parse_gga(split_sentence(line))
        self.assertAlmostEqual(fix.latitude, 37.754175, places=6)
        self.assertAlmostEqual(fix.longitude, -122.415713, places=6)
        self.assertEqual((fix.quality_name, fix.satellites), ("RTK float", 21))
        self.assertEqual((fix.correction_age_s, fix.station_id), (1.0, "1056"))
        self.assertFalse(fix.is_rtk_fixed)

    def test_gga_without_fix(self):
        fix = parse_gga(split_sentence("$GNGGA,214017.086,,,,,0,00,99.99,,M,,M,,*47"))
        self.assertIsNone(fix.latitude)
        self.assertEqual(fix.quality, 0)

    def test_rejects_bad_sentences(self):
        for line in ("", "noise", "$GNGGA,1*00", "$GNGGA,1*", "$GNGGA,1*ZZ"):
            self.assertIsNone(split_sentence(line), line)

    def test_gsv_skips_satellites_without_signal(self):
        fields = split_sentence("$GPGSV,1,1,02,14,,,17,22,,,25,1*" + sentence("GPGSV,1,1,02,14,,,17,22,,,25,1")[-2:])
        self.assertEqual(parse_gsv(fields), {("GP", "14", "1"): 17, ("GP", "22", "1"): 25})
        empty = split_sentence(sentence("GPGSV,1,1,01,14,47,062,,1"))
        self.assertEqual(parse_gsv(empty), {})


if __name__ == "__main__":
    unittest.main()
