#!/usr/bin/env python3
"""Verify Chromium PDF output for the synthetic ground archive print page.

Optional host tools: Playwright, Chromium, PyMuPDF and Pillow. No printer,
network connection or live camera/receiver is used by this verifier.
"""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def inspect_pdf(pdf_path, paper_size, image_id, digest):
    import fitz

    with fitz.open(pdf_path) as pdf:
        require(len(pdf) == 1, f"{pdf_path.name}: expected one page")
        page = pdf[0]
        require(all(abs(a - b) < 2 for a, b in zip(page.rect.br, paper_size)),
                f"{pdf_path.name}: unexpected paper dimensions")
        images = page.get_image_info()
        require(len(images) == 1, f"{pdf_path.name}: expected one rendered image")
        image = images[0]
        require((image["width"], image["height"]) == (640, 480),
                f"{pdf_path.name}: unexpected embedded dimensions")
        box = fitz.Rect(image["bbox"])
        require(abs(box.width / box.height - 4 / 3) < 0.005,
                f"{pdf_path.name}: image aspect ratio changed")
        require(all(value >= 40 for value in
                    (box.x0, box.y0, page.rect.x1 - box.x1, page.rect.y1 - box.y1)),
                f"{pdf_path.name}: image outside printable bounds")
        proof_line = f"Archived JPEG SHA-256: {digest}"
        for expected in (f"Degen-1 image {image_id}", proof_line):
            require(expected in " ".join(page.get_text().split()),
                    f"{pdf_path.name}: missing complete {expected}")
            hits = page.search_for(expected)
            require(bool(hits), f"{pdf_path.name}: text has no bounding rectangle")
            require(all(fitz.Rect(40, 40, page.rect.x1 - 40, page.rect.y1 - 40).contains(hit)
                        for hit in hits), f"{pdf_path.name}: text runs outside margins")
        # Sample the PDF page raster, not just the embedded image. All four
        # inset corners must be visible with the expected quadrant colors.
        raster = page.get_pixmap()
        for x, y, rgb in ((.02, .02, (220, 35, 40)), (.98, .02, (33, 177, 68)),
                          (.02, .98, (27, 94, 212)), (.98, .98, (237, 180, 39))):
            pixel = raster.pixel(int(box.x0 + x * box.width), int(box.y0 + y * box.height))
            require(all(abs(a - b) <= 12 for a, b in zip(pixel, rgb)),
                    f"{pdf_path.name}: clipped or incorrect quadrant at {x}, {y}")
        return {"pages": len(pdf), "media_pt": list(page.rect.br),
                "image_box_pt": list(box), "sha256": sha256(pdf_path.read_bytes()).hexdigest()}


def verify(destination, chromium):
    from PIL import Image, ImageDraw, __version__ as pillow_version
    from playwright.sync_api import sync_playwright

    destination.mkdir()
    jpeg_path = destination / "synthetic.jpg"
    source = Image.new("RGB", (640, 480))
    draw = ImageDraw.Draw(source)
    for bounds, color in (
        ((0, 0, 319, 239), (220, 35, 40)), ((320, 0, 639, 239), (33, 177, 68)),
        ((0, 240, 319, 479), (27, 94, 212)), ((320, 240, 639, 479), (237, 180, 39))
    ):
        draw.rectangle(bounds, fill=color)
    source.save(jpeg_path, "JPEG", quality=90, subsampling=0)
    digest = sha256(jpeg_path.read_bytes()).hexdigest()
    image_id = 2**64 - 1
    archive = destination / "archive"
    subprocess.run([sys.executable, str(Path(__file__).with_name("ground_archive.py")),
                    str(jpeg_path), str(archive), "--image-id", str(image_id),
                    "--expected-sha256", digest], check=True)
    html_path = archive / "print.html"
    html_sha256 = sha256(html_path.read_bytes()).hexdigest()
    manifest = json.loads((archive / "manifest.json").read_text())
    require(manifest["print"]["sha256"] == html_sha256, "HTML SHA-256 mismatch")
    require(sha256((archive / "image.jpg").read_bytes()).hexdigest() == digest,
            "archive JPEG SHA-256 mismatch")
    with sync_playwright() as p:
        kwargs = {} if chromium is None else {"executable_path": str(chromium)}
        browser = p.chromium.launch(**kwargs)
        proof = {"chromium": browser.version, "pillow": pillow_version,
                 "image_id": str(image_id), "jpeg_sha256": digest, "html_sha256": html_sha256}
        context = browser.new_context(offline=True)
        page = context.new_page()
        page.goto(html_path.resolve().as_uri())
        page.evaluate("document.querySelector('img').decode()")
        for name, size in (("Letter", (612, 792)), ("A4", (595.28, 841.89))):
            pdf_path = destination / f"{name}.pdf"
            page.pdf(path=pdf_path, format=name, display_header_footer=False)
            proof[name] = inspect_pdf(pdf_path, size, image_id, digest)
        browser.close()
    return proof


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("destination", type=Path, help="new output directory")
    cli.add_argument("--chromium", type=Path, help="optional existing Chromium executable")
    args = cli.parse_args()
    print(json.dumps(verify(args.destination, args.chromium), indent=2))
