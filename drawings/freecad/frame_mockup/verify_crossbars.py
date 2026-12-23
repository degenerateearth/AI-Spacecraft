"""Read-only, standard-library integrity/geometry checks for the teaching-model ZIP."""
import collections
import hashlib
import json
import math
from pathlib import Path
import struct
import zipfile

HERE = Path(__file__).resolve().parent
m = json.loads((HERE/"mesh_manifest.json").read_text())
with zipfile.ZipFile(HERE/"crossbar-pla-reference.zip") as z:
    assert z.testzip() is None
    assert set(z.namelist()) == {p["file"] for p in m["parts"]} | {"mesh_manifest.json", "LICENSE-BIRDS4-CAD.txt"}
    assert json.loads(z.read("mesh_manifest.json")) == m
    assert sum(p["quantity"] for p in m["parts"]) == 8
    for p in m["parts"]:
        data = z.read(p["file"])
        assert hashlib.sha256(data).hexdigest() == p["sha256"]
        source = HERE.parents[2] / "SOURCES/components/BIRDS4_Structure" / p["source"]
        assert hashlib.sha256(source.read_bytes()).hexdigest() == p["source_sha256"]
        assert len(p["excluded_smaller_solids"]) == p["source_solid_count"] - 1
        assert abs(p["whole_source_volume_mm3"] - p["volume_mm3"] - sum(s["volume_mm3"] for s in p["excluded_smaller_solids"])) < 0.01
        n, = struct.unpack_from("<I", data, 80)
        assert n == p["mesh_facets"] and len(data) == 84 + 50*n
        coords = [[], [], []]
        edges = collections.Counter()
        for _, _, _, *tri in struct.iter_unpack("<12fH", data[84:]):
            vertices = [tuple(tri[i:i+3]) for i in (0,3,6)]
            assert len(set(vertices)) == 3
            for xyz in vertices:
                assert all(math.isfinite(x) for x in xyz)
                for j, x in enumerate(xyz): coords[j].append(x)
            for i in range(3):
                edges[tuple(sorted((vertices[i], vertices[(i+1)%3])))] += 1
        assert set(edges.values()) == {2}, (p["file"], collections.Counter(edges.values()))
        bounds = [max(a)-min(a) for a in coords]
        assert all(abs(a-b)<0.02 for a,b in zip(bounds,p["mesh_dimensions_mm"]))
        assert all(abs(min(a))<0.02 for a in coords)
        print(p["file"], n, "triangles, closed edges; mm", [round(v,3) for v in bounds])
print("PASS: 8 crossbar instances; archive integrity, topology and bounding boxes only")
