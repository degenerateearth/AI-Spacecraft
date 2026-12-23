"""Nominal plastic teaching crossbars from pinned BIRDS-4 STEP; not flight fabrication."""
from pathlib import Path
import hashlib
import json
import FreeCAD as App
import Part
import MeshPart

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[2] / "SOURCES/components/BIRDS4_Structure"
PARTS = [
    ("baseplate1", "B4_frame1 v6.step", 1),
    ("baseplate2", "B4_frame1F v12.step", 2),
    ("baseplate3", "B4_frame2 v6.step", 2),
    ("baseplate4", "B4_frame2S v15.step", 2),
    ("baseplate5", "B4_frame3 v15.step", 1),
]
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def dims(box):
    return [round(box.XLength, 5), round(box.YLength, 5), round(box.ZLength, 5)]

records = []
for name, filename, quantity in PARTS:
    path = SOURCE / filename
    source = Part.read(str(path))
    assert source.isValid()
    solids = sorted(source.Solids, key=lambda s: s.Volume, reverse=True)
    assert len(solids) == (13 if name in ("baseplate2", "baseplate5") else 1)
    shape = solids[0].copy()
    excluded = [{"volume_mm3": round(s.Volume, 6), "dimensions_mm": dims(s.BoundBox)} for s in solids[1:]]
    # Grouped source includes one 83 mm bar and twelve small solids. Remove
    # only those smaller, explicitly recorded solids; no geometry redrawing.
    assert max(dims(shape.BoundBox)) > 82.99
    assert all(max(s["dimensions_mm"]) <= 4.01 for s in excluded)
    original_dims = dims(shape.BoundBox)
    if name == "baseplate1":
        shape.rotate(App.Vector(), App.Vector(0,1,0), -90)
    shape.rotate(App.Vector(), App.Vector(1,0,0), 90)
    b = shape.BoundBox
    shape.translate(App.Vector(-b.XMin,-b.YMin,-b.ZMin))
    mesh = MeshPart.meshFromShape(Shape=shape, LinearDeflection=0.08, AngularDeflection=0.15, Relative=False)
    assert mesh.isSolid() and mesh.CountFacets > 0
    out = HERE / (name + ".stl")
    mesh.write(str(out))
    records.append({"file": out.name, "source": filename, "source_sha256": sha(path), "quantity": quantity,
        "source_solid_count": len(solids), "excluded_smaller_solids": excluded, "source_dimensions_mm": original_dims,
        "oriented_dimensions_mm": dims(shape.BoundBox), "mesh_dimensions_mm": dims(mesh.BoundBox),
        "volume_mm3": round(shape.Volume, 3), "whole_source_volume_mm3": round(source.Volume, 3),
        "mesh_facets": mesh.CountFacets, "closed_mesh": mesh.isSolid(), "sha256": sha(out)})
manifest = {"status": "MODELED ground-only plastic crossbars, no small hardware solids",
    "upstream_commit": "3bab47a0f53410ef79005d21321ff659726f0a1c", "freecad_version": App.Version(), "parts": records}
(HERE/"mesh_manifest.json").write_text(json.dumps(manifest, indent=2)+"\n")
