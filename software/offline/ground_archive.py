#!/usr/bin/env python3
"""Offline ground archive/print reference for a verified Degen-1 VGA JPEG."""

import argparse
import base64
import hashlib
from io import BytesIO
import json
from pathlib import Path
import re

from image_transfer import MAX_IMAGE

DIMENSIONS = (640, 480)


class ArchiveError(ValueError):
    """Input did not satisfy the ground archive profile."""


DEMO_NOTICE = "Synthetic demo image. Not a Degen-1 capture or The Print Test."


BENCH_NOTICE = "Local bench rehearsal. Not a Degen-1 capture or The Print Test."


def _print_page(png, image_id, digest, provenance):
    notice = f"<p><strong>{provenance}</strong></p>\n" if provenance else ""
    data = base64.b64encode(png).decode("ascii")
    return f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src data:; style-src 'unsafe-inline'">
<title>Degen-1 image {image_id}</title>
<style>
@page {{ margin: 15mm; }}
body {{ color: #181818; font: 12pt sans-serif; margin: 0; }}
main {{ max-width: 170mm; margin: auto; break-inside: avoid; }}
h1 {{ font-size: 19pt; }}
img {{ display: block; width: 100%; height: auto; max-height: 145mm; object-fit: contain; }}
small {{ display: block; overflow-wrap: anywhere; }}
</style>
<main>
<h1>Degen-1 image {image_id}</h1>
{notice}<img width="640" height="480" src="data:image/png;base64,{data}" alt="Reconstructed image {image_id}">
<p>640 × 480 pixels. No capture time or ground location asserted.</p>
<small>Archived JPEG SHA-256: {digest}</small>
</main>
</html>
"""


def prepare_archive(jpeg, image_id, expected_sha256, destination, *, synthetic_demo=False, local_bench=False):
    """Validate and create an exclusive archive folder; never invoke a printer."""
    if synthetic_demo and local_bench:
        raise ArchiveError("choose only one provenance label")
    provenance = DEMO_NOTICE if synthetic_demo else BENCH_NOTICE if local_bench else None
    if type(image_id) is not int or not 0 <= image_id < 2**64:
        raise ArchiveError("invalid image ID")
    if not isinstance(expected_sha256, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", expected_sha256):
        raise ArchiveError("expected a SHA-256 hex digest")
    if type(jpeg) is not bytes or not 4 <= len(jpeg) <= MAX_IMAGE:
        raise ArchiveError("JPEG outside the byte limit")
    digest = hashlib.sha256(jpeg).hexdigest()
    if digest != expected_sha256.lower():
        raise ArchiveError("JPEG SHA-256 mismatch")
    if not jpeg.startswith(b"\xff\xd8") or not jpeg.endswith(b"\xff\xd9"):
        raise ArchiveError("missing JPEG boundary markers")
    try:
        from PIL import Image
    except ImportError as exc:
        raise ArchiveError("Pillow is required to decode the JPEG") from exc
    try:
        with Image.open(BytesIO(jpeg), formats=["JPEG"]) as source:
            if source.size != DIMENSIONS or source.mode != "RGB":
                raise ArchiveError("expected a 640 × 480 RGB JPEG")
            source.load()
            # Copy pixels into a new image so no JPEG metadata survives into print.
            clean = Image.new("RGB", DIMENSIONS)
            clean.paste(source)
            buffer = BytesIO()
            clean.save(buffer, format="PNG")
    except (OSError, Image.DecompressionBombError) as exc:
        raise ArchiveError("JPEG could not be decoded safely") from exc
    png = buffer.getvalue()
    page = _print_page(png, image_id, digest, provenance).encode("utf-8")
    record = {
        "profile": "D1-OFFLINE-PRINT-1",
        "image_id": image_id,
        "original": {"file": "image.jpg", "bytes": len(jpeg), "sha256": digest},
        "print": {"file": "print.html", "sha256": hashlib.sha256(page).hexdigest()},
        "dimensions_px": list(DIMENSIONS),
        "capture_time": None,
        "ground_location": None,
    }
    if provenance:
        record["provenance"] = provenance
    destination = Path(destination)
    outputs = {
        "image.jpg": jpeg,
        "print.html": page,
        "manifest.json": (json.dumps(record, indent=2) + "\n").encode("utf-8"),
    }
    destination.mkdir()
    created = []
    try:
        for name, content in outputs.items():
            file = destination / name
            with file.open("xb") as stream:
                created.append(file)
                stream.write(content)
    except OSError:
        for file in created:
            file.unlink(missing_ok=True)
        destination.rmdir()
        raise
    return record


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("image", type=Path)
    cli.add_argument("output_directory", type=Path)
    cli.add_argument("--image-id", type=int, required=True)
    cli.add_argument("--expected-sha256", required=True)
    cli.add_argument("--local-bench", action="store_true", help="label a local bench rehearsal")
    args = cli.parse_args()
    try:
        with args.image.open("rb") as source:
            data = source.read(MAX_IMAGE + 1)
        prepare_archive(data, args.image_id, args.expected_sha256, args.output_directory,
                        local_bench=args.local_bench)
    except (OSError, ArchiveError) as exc:
        cli.exit(2, f"{cli.prog}: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
