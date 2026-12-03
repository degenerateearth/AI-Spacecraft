from dataclasses import replace
from hashlib import sha256
import unittest

from image_transfer import Manifest, Receiver, Sender, TransferError, segment_crc
from picam_capture import extract_image
from test_picam_capture import marker_fixture, synthetic_capture


class TransferTests(unittest.TestCase):
    def setUp(self):
        self.data = bytes(range(28))
        self.tx = Sender(23, self.data, 5)
        self.rx = Receiver(self.tx.manifest)

    def test_capture_to_transfer_with_loss_reorder_and_retry(self):
        image = marker_fixture(27719)
        recovered_capture = extract_image(synthetic_capture(image))
        sender = Sender(41, recovered_capture, 173)  # Fixture, not RF MTU.
        receiver = Receiver(sender.manifest)
        dropped = tuple(range(0, sender.manifest.count, 7))
        for index in reversed(range(sender.manifest.count)):
            if index not in dropped:
                self.assertTrue(receiver.accept(sender.segment(index)))
        self.assertFalse(receiver.accept(sender.segment(1)))
        with self.assertRaisesRegex(TransferError, "incomplete"):
            receiver.finish()
        self.assertEqual(receiver.missing(), dropped)
        for index in receiver.missing():
            self.assertTrue(receiver.accept(sender.segment(index)))
        self.assertEqual(receiver.missing(), ())
        self.assertEqual(receiver.finish(), image)

    def test_corrupt_metadata_and_payload_do_not_mutate_receiver(self):
        valid = self.tx.segment(0)
        for invalid in (
            replace(valid, image_id=24), replace(valid, total=7),
            replace(valid, index=1), replace(valid, index=-1),
            replace(valid, payload=b"abcde"), replace(valid, payload=b"a"),
        ):
            with self.subTest(invalid=invalid), self.assertRaises(TransferError):
                self.rx.accept(invalid)
        self.assertEqual(self.rx.missing(), tuple(range(6)))
        self.assertTrue(self.rx.accept(valid))

    def test_conflicting_duplicate_does_not_overwrite(self):
        valid = self.tx.segment(0)
        altered = b"abcde"
        self.rx.accept(valid)
        with self.assertRaisesRegex(TransferError, "duplicate"):
            self.rx.accept(replace(valid, payload=altered, crc=segment_crc(23, 0, 6, altered)))
        for index in self.rx.missing():
            self.rx.accept(self.tx.segment(index))
        self.assertEqual(self.rx.finish(), self.data)

    def test_whole_digest_catches_valid_crc_for_wrong_data(self):
        valid = self.tx.segment(0)
        altered = b"abcde"
        self.rx.accept(replace(valid, payload=altered, crc=segment_crc(23, 0, 6, altered)))
        for index in self.rx.missing():
            self.rx.accept(self.tx.segment(index))
        with self.assertRaisesRegex(TransferError, "SHA-256"):
            self.rx.finish()

    def test_final_segment_and_size_limits(self):
        self.assertEqual(len(self.tx.segment(5).payload), 3)
        with self.assertRaises(TransferError):
            self.tx.segment(6)
        for size, chunk in ((0, 1), (100001, 500), (4097, 1), (100, 101), (100, 0)):
            with self.subTest(size=size, chunk=chunk), self.assertRaises(TransferError):
                Manifest(1, size, chunk, sha256(b"").digest())
        one = Sender(0, b"x", 1)
        sink = Receiver(one.manifest)
        sink.accept(one.segment(0))
        self.assertEqual(sink.finish(), b"x")

    def test_policy_ceiling_does_not_depend_on_jpeg_content(self):
        image = bytes(100000)
        sender = Sender(1, image, 25)
        receiver = Receiver(sender.manifest)
        for index in receiver.missing():
            receiver.accept(sender.segment(index))
        self.assertEqual(receiver.finish(), image)


if __name__ == "__main__":
    unittest.main()
