# EC-034 synthetic phone-sized input rehearsal

This reproducible recipe records file-processing evidence only. No source
is a real phone capture; no camera or device is operated. Run at the
engineering branch root with Python 3.12 and Pillow installed. Results
can vary with Pillow/libjpeg version. Temporary output is removed.

```python
from PIL import Image, ImageDraw
from pathlib import Path
import tempfile, subprocess, sys, hashlib, shutil

with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp)
    rgb = Image.new("RGB", (4000, 3000), "white")
    d = ImageDraw.Draw(rgb)
    for x, y, color in [(0,0,"red"), (3500,0,"green"),
                        (0,2500,"blue"), (3500,2500,"yellow")]:
        d.rectangle((x,y,x+499,y+499), fill=color)
    encoded = rgb.transpose(Image.Transpose.ROTATE_90)
    exif = encoded.getexif()
    exif[274] = 6
    exif[270] = "SYNTHETIC TEST"
    src = p / "synthetic-12mp.jpg"
    encoded.save(src, quality=90, exif=exif)
    def sha(f):
        return hashlib.sha256(f.read_bytes()).hexdigest()
    def cmd(script, *args):
        return subprocess.run([sys.executable, "software/offline/"+script,
                               *map(str,args)], capture_output=True, text=True)
    sourcehash = sha(src)
    a = cmd("prepare_bench_image.py", src, p/"sender")
    assert a.returncode == 0, a.stderr
    digest = a.stdout.strip()
    file = p/"sender"/"normalized.jpg"
    assert digest == sha(file)
    shutil.copyfile(file, p/"received.jpg")
    flags = ("--image-id",57,"--local-bench","--expected-sha256")
    b = cmd("ground_archive.py", p/"received.jpg", p/"archive", *flags, digest)
    assert b.returncode == 0, b.stderr
    assert sha(p/"archive"/"image.jpg") == digest and sha(src) == sourcehash
    with Image.open(file) as image:
        assert image.size == (640,480) and image.mode == "RGB"
        assert not image.getexif()
        points = [image.getpixel(xy) for xy in
                  [(40,40),(600,40),(40,440),(600,440)]]
        assert (points[0][0] > 240 and points[0][1] < 15
                and points[1][1] > 100 and points[1][0] < 15
                and points[2][2] > 240 and points[3][0] > 240
                and points[3][1] > 240)
    assert "Local bench rehearsal" in (p/"archive"/"print.html").read_text()
    large = p/"synthetic-24mp.jpg"
    Image.new("RGB",(6000,4000),"white").save(large)
    c = cmd("prepare_bench_image.py", large, p/"overlimit")
    assert c.returncode == 2 and not (p/"overlimit").exists()
    assert "16 megapixels" in c.stderr
    bad = cmd("ground_archive.py", p/"received.jpg", p/"wrong", *flags, "0"*64)
    assert bad.returncode == 2 and not (p/"wrong").exists()
    print(sourcehash, src.stat().st_size, digest, file.stat().st_size, points)
```

Executed December 24 Central, Python 3.12.16 / Pillow 13.0.0:

- Source: 202369 bytes, SHA-256
  `a174de86f8227c94d0bdf769c2ab039a5beddb0c4346c6ca2c85e9899ce2d23b`
- Normalized: 3260 bytes, SHA-256
  `2ea62b7c5ffbfefb4f0e500099b542d56ef94aa3e3d0d35345cacdf6d4910f2c`
- Sampled pixels in order: (254,0,0), (0,128,1), (0,0,254), (255,255,0).
- Archive identical, EXIF absent, oversize and mismatching digest rejected
  with exit 2 and no output. Source remained unchanged.
- Existing offline suite: 20/20 passed.

The fixture does not demonstrate HEIC support, real 12 MP capture,
real photo quality, physical fit or actual paper printing.
