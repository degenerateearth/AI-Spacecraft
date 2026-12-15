"""Exercise the same demo entry point as the public walkthrough."""

from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from ground_archive import DEMO_NOTICE

try:
    import PIL
except ImportError:
    PIL = None


class DemoTests(unittest.TestCase):
    @unittest.skipIf(PIL is None, "demo needs Pillow")
    def test_recovers_and_leaves_labeled_archive_without_overwrite(self):
        with TemporaryDirectory() as temp:
            output = Path(temp) / "new"
            args = [sys.executable, str(Path(__file__).with_name("demo.py")), str(output)]
            result = subprocess.run(args, capture_output=True, text=True, check=True)
            self.assertIn("Recovered missing segment", result.stdout)
            before = {p.name: p.read_bytes() for p in output.iterdir()}
            self.assertEqual(set(before), {"manifest.json", "image.jpg", "print.html"})
            record = json.loads(before["manifest.json"])
            self.assertEqual(record["provenance"], DEMO_NOTICE)
            self.assertIn(DEMO_NOTICE.encode(), before["print.html"])
            for key in ("original", "print"):
                info = record[key]
                self.assertEqual(info["sha256"], sha256(before[info["file"]]).hexdigest())
            self.assertEqual(subprocess.run(args, capture_output=True).returncode, 2)
            self.assertEqual(before, {p.name: p.read_bytes() for p in output.iterdir()})

    def test_missing_pillow_is_actionable(self):
        with TemporaryDirectory() as temp:
            output = Path(temp) / "new"
            result = subprocess.run(
                [sys.executable, "-S", str(Path(__file__).with_name("demo.py")), str(output)],
                capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn("install with python -m pip install Pillow", result.stderr)
            self.assertFalse(output.exists())
