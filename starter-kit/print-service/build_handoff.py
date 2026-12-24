"""Package original nominal passive meshes and incremental service quantities."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import csv, hashlib, io, json
from decimal import Decimal
ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
DEST = HERE / "passive-print-handoff-rA.zip"
SOURCES = [
    ("rail_mockup", "step31-pla-reference.zip"),
    ("frame_mockup", "crossbar-pla-reference.zip"),
]
STAGES = {
    "rail1.stl": (1,0,0,0), "rail2.stl": (0,1,0,0),
    "rail3.stl": (0,1,0,0), "rail4.stl": (0,1,0,0),
    "bracket.stl": (2,6,0,0),
    "baseplate1.stl": (0,0,0,1), "baseplate2.stl": (0,0,1,1),
    "baseplate3.stl": (0,0,0,2), "baseplate4.stl": (0,0,0,2),
    "baseplate5.stl": (0,0,0,1),
}

def digest(b):
    return hashlib.sha256(b).hexdigest()

def build():
    files = {"README.txt": (HERE / "README.txt").read_bytes()}
    rows, sums, volume = [], [0]*4, [Decimal(0)]*4
    for directory, archive in SOURCES:
        parent = ROOT / "drawings/freecad" / directory
        manifest = json.loads((parent / "mesh_manifest.json").read_text(), parse_float=Decimal)
        with ZipFile(parent / archive) as z:
            assert z.read("mesh_manifest.json") == (parent / "mesh_manifest.json").read_bytes()
            license_bytes = z.read("LICENSE-BIRDS4-CAD.txt")
            if "LICENSE-BIRDS4-CAD.txt" in files:
                assert files["LICENSE-BIRDS4-CAD.txt"] == license_bytes
            files["LICENSE-BIRDS4-CAD.txt"] = license_bytes
            for part in manifest["parts"]:
                name = part["file"]
                assert name not in files and part["closed_mesh"]
                data = z.read(name)
                assert digest(data) == part["sha256"]
                files[name] = data
                counts = STAGES[name]
                assert sum(counts) == part["quantity"]
                for i, n in enumerate(counts):
                    sums[i] += n
                    volume[i] += n*part["volume_mm3"]
                rows.append([name,*part["mesh_dimensions_mm"],*counts,sum(counts),
                             part["volume_mm3"],part["sha256"]])
    assert sums == [3,9,1,7] and len(rows) == 10 and set(STAGES) == {row[0] for row in rows}
    buf = io.StringIO(newline="")
    w = csv.writer(buf,lineterminator="\n")
    w.writerow(["file","x_mm","y_mm","z_mm","stage_1_trial","stage_2_rails",
                "stage_3_trial_bar","stage_4_bars","total_copies","solid_volume_mm3_each","sha256"])
    w.writerows(rows)
    files["quantities.csv"] = buf.getvalue().encode("utf-8")
    files["SHA256SUMS.txt"] = "".join(f"{digest(data)}  {name}\n" for name,data in sorted(files.items())).encode()
    with ZipFile(DEST,"w",compression=ZIP_DEFLATED,compresslevel=9) as z:
        for name,data in sorted(files.items()):
            info=ZipInfo(name,date_time=(2026,12,23,0,0,0))
            info.compress_type=ZIP_DEFLATED
            info.external_attr=0o644 << 16
            z.writestr(info,data,compresslevel=9)
    print("stage counts", sums)
    print("stage solid volumes mm3", volume)
    print("stage illustrative solid grams", [round(v*Decimal("0.00124"),2) for v in volume])
    print(DEST.name, DEST.stat().st_size, digest(DEST.read_bytes()))

if __name__ == "__main__":
    build()
