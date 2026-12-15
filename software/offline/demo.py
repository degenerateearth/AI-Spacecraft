#!/usr/bin/env python3
"""Run the offline Degen-1 lossy transfer and print demo on a synthetic image."""

import argparse
from hashlib import sha256
from io import BytesIO
from pathlib import Path

from ground_archive import ArchiveError, DIMENSIONS, prepare_archive
from image_transfer import Receiver, Sender, TransferError


def synthetic_jpeg():
    try:
        from PIL import Image, ImageDraw
    except ImportError as exc:
        raise ArchiveError("Pillow required; install with python -m pip install Pillow") from exc
    with Image.new("RGB", DIMENSIONS) as art:
        draw = ImageDraw.Draw(art)
        for box, color in [
            ((0, 0, 319, 239), "navy"), ((320, 0, 639, 239), "teal"),
            ((0, 240, 319, 479), "maroon"), ((320, 240, 639, 479), "olive"),
        ]:
            draw.rectangle(box, fill=color)
        draw.rectangle((135, 185, 505, 295), fill="white")
        draw.text((153, 224), "SYNTHETIC TEST PATTERN - NOT A SATELLITE IMAGE", fill="black")
        with BytesIO() as stream:
            art.save(stream, "JPEG")
            return stream.getvalue()


def run(destination):
    source = synthetic_jpeg()
    expected = sha256(source).hexdigest()
    sender = Sender(1, source, 512)
    receiver = Receiver(sender.manifest)
    count = sender.manifest.count
    withheld = count // 2
    for index in reversed(range(count)):
        if index != withheld:
            receiver.accept(sender.segment(index))
    if count < 2 or receiver.missing() != (withheld,):
        raise ArchiveError("receiver did not identify exactly the withheld segment")
    try:
        receiver.finish()
    except TransferError as exc:
        if str(exc) != "transfer incomplete":
            raise
    else:
        raise ArchiveError("receiver incorrectly released an incomplete image")
    receiver.accept(sender.segment(withheld))
    restored = receiver.finish()
    if restored != source:
        raise ArchiveError("restored image differs from source")
    prepare_archive(restored, sender.manifest.image_id, expected, destination, synthetic_demo=True)
    return withheld, count, expected


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("output_directory", type=Path, help="new folder in an existing parent")
    args = cli.parse_args()
    try:
        missing, count, digest = run(args.output_directory)
    except (ArchiveError, TransferError, OSError) as exc:
        cli.exit(2, f"{cli.prog}: {exc}\n")
    print(f"Recovered missing segment {missing + 1} of {count}. JPEG SHA-256: {digest}")
    print(f"Offline synthetic print preview: {args.output_directory / 'print.html'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
