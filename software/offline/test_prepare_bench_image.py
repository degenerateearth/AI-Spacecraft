import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

HERE = Path(__file__).resolve().parent


@unittest.skipUnless(importlib.util.find_spec("PIL"), "Pillow required")
class BenchRehearsalTest(unittest.TestCase):
    def run_cli(self, script, *args):
        return subprocess.run([sys.executable, str(HERE / script), *map(str, args)],
                              capture_output=True, text=True, check=False)

    def test_wide_image_to_labeled_page_and_bad_digest_rejected(self):
        from PIL import Image

        with TemporaryDirectory() as temp:
            root = Path(temp)
            still = root / "original.png"
            Image.new("RGB", (1280, 720), (245, 240, 230)).save(still)
            original = still.read_bytes()
            sender = root / "sender"
            prep = self.run_cli("prepare_bench_image.py", still, sender)
            self.assertEqual(prep.returncode, 0, prep.stderr)
            jpeg = sender / "normalized.jpg"
            data = jpeg.read_bytes()
            self.assertLessEqual(len(data), 100000)
            digest = hashlib.sha256(data).hexdigest()
            self.assertEqual(prep.stdout.strip(), digest)
            log = json.loads((sender / "sender.json").read_text())
            self.assertEqual(log["source"]["sha256"], hashlib.sha256(original).hexdigest())
            self.assertEqual(still.read_bytes(), original)
            with Image.open(jpeg) as image:
                self.assertEqual((image.format, image.mode, image.size), ("JPEG", "RGB", (640, 480)))
                self.assertLess(max(image.getpixel((320, 0))), 20)
                self.assertGreater(min(image.getpixel((320, 240))), 200)
            archive = root / "archive"
            flags = ("--image-id", "57", "--local-bench", "--expected-sha256")
            fail_dest = root / "mismatch"
            fail = self.run_cli("ground_archive.py", jpeg, fail_dest, *flags, "0" * 64)
            self.assertEqual(fail.returncode, 2)
            self.assertIn("SHA-256 mismatch", fail.stderr)
            self.assertFalse(fail_dest.exists())
            success = self.run_cli("ground_archive.py", jpeg, archive, *flags, digest)
            self.assertEqual(success.returncode, 0, success.stderr)
            self.assertEqual((archive / "image.jpg").read_bytes(), data)
            self.assertIn("Local bench rehearsal", (archive / "print.html").read_text())
            self.assertEqual(self.run_cli("prepare_bench_image.py", still, sender).returncode, 2)
            self.assertEqual(jpeg.read_bytes(), data)

    def test_non_image_is_rejected_without_creating_output(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "bad.png"
            source.write_bytes(b"not an image")
            output = root / "out"
            self.assertEqual(self.run_cli("prepare_bench_image.py", source, output).returncode, 2)
            self.assertFalse(output.exists())
