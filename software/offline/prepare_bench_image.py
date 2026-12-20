#!/usr/bin/env python3
"""Prepare a local camera still for the offline Degen-1 bench rehearsal."""

import argparse
import hashlib
from io import BytesIO
import json
from pathlib import Path

from ground_archive import DIMENSIONS
from image_transfer import MAX_IMAGE

INPUT_BYTES = 20_000_000
INPUT_PIXELS = 16_000_000


def prepare(source, destination):
    from PIL import Image, ImageOps

    with Path(source).open("rb") as stream:
        original = stream.read(INPUT_BYTES + 1)
    if len(original) > INPUT_BYTES:
        raise ValueError("source PNG/JPEG exceeds 20 MB")
    with Image.open(BytesIO(original), formats=["PNG", "JPEG"]) as image:
        if image.width * image.height > INPUT_PIXELS:
            raise ValueError("source image exceeds 16 megapixels")
        if getattr(image, "n_frames", 1) != 1:
            raise ValueError("expected one still image")
        rgb = ImageOps.exif_transpose(image).convert("RGB")
        rgb = ImageOps.pad(rgb, DIMENSIONS, method=Image.Resampling.LANCZOS, color=(0, 0, 0))
        clean = Image.new("RGB", DIMENSIONS)
        clean.paste(rgb)

    for quality in range(90, 34, -5):
        buffer = BytesIO()
        clean.save(buffer, format="JPEG", quality=quality, optimize=True)
        data = buffer.getvalue()
        if len(data) <= MAX_IMAGE:
            break
    else:
        raise ValueError("cannot meet the 100,000-byte limit; use a simpler test card")

    record = {
        "profile": "D1-LOCAL-BENCH-SENDER-1",
        "provenance": "User-supplied local still; camera origin not verified by software.",
        "source": {"sha256": hashlib.sha256(original).hexdigest(), "bytes": len(original)},
        "normalized": {"file": "normalized.jpg", "sha256": hashlib.sha256(data).hexdigest(),
                       "bytes": len(data), "dimensions_px": list(DIMENSIONS), "quality": quality},
    }
    destination = Path(destination)
    destination.mkdir()
    created = []
    try:
        for name, payload in (("normalized.jpg", data),
                              ("sender.json", (json.dumps(record, indent=2) + "\n").encode("utf-8"))):
            target = destination / name
            with target.open("xb") as stream:
                created.append(target)
                stream.write(payload)
    except OSError:
        for target in created:
            target.unlink(missing_ok=True)
        destination.rmdir()
        raise
    return record


def main():
    from PIL import Image

    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path)
    cli.add_argument("new_sender_directory", type=Path)
    args = cli.parse_args()
    try:
        record = prepare(args.source, args.new_sender_directory)
    except (OSError, ValueError, Image.DecompressionBombError) as exc:
        cli.exit(2, f"{cli.prog}: {exc}\n")
    print(record["normalized"]["sha256"])


if __name__ == "__main__":
    main()
