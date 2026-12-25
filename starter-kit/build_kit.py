"""Build small deterministic educational bench kit from the full repo root."""
from pathlib import Path
import hashlib,io,json,zipfile
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"starter-kit/degen-1-desk-kit-rA.zip"
# A published release is immutable; never replace it with drifted inputs.
RELEASE_COMMIT="e7677a61c35b557ad6d6e5afa6946eb273f4b744"
RELEASE_SHA256="4b0d7f1a1549c1463b8eff58b77226949e39aca3e2c4845546381dd6ade266cf"
RELEASE_SIZE=1140610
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
buffer=io.BytesIO()
with zipfile.ZipFile(buffer,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
    for name,data in sorted(files.items()):
        entry=zipfile.ZipInfo(name,date_time=(2026,12,23,0,0,0))
        entry.compress_type=zipfile.ZIP_DEFLATED
        entry.external_attr=0o644<<16
        archive.writestr(entry,data,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
data=buffer.getvalue()
digest=hashlib.sha256(data).hexdigest()
if len(data)!=RELEASE_SIZE or digest!=RELEASE_SHA256:
    raise SystemExit(
        "Refusing to overwrite frozen Rev A: current inputs or ZIP implementation differ. "
        f"Generated {len(data)} bytes, SHA-256 {digest}. "
        f"Use a separate checkout of release commit {RELEASE_COMMIT} to reproduce the original. "
        "Use a new revision and filename for an updated kit."
    )
# Only the exact published bytes may be written under the Rev A filename.
OUT.write_bytes(data)
print(OUT,len(data),digest)
