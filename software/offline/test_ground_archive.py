import base64
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

try:
    from PIL import Image
except ImportError:
    Image = None

from ground_archive import ArchiveError, prepare_archive
from image_transfer import Receiver, Sender
from picam_capture import extract_image
from test_picam_capture import synthetic_capture


def rgb_jpeg(size=(640, 480), mode="RGB"):
    with BytesIO() as data:
        Image.new(mode, size, 100 if mode == "L" else (18, 129, 203)).save(data, "JPEG")
        return data.getvalue()


@unittest.skipIf(Image is None, "ground archive requires Pillow")
class GroundArchiveTests(unittest.TestCase):
    def test_capture_retry_archive_and_print_pixels(self):
        jpeg = rgb_jpeg()
        data = extract_image(synthetic_capture(jpeg))
        sender = Sender(57, data, 67)
        receiver = Receiver(sender.manifest)
        for index in reversed(range(sender.manifest.count)):
            if index % 4 != 0:
                receiver.accept(sender.segment(index))
        for index in receiver.missing():
            receiver.accept(sender.segment(index))
        with TemporaryDirectory() as tmp:
            folder = Path(tmp) / "capture"
            written = prepare_archive(receiver.finish(), sender.manifest.image_id,
                                      sender.manifest.digest.hex(), folder)
            self.assertEqual((folder / "image.jpg").read_bytes(), jpeg)
            self.assertEqual(json.loads((folder / "manifest.json").read_bytes()), written)
            self.assertIsNone(written["capture_time"])
            self.assertIsNone(written["ground_location"])
            page = (folder / "print.html").read_bytes()
            self.assertEqual(written["print"]["sha256"], sha256(page).hexdigest())
            match = re.search(rb'src="data:image/png;base64,([^"]+)"', page)
            self.assertIsNotNone(match)
            with Image.open(BytesIO(base64.b64decode(match[1], validate=True))) as printed:
                with Image.open(BytesIO(jpeg)) as archived:
                    self.assertEqual(printed.size, archived.size)
                    self.assertEqual(printed.tobytes(), archived.tobytes())
            self.assertNotIn(b"<script", page)
            self.assertNotIn(b"https:", page)

    def test_cli_rejects_digest_mismatch_and_preserves_existing_result(self):
        jpeg = rgb_jpeg()
        script = Path(__file__).with_name("ground_archive.py")
        with TemporaryDirectory() as tmp:
            source, folder = Path(tmp) / "source.jpg", Path(tmp) / "capture"
            source.write_bytes(jpeg)
            args = [sys.executable, str(script), str(source), str(folder),
                    "--image-id", "2", "--expected-sha256"]
            self.assertEqual(subprocess.run(args + ["0" * 64], capture_output=True).returncode, 2)
            self.assertFalse(folder.exists())
            good = args + [sha256(jpeg).hexdigest()]
            subprocess.run(good, check=True)
            self.assertEqual(subprocess.run(good, capture_output=True).returncode, 2)
            self.assertEqual((folder / "image.jpg").read_bytes(), jpeg)

    def test_reject_non_rgb_non_vga_bogus_or_oversize(self):
        with TemporaryDirectory() as tmp:
            for payload in (rgb_jpeg((320, 240)), rgb_jpeg(mode="L"), b"\xff\xd8\xff\xd9",
                            bytes(100001)):
                with self.subTest(size=len(payload)):
                    folder = Path(tmp) / "capture"
                    with self.assertRaises(ArchiveError):
                        prepare_archive(payload, 1, sha256(payload).hexdigest(), folder)
                    self.assertFalse(folder.exists())


if __name__ == "__main__":
    unittest.main()
