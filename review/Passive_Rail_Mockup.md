# EC-027 — Passive 1U rail-subassembly practice, Rev A

**Ground-only, unpowered plastic teaching model. CAD meshes checked;
not sliced, printed, physically fitted or assembled. Not a structural
release.** This is the first stage of a real published 1U mechanical
assembly sequence, not another camera-target stand. Begin with one rail and
two small brackets; repeat for the other three rails only after the first
physical check. These four separate subassemblies are not a standing chassis.

## Start here: what to obtain

Download [the five STL files, quantity manifest and license in one ZIP](../drawings/freecad/rail_mockup/step31-pla-reference.zip).
Unzip before loading into your slicer. Use millimetres, 100% scale.
The CAD models are nominal BIRDS-4 geometry, not a newly designed Degen-1
plastic frame. The hardware baseline still calls for a machined metal frame
([D1-STR-001](../Components/design_baseline/D1-STR-001.md)). This trial only
teaches part identification, fit/order and handling.

| Mesh (mm bounding dimensions in supplied print orientation) | First trial | Complete practice set | Origin |
|---|---:|---:|---|
| rail1.stl — 18.5 × 113.5 × 23.5 | 1 | 1 | B4_frame5A v29 |
| rail2.stl — 18.5 × 113.5 × 23.5 | 0 | 1 | B4_frame5B v14 |
| rail3.stl — 18.5 × 111.5 × 23.5 | 0 | 1 | B4_EM_frame6X v14 |
| rail4.stl — 18.5 × 111.5 × 23.5 | 0 | 1 | B4_frame6Y v15 |
| bracket.stl — 6.9 × 16 × 10.5 | 2 | 8 | B4_frame4 v8 |
| **Total pieces** | **3** | **12** | Four identical bracket pairs |

Use ordinary PLA for all pieces, not metal-filled filament. A printer with a
usable bed at least 125 × 40 mm and at least 30 mm vertical clearance can
fit one supplied rail orientation with a modest brim; print separately if
needed. No exact printer is assumed owned. Use the printer/filament
manufacturer's normal PLA material profile, check the slicer layer preview
for empty layers, overhangs and internal support that could not be removed.
Start with a single rail and two brackets; do not commit a batch to a printer
before evaluating its quote/preview. No custom G-code, machining, tapping,
wire, batteries, or electronics.

**BOM and incremental cost (USD, public listings checked Dec 22 2026,
not orders):**

