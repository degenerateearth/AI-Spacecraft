"""Verify passive print handoff contents, quantities, and unchanged source bytes."""
from pathlib import Path
from zipfile import ZipFile
import csv, hashlib, io, json, struct
from decimal import Decimal

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
def sha(b): return hashlib.sha256(b).hexdigest()
expected = {}
for section,archive in [
    ("rail_mockup","step31-pla-reference.zip"),
    ("frame_mockup","crossbar-pla-reference.zip"),
]:
    src = ROOT/"drawings/freecad"/section
    with ZipFile(src/archive) as z:
        for p in json.loads(z.read("mesh_manifest.json"))["parts"]:
            expected[p["file"]] = (p,z.read(p["file"]))
archive=HERE/"passive-print-handoff-rA.zip"
with ZipFile(archive) as z:
    assert z.testzip() is None
    names=z.namelist()
    assert len(names)==len(set(names))
    assert set(names)==set(expected)|{"README.txt","LICENSE-BIRDS4-CAD.txt","quantities.csv","SHA256SUMS.txt"}
    hashes={}
    for line in z.read("SHA256SUMS.txt").decode().splitlines():
        digest,name=line.split("  ",1)
        assert name not in hashes
        hashes[name]=digest
    assert set(hashes)==set(names)-{"SHA256SUMS.txt"}
    assert all(sha(z.read(n))==h for n,h in hashes.items())
    rows=list(csv.DictReader(io.StringIO(z.read("quantities.csv").decode())))
    assert len(rows)==10 and {r["file"] for r in rows}==set(expected)
    stages=["stage_1_trial","stage_2_rails","stage_3_trial_bar","stage_4_bars"]
    counts=[0]*4
    by_stage=[{} for _ in stages]
    for row in rows:
        name=row["file"]
        p,data=expected[name]
        assert z.read(name)==data and sha(data)==p["sha256"]==row["sha256"]
        assert len(data)==84+50*struct.unpack_from("<I",data,80)[0]
        assert [Decimal(row[d]) for d in ["x_mm","y_mm","z_mm"]]==[Decimal(str(d)) for d in p["mesh_dimensions_mm"]]
        assert Decimal(row["solid_volume_mm3_each"])==Decimal(str(p["volume_mm3"]))
        nums=[int(row[s]) for s in stages]
        assert min(nums)>=0 and sum(nums)==p["quantity"]==int(row["total_copies"])
        for i,n in enumerate(nums):
            counts[i]+=n
            if n: by_stage[i][name]=n
    assert counts==[3,9,1,7]
    assert by_stage==[
        {"rail1.stl":1,"bracket.stl":2},
        {"rail2.stl":1,"rail3.stl":1,"rail4.stl":1,"bracket.stl":6},
        {"baseplate2.stl":1},
        {"baseplate1.stl":1,"baseplate2.stl":1,"baseplate3.stl":2,"baseplate4.stl":2,"baseplate5.stl":1}
    ]
    assert z.read("README.txt")== (HERE/"README.txt").read_bytes()
    with ZipFile(ROOT/"drawings/freecad/rail_mockup/step31-pla-reference.zip") as src:
        assert z.read("LICENSE-BIRDS4-CAD.txt")==src.read("LICENSE-BIRDS4-CAD.txt")
print("PASS: 10 unaltered STL files; 20 pieces in four sequential stages; 13 checked entries; license intact")
