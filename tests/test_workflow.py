"""Offline tests. Never connect to TCP, enumerate hardware or start an experiment."""
import argparse
import io
import shutil
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest.mock import patch

from puck.source import add_source_arguments, fixes, read_lines, source_options
from scripts.experiment import catalog, create

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "tests" / "fixtures" / "synthetic.nmea"


class RecordingTest(unittest.TestCase):
    def setUp(self):
        self.parser = argparse.ArgumentParser()
        add_source_arguments(self.parser, required=True)
        for name in ("find_port", "_serial_chunks", "_tcp_chunks"):
            guard = patch(f"puck.source.{name}", side_effect=AssertionError(name))
            guard.start()
            self.addCleanup(guard.stop)

    def test_offline_fixture(self):
        args = self.parser.parse_args(["--file", str(SAMPLE)])
        reports = list(fixes(**source_options(args)))
        self.assertEqual([f.quality for f in reports], [0, 1, 5, 4, 4, 4])
        heights = [f.altitude_m for f in reports if f.is_rtk_fixed]
        self.assertAlmostEqual(max(heights) - min(heights), 0.02)

    def test_no_default_or_mixed_inputs(self):
        for argv in ([], ["--file", str(SAMPLE), "--tcp", "localhost"],
                     ["--file", str(SAMPLE), "--seconds", "5"]):
            with self.subTest(argv=argv), redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                source_options(self.parser.parse_args(argv))
        with self.assertRaises(ValueError):
            list(read_lines(recording=SAMPLE, port="COM6"))
        with self.assertRaises(ValueError):
            list(read_lines(tcp=""))

    def test_missing_recording_never_falls_back_to_usb(self):
        with self.assertRaises(FileNotFoundError):
            list(read_lines(recording=SAMPLE.with_suffix(".missing")))


class TemplateTest(unittest.TestCase):
    def test_create_and_list(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copytree(ROOT / "experiments" / "_template", root / "_template")
            folder = create(root, "path-logger")
            self.assertEqual(list(catalog(root)), [("path-logger", "Path logger")])
            notes = folder / "README.md"
            self.assertIn("data/path-logger/", notes.read_text(encoding="utf-8"))
            notes.write_text("Keep these notes", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                create(root, "path-logger")
            self.assertEqual(notes.read_text(encoding="utf-8"), "Keep these notes")

    def test_reject_unsafe_names(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("../escape", "a/b", "_template", "CON", "com6", "a b", ""):
                with self.subTest(name=name), self.assertRaises(ValueError):
                    create(Path(tmp), name)


if __name__ == "__main__":
    unittest.main()