| Item | Quantity/use | Source and cost |
|---|---|---|
| PLA filament compatible with the available printer | 1 kg if buying; reserve 100 g for a complete practice set including support/scrap as a planning allowance, not a sliced result | Printed Solid Jessie transition PLA 1.75 mm, SKU PS-JPLA-TR-175, [one spool $19.99, listed in stock](https://www.printedsolid.com/products/jessie-pla-1-75mm-x-1kg-transition-roll). Color immaterial. [Fixed gray PS-JPLA-GM-175](https://www.printedsolid.com/products/jessie-pla-1-75mm-x-1kg-gun-metal-grey) listed in stock $24.99; same maker. |
| Low-tack removable tape | about 300 mm for first pair, 1.2 m for four pairs; borrow/use existing tape if available | ScotchBlue 2090-36AP, [Home Depot item 202077779](https://www.homedepot.com/p/202077779), one roll $5.80; local stock/shipping not verified. Tape retains loose practice pieces only, not structural attachment. |
| Metric ruler (1 mm graduation), pencil/marker, clean flat work surface | one each, assumed owned/borrowed | no new tooling priced; caliper optional. |
| Printer access and ordinary removal tools | compatible printer and its normal tools or a service | assumed already available in home-printer subtotal; otherwise service fee and lead time must be confirmed first. |

Full-solid CAD volume totals 36,444.715 mm³ for all 12 pieces
(first three pieces 9,346.692 mm³). At an illustrative PLA density of
1.24 g/cm³ this is ~45.2 g/~11.6 g solid material, **not** a slicer output,
print time, actual mass or support estimate. The 100 g planning allowance
costs about $2 of the transition spool; actual support, purge and reprints
can exceed it. If all supplies/tools and printer access are on hand, no
new cash purchase is needed. With a compatible already-owned printer and
ruler/marker, buying one full transition spool and tape is **$25.79** before
tax, shipping, electricity and failed-print costs ($30.79 gray route).
Printed Solid lists free domestic shipping only above $50; single spool
shipping not included. Do not buy a printer just to run this stage.
Some libraries have staffed plastic printing (one [public request form
example](https://www.owatonna.gov/FormCenter/Library-5/Owatonna-Public-Library-3D-Print-Request-225)
explicitly lists PLA and STL); their acceptance, current fees, print
schedule and fit are not known. Submit nothing without the owner's
authorization. Get an actual quote and use that total if accessing a service.

## Layout and assembly

The illustration below is **the upstream BIRDS-4 FM document's step 31**:
it shows the two L brackets on one rail, including metal fasteners.
For this disposable plastic trial **do not install those screws**, apply
flight torque, insert threads, drill, trim mating faces, or use glue. The
model contains fine nominal holes that a desktop printer may not reproduce.
Use tape to keep each loose pair together for inspection on the workbench.
Do not lift, load or hang anything from it.

![BIRDS-4 FM Assembly Procedure, revision 3, step 31: rail and two brackets in exploded orientation; screws shown for upstream reference only](../drawings/freecad/rail_mockup/upstream-step31.jpg)

1. Print rail1 and two brackets. Allow them to cool, remove brim/supports
   using the printer's normal safe method. If a fine feature is blocked or
   distorted, record failure. No force-fitting or hot rework.
2. Mark rail1 on a piece of removable tape. Lay it long-side horizontal,
   with the two pairs of nominal holes on the rail's interior face visible
   as in the upstream illustration. Identify the two L brackets. Each
   slotted foot sits against the rail and each upright tab points toward
   its nearest end, so upper/lower brackets are mirrored end-for-end.
3. Lay one bracket over each matching pair. Confirm the foot lies flush
   without pressure and the slots allow both corresponding hole locations
   to be seen. If a printed hole is too small or not visible, stop; no
   screw or tapping is needed to complete the visual mock-up.
4. Hold the two brackets in place with small strips of removable tape,
   keeping the slot and outer contact surfaces visible. Tape is not a
   load-bearing fastener. Keep the part on the table.
5. If that first set passes, repeat with rail2–4 (two brackets each).
   Place the four **loose** subassemblies on the work surface and orient
   using the nominal coordinate key below. Keep the shorter rails
   distinct; do not cut or shim any rail to make their lengths agree.
   No cross-member or electronics integration in this stage.

[Nominal layout diagram](../drawings/freecad/rail_mockup/layout.svg):
the full STEP has rail1 at (+X,-Y), rail2 at (-X,+Y), rail3 at
(-X,-Y), rail4 at (+X,+Y). Each long rail's two bracket envelopes in the
assembly run 16 mm along Z, spanning Z≈+23.95 to +39.95 and
−37.45 to −21.45 mm relative to the source origin. With the overall top
at +56.75, that is about 16.8 mm from the top to the upper bracket's
nearest edge. The 100 × 100 × 113.5 mm source overall **nominal** envelope
is not a measured fit, a printable tolerance or a deployer clearance.
The actual practice pieces remain four separate rails.

## First-use record (not yet performed)

Record print service/printer and filament model, scale, slicer/profile,
quantity, actual material/quote and receipt cost; photograph each completed
pair and retain rejected samples if useful.

| Check | Pass for this visual exercise only |
|---|---|
| Rail length | 113.5 mm (rail1/2), 111.5 mm (rail3/4), each within ±1 mm by ruler; teaching tolerance only |
| Bracket identity | each approx. 16 × 10.5 × 6.9 mm, ±1 mm by ruler |
| Print appearance | no visible warp/cracks, debris or blocked slot preventing placement |
| Placement | both brackets rest flat without force, matching slots visibly aligned; upright tabs point outward toward respective ends |
| Retention | loose pieces held by tape during still photo on table; no lift or structural load test |
| Scope | no powered hardware, no metal flight screws, no claimed spacecraft fit |

Enter PASS/FAIL/NOT RUN for each with photo and notes. Stop at the first
failed check. These checks cannot qualify any flight part or validate
mechanical fastener strength, thermal behavior, deformation, material,
manufacturing tolerances or structural fit. Physical sample count = zero.

## Sources, reproducibility, and boundaries

- BIRDS-5 [bus build documentation](https://github.com/BIRDSOpenSource/BIRDSOpenSource.github.io/tree/6ca9019d7bb50a5d376540d7490ea4864a77ea96)
  describes the bus and frame but does not provide this exact BIRDS-4 frame
  assembly. The BIRDS-5 parts list at c5ab9884684190afe6abd231336a7d1674d9b1cf
  is electronics-oriented; do not silently equate revisions.
- The active structure reference remains [BIRDS-4 CAD at 3bab47a](https://github.com/BIRDSOpenSource/BIRDS4-CAD/tree/3bab47a0f53410ef79005d21321ff659726f0a1c).
  Retained source files and MIT copyright notice:
  [BIRDS4_Structure](../SOURCES/components/BIRDS4_Structure/README.md).
  The 12 pieces correspond to the source's four distinct rails and eight
  Frame 4 instances, a subset of 22 frame instances; the full original
  assembly is not the print package.
- [BIRDS4-FM Assembly Procedure, Rev 3 (Aug 3 2020), step 31](https://github.com/BIRDSOpenSource/BIRDS4-ProceduresAndReports/blob/d7eadd98f5327e1ddea82b640293d49bfdb09555/Procedures/BIRDS4-FM%20Assembly%20Procedure.docx),
  Kyushu Institute of Technology. Source SHA256
  `014483efd59560b8d35ea6225f8155b8cc7961a92f0e4a19bb08c81b2616bcf4`.
  MIT [license](../drawings/freecad/rail_mockup/LICENSE-BIRDS4-PROCEDURES.txt);
  illustration is a resized JPEG of the upstream step 31 embedded PNG.
  The original step is a real metal assembly with fasteners and controlled
  torque. This practice route deliberately excludes those process steps
  and cannot be substituted for upstream hardware.
- [Mesh manifest](../drawings/freecad/rail_mockup/mesh_manifest.json) records
  exact STEP hashes, quantities, bounds, mesh hashes, and FreeCAD version.
  [Exporter](../drawings/freecad/rail_mockup/export_rail_mockup.py) works in
  FreeCAD's Python environment, imports each original single-solid STEP,
  rotates/translates it to non-negative print coordinates, and tessellates
  at nominal scale. No geometry edits or flight CAD changes.
  [Verifier](../drawings/freecad/rail_mockup/verify_rail_mockup.py) uses
  Python 3 standard library from this checkout; verifies ZIP, per-file
  SHA256, finite vertices, each undirected edge twice, quantities and bounds.
  Five mesh checks passed, 20 offline software tests passed. FreeCAD
  compound export of the 12-part full-assembly subset crashed on this host;
  no independent assembled mesh or slicer verification claimed. Existing
  frame extraction and the published illustration control the visual layout.
  The mesh package is not a manufacturing or structural inspection drawing.

Next: develop the coherent **passive frame closure stage** using the
remaining cross-members from the same pinned assembly. Reconcile the
source's grouped hardware solids with the original steps and introduce
bench-only removable joining only when fit is supported. Keep the
machined frame, electronics, safety inhibits, G1 and flight release open.
