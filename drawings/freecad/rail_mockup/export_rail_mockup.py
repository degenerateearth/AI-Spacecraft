"""Export non-flight 1:1 teaching-model meshes from pinned BIRDS-4 STEP.
Run in a FreeCAD Python environment. Does not alter or release flight CAD.
"""
from pathlib import Path
import hashlib
import json
import FreeCAD as App
import Part
import MeshPart

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[2] / "SOURCES/components/BIRDS4_Structure"
PARTS = [
    ("rail1", "B4_frame5A v29.step", 1),
    ("rail2", "B4_frame5B v14.step", 1),
    ("rail3", "B4_EM_frame6X v14.step", 1),
    ("rail4", "B4_frame6Y v15.step", 1),
    ("bracket", "B4_frame4 v8.step", 8),
]
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def dims(b):
    return [round(b.XLength, 5), round(b.YLength, 5), round(b.ZLength, 5)]

records=[]
for name, filename, quantity in PARTS:
    source = SOURCE / filename
    shape=Part.read(str(source))
    assert shape.isValid() and len(shape.Solids)==1, filename
    original_box=dims(shape.BoundBox)
    # Select a long, low build orientation; slicer operator checks supports.
    if name=="bracket":
        shape.rotate(App.Vector(), App.Vector(1,0,0), 180)
    else:
        shape.rotate(App.Vector(), App.Vector(0,1,0), -90)
    b=shape.BoundBox
    shape.translate(App.Vector(-b.XMin,-b.YMin,-b.ZMin))
    mesh=MeshPart.meshFromShape(Shape=shape, LinearDeflection=0.08, AngularDeflection=0.15, Relative=False)
    assert mesh.isSolid(), name
    assert mesh.CountFacets > 0
    out=HERE/(name+".stl")
    mesh.write(str(out))
    records.append({"file":out.name,"source":filename,"source_sha256":sha(source),"quantity":quantity,"source_dimensions_mm":original_box,"oriented_dimensions_mm":dims(shape.BoundBox),"mesh_dimensions_mm":dims(mesh.BoundBox),"volume_mm3":round(shape.Volume,3),"mesh_facets":mesh.CountFacets,"closed_mesh":mesh.isSolid(),"sha256":sha(out)})
result={"status":"MODELED educational non-flight plastic reference only","upstream_commit":"3bab47a0f53410ef79005d21321ff659726f0a1c","freecad_version":App.Version(),"parts":records}
(HERE/"mesh_manifest.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
