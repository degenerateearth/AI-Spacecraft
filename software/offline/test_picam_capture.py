from io import BytesIO
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from picam_capture import CaptureError, extract_image


def marker_fixture(size):
    return b"\xff\xd8" + bytes([0x4A]) * (size - 4) + b"\xff\xd9"


def synthetic_capture(jpeg):
    size = len(jpeg)
    count = (size + 27) // 28
    records = []
    for index in range(count):
        payload = jpeg[index * 28:(index + 1) * 28].ljust(28, b"\xA5")
        records.append(f"@{index:04X}{count:04X}{payload.hex()}\r\n".encode())
    fields = "03" + f"{size:06X}" + "A5" * 16 + "00" + "A3509F4D" + "00" + "06" + "70"
    records.append(f"@FACE{count:04X}{fields}\r\n".encode())
    return b"".join(records)


class CaptureTests(unittest.TestCase):
    def test_valid_lengths_and_padding(self):
        for size in (4, 27, 28, 29, 55, 56, 57, 27719, 100000):
            with self.subTest(size=size):
                jpeg = marker_fixture(size)
                self.assertEqual(extract_image(synthetic_capture(jpeg)), jpeg)

    def test_reject_bad_record_syntax_and_count(self):
        capture = synthetic_capture(marker_fixture(57))
        malformed = (
            b"", capture[:-1], b"#" + capture[1:],
            capture[:9] + b" " + capture[10:],
            capture[:5] + b"FFFF" + capture[9:],
            capture[:67] + capture[:67] + capture[134:],
            capture[:67] + capture[134:],
            capture[67:134] + capture[:67] + capture[134:],
            capture[:201] + capture[:67], capture + capture[201:]
        )
        for index, raw in enumerate(malformed):
            with self.subTest(case=index), self.assertRaises(CaptureError):
                extract_image(raw)

    def test_reject_bad_trailer_size_and_separator(self):
        capture = synthetic_capture(marker_fixture(57))
        start = len(capture) - 67
        for replacement, offset in ((b"000038", 11), (b"FFFFFF", 11), (b"AA", 49)):
            with self.subTest(offset=offset, replacement=replacement):
                p = start + offset
                with self.assertRaises(CaptureError):
                    extract_image(capture[:p] + replacement + capture[p + len(replacement):])

    def test_reject_boundary_marker_failure(self):
        with self.assertRaises(CaptureError):
            extract_image(synthetic_capture(marker_fixture(57)[:-1] + b"\x00"))

    def test_enforce_policy_limit_even_when_record_count_fits(self):
        with self.assertRaises(CaptureError):
            extract_image(synthetic_capture(marker_fixture(57)), max_image_bytes=56)
        with self.assertRaises(CaptureError):
            extract_image(synthetic_capture(marker_fixture(56)), max_image_bytes=55)

    def test_generated_jpeg_decodes_to_same_pixels(self):
        try:
            from PIL import Image
        except ImportError:
            self.skipTest("optional Pillow codec unavailable")
        source = BytesIO()
        Image.new("RGB", (640, 480), (10, 60, 110)).save(source, format="JPEG")
        original = source.getvalue()
        decoded = extract_image(synthetic_capture(original))
        self.assertEqual(decoded, original)
        with Image.open(BytesIO(decoded)) as result, Image.open(BytesIO(original)) as expected:
            self.assertEqual(result.size, (640, 480))
            self.assertEqual(result.tobytes(), expected.tobytes())

    def test_cli_written_bytes_and_failed_outputs(self):
        script = Path(__file__).with_name("picam_capture.py")
        with tempfile.TemporaryDirectory() as tmp:
            source, dest = Path(tmp) / "input.bin", Path(tmp) / "new.jpg"
            jpeg = marker_fixture(57)
            command = [sys.executable, str(script), str(source), str(dest)]
            source.write_bytes(b"not a capture")
            self.assertEqual(subprocess.run(command, capture_output=True).returncode, 2)
            self.assertFalse(dest.exists())
            source.write_bytes(synthetic_capture(jpeg))
            subprocess.run(command, check=True)
            self.assertEqual(dest.read_bytes(), jpeg)
            self.assertEqual(subprocess.run(command, capture_output=True).returncode, 2)
            self.assertEqual(dest.read_bytes(), jpeg)


if __name__ == "__main__":
    unittest.main()
