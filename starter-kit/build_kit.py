"""Build small deterministic educational bench kit from the full repo root."""
from pathlib import Path
import hashlib,json,zipfile
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"starter-kit/degen-1-desk-kit-rA.zip"
paths=[
    "review/Hobbyist_Start_Here.md","review/Cabled_Camera_Bench.md",
    "review/Tabletop_Photo_Bench.md","review/Tabletop_Photo_Target.html",
    "review/Tabletop_Photo_Target_Letter.pdf","review/Tabletop_Print_Verification.md",
    "review/Passive_Rail_Mockup.md","review/Passive_Frame_Mockup.md",
    "drawings/freecad/structure_reference/reference_geometry.json",
]
for folder in ("software/offline","drawings/freecad/rail_mockup","drawings/freecad/frame_mockup"):
    paths += [str(p.relative_to(ROOT)) for p in sorted((ROOT/folder).iterdir()) if p.is_file()]
sources=ROOT/"SOURCES/components/BIRDS4_Structure"
paths += [str(p.relative_to(ROOT)) for p in sorted(sources.iterdir())
          if p.is_file() and not p.name.startswith("BIRDS4_FM_Final")]
files={path:(ROOT/path).read_bytes() for path in paths}
files["README-FIRST.md"]=(ROOT/"starter-kit/README-FIRST.md").read_bytes()
files["verify_kit.py"]=(ROOT/"starter-kit/verify_kit.py").read_bytes()
manifest={"revision":"A","status":"Educational ground-only; no physical evidence",
          "files":{name:{"size_bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()}
                   for name,data in sorted(files.items())}}
files["kit-manifest.json"]=(json.dumps(manifest,indent=2)+"\n").encode()
with zipfile.ZipFile(OUT,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
    for name,data in sorted(files.items()):
        entry=zipfile.ZipInfo(name,date_time=(2026,12,23,0,0,0))
        entry.compress_type=zipfile.ZIP_DEFLATED
        entry.external_attr=0o644<<16
        archive.writestr(entry,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
print(OUT,OUT.stat().st_size,hashlib.sha256(OUT.read_bytes()).hexdigest())
