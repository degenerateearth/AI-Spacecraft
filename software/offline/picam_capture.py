#!/usr/bin/env python3
"""Offline reference decoder for one SkyFox piCAM Rev. A image capture."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

RECORD_BYTES = 67
PAYLOAD_BYTES = 28
DEFAULT_MAX_IMAGE = 100_000  # Review allocation, not a camera specification.
MAX_WIRE_RECORDS = 0xFFFF
_HEX = re.compile(rb"[0-9A-Fa-f]+")


class CaptureError(ValueError):
    """Capture syntax, coverage or size did not match the reference profile."""


def _max_records(max_image_bytes: int) -> int:
    if not 4 <= max_image_bytes <= MAX_WIRE_RECORDS * PAYLOAD_BYTES:
        raise ValueError("image byte limit is outside the supported range")
    return (max_image_bytes + PAYLOAD_BYTES - 1) // PAYLOAD_BYTES


def _decode(raw: bytes, offset: int) -> tuple[bytes, int, bytes]:
    record = raw[offset:offset + RECORD_BYTES]
    if (len(record) != RECORD_BYTES or record[:1] != b"@"
            or record[-2:] != b"\r\n" or not _HEX.fullmatch(record[1:-2])):
        raise CaptureError(f"malformed record at byte {offset}")
    return record[1:5].upper(), int(record[5:9], 16), record[9:65]


def extract_image(raw: bytes, max_image_bytes: int = DEFAULT_MAX_IMAGE) -> bytes:
    """Return marker-checked JPEG bytes; does not validate the JPEG bitstream."""
    capacity = _max_records(max_image_bytes)
    if (len(raw) % RECORD_BYTES or
            not 2 * RECORD_BYTES <= len(raw) <= (capacity + 1) * RECORD_BYTES):
        raise CaptureError("capture length outside expected record bounds")
    count = len(raw) // RECORD_BYTES - 1
    tag, trailer_count, trailer = _decode(raw, count * RECORD_BYTES)
    if tag != b"FACE" or trailer_count != count:
        raise CaptureError("missing final FACE trailer or inconsistent count")
    size = int(trailer[2:8], 16)
    if (not 4 <= size <= max_image_bytes
            or not (count - 1) * PAYLOAD_BYTES < size <= count * PAYLOAD_BYTES):
        raise CaptureError("JPEG byte count does not match image records")
    if trailer[40:42] != b"00" or trailer[50:52] != b"00":
        raise CaptureError("unexpected FACE separator")

    out = bytearray()
    for index in range(count):
        tag, repeated_count, data = _decode(raw, index * RECORD_BYTES)
        # FACE is hexadecimal as well as the trailer tag. Use its position
        # and the expected index, so a large literal record index is legal.
        if int(tag, 16) != index or repeated_count != count:
            raise CaptureError(f"unexpected image index or total at record {index}")
        out.extend(bytes.fromhex(data.decode("ascii")))
    jpeg = bytes(out[:size])
    if not jpeg.startswith(b"\xff\xd8") or not jpeg.endswith(b"\xff\xd9"):
        raise CaptureError("missing JPEG boundary markers at declared length")
    return jpeg


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path, help="binary dump of exactly one capture")
    parser.add_argument("output", type=Path, help="new JPEG file, not overwritten")
    parser.add_argument("--max-image-bytes", type=int, default=DEFAULT_MAX_IMAGE)
    args = parser.parse_args()
    try:
        bound = (_max_records(args.max_image_bytes) + 1) * RECORD_BYTES
        with args.capture.open("rb") as capture:
            jpeg = extract_image(capture.read(bound + 1), args.max_image_bytes)
        with args.output.open("xb") as out:
            out.write(jpeg)
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{parser.prog}: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
