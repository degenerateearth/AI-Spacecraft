#!/usr/bin/env python3
"""Reproduce a *digital* Letter target and local-bench print-page check.

Optional host tools: Pillow, Playwright/Chromium and PyMuPDF.
The source image is a rasterized drawing, not a real camera capture.
Outputs go in a fresh directory. No hardware or printer is used.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess
import sys

from verify_browser_print import require

PT_PER_MM = 72 / 25.4
ROOT = Path(__file__).resolve().parents[2]


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def near_mm(points, mm, tolerance=0.3):
    return abs(points / PT_PER_MM - mm) <= tolerance


def render_target(page, destination):
    page.goto((ROOT / "review/Tabletop_Photo_Target.html").as_uri())
    page.pdf(path=destination, prefer_css_page_size=True, display_header_footer=False,
             print_background=True)


def check_target(target, fixture):
    import fitz
    from PIL import Image, ImageDraw, ImageFont

    with fitz.open(target) as doc:
        require(len(doc) == 1, "expected a single target PDF page")
        page = doc[0]
        require(abs(page.rect.width - 792) < 1 and abs(page.rect.height - 612) < 1,
                "not US Letter landscape")
        paths = [p for p in page.get_drawings() if p["type"] in ("s", "fs", "f")]
        cuts = [p["rect"] for p in paths
                if near_mm(p["rect"].width, 200) and near_mm(p["rect"].height, 165)]
        require(len(cuts) == 1, "missing unique 200 × 165 mm cut outline")
        cut = cuts[0]
        folds = [p["rect"] for p in paths if near_mm(p["rect"].width, 200)
                 and near_mm(cut.y1 - (p["rect"].y0+p["rect"].y1)/2, 25)]
        require(len(folds) == 1, "missing 25 mm fold")
        # Locate the long segments rather than the tick-mark bounding rectangles.
        lines = [i for p in paths for i in p["items"] if i[0] == "l"]
        hor = [i for i in lines if abs(i[1].y-i[2].y) < 0.1
               and near_mm(abs(i[1].x-i[2].x), 50)]
        vert = [i for i in lines if abs(i[1].x-i[2].x) < 0.1
                and near_mm(abs(i[1].y-i[2].y), 50)]
        require(len(hor) == len(vert) == 1, "missing either 50 mm scale bar")
        words = " ".join(page.get_text().split())
        for label in ("Write a fresh test ID here", "25 mm foot", "50 mm horizontal",
                      "50 mm vertical", "ground rehearsal only"):
            require(label in words, f"target label missing: {label}")
        # Crop the face from the PDF raster. Label the synthetic stimulus clearly.
        face = fitz.Rect(cut.x0, cut.y0, cut.x1, folds[0].y0)
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2), clip=face, alpha=False)
        image = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        draw = ImageDraw.Draw(image)
        draw.text((image.width / 2, image.height * .55), "SYNTHETIC-026",
                  font=ImageFont.load_default(size=40), fill="black", anchor="mm")
        image.save(fixture)
        return {"pages": 1, "media_pt": list(page.rect.br),
                "cut_mm": [cut.width / PT_PER_MM, cut.height / PT_PER_MM],
                "fold_foot_mm": (cut.y1 - (folds[0].y0+folds[0].y1)/2) / PT_PER_MM,
                "scales_mm": [abs(hor[0][1].x-hor[0][2].x)/PT_PER_MM,
                              abs(vert[0][1].y-vert[0][2].y)/PT_PER_MM],
                "sha256": digest(target)}


def verify_archive_pdf(pdf, archive, expected):
    import fitz
    from PIL import Image, ImageChops, ImageStat

    with fitz.open(pdf) as doc:
        require(len(doc) == 1, "expected a single bench output page")
        page = doc[0]
        require(abs(page.rect.width - 612) < 2 and abs(page.rect.height - 792) < 2,
                "expected US Letter portrait")
        words = " ".join(page.get_text().split())
        for text in ("Degen-1 image 57", "Local bench rehearsal.", expected):
            require(text in words, f"missing printable text: {text}")
        images = page.get_image_info()
        require(len(images) == 1, "expected one printable image")
        image = images[0]
        require((image["width"], image["height"]) == (640, 480), "wrong pixels")
        box = fitz.Rect(image["bbox"])
        require(fitz.Rect(40, 40, page.rect.width-40, page.rect.height-40).contains(box),
                "image outside print margins")
        # Compare the raster of the *printed PDF* (not its embedded data) with
        # the archive. Supersample then resize to avoid PDF antialiasing noise.
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2), clip=box, alpha=False)
        raster = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        raster = raster.resize((640, 480), Image.Resampling.LANCZOS)
        with Image.open(archive / "image.jpg") as jpeg:
            avg = sum(ImageStat.Stat(ImageChops.difference(raster, jpeg)).mean) / 3
        require(avg < 8, f"printed image differs: mean pixel difference {avg:.2f}")
        return {"pages": 1, "media_pt": list(page.rect.br),
                "image_box_pt": list(box), "mean_pixel_difference": avg,
                "sha256": digest(pdf)}


def verify(destination, chromium=None):
    from playwright.sync_api import sync_playwright

    destination = destination.resolve()
    destination.mkdir()
    target = destination / "target-letter.pdf"
    fixture = destination / "synthetic-card.png"
    run = destination / "bench-run-001"
    run.mkdir()
    script = ROOT / "software/offline"

    def cli(filename, *args, **kw):
        return subprocess.run([sys.executable, str(script / filename),
                               *map(str, args)], text=True, capture_output=True, **kw)

    kwargs = {} if chromium is None else {"executable_path": str(chromium.resolve())}
    with sync_playwright() as p:
        browser = p.chromium.launch(**kwargs)
        page = browser.new_context(offline=True).new_page()
        render_target(page, target)
        target_result = check_target(target, fixture)
        expected = cli("prepare_bench_image.py", fixture, run/"sender",
                       check=True).stdout.strip()
        shutil.copyfile(run/"sender/normalized.jpg", run/"received.jpg")
        archive = run / "archive"
        cli("ground_archive.py", run/"received.jpg", archive, "--image-id", 57,
            "--local-bench", "--expected-sha256", expected, check=True)
        require(digest(archive/"image.jpg") == expected, "archive digest mismatch")
        require(digest(fixture) == json.loads((run/"sender/sender.json").read_text())["source"]["sha256"],
                "source digest mismatch")
        rejected = cli("ground_archive.py",run/"received.jpg",run/"rejected",
                       "--image-id",57,"--local-bench","--expected-sha256","0"*64)
        require(rejected.returncode == 2 and "SHA-256 mismatch" in rejected.stderr
                and not (run/"rejected").exists(), "negative digest check failed")
        page.goto((archive / "print.html").as_uri())
        page.evaluate("document.querySelector('img').decode()")
        output = destination / "bench-letter.pdf"
        page.pdf(path=output, format="Letter", display_header_footer=False)
        proof = {"chromium": browser.version, "fixture": "synthetic, not camera",
                 "target": target_result, "bench_output": verify_archive_pdf(output, archive, expected),
                 "jpeg_sha256": expected, "archive_bytes": (archive/"image.jpg").stat().st_size,
                 "wrong_digest_rejected": True}
        browser.close()
        return proof


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("destination", type=Path)
    cli.add_argument("--chromium", type=Path, help="existing Chromium executable")
    args = cli.parse_args()
    print(json.dumps(verify(args.destination, args.chromium), indent=2))
