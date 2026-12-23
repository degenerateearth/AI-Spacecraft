# EC-028 — Passive 1U frame closure, Rev A

**Ground-only teaching shell, nominal CAD derived, not physically tried.**
This extends [EC-027 rail practice](Passive_Rail_Mockup.md) to the two
end rings of the BIRDS-4 reference frame. It contains no electronics,
metal fasteners, deployed parts, payload support or flight material.
Do not lift, shake, load or deploy the shell. It is a supported dry layout,
not a structurally joined chassis. If the dry layout cannot be held in
place without force, record FAIL rather than improvise a repair.

## Parts and tools

Download the [rail ZIP](../drawings/freecad/rail_mockup/step31-pla-reference.zip)
and the [crossbar ZIP](../drawings/freecad/frame_mockup/crossbar-pla-reference.zip).
Both are in millimetres at 1:1 scale. Use ordinary PLA and the printer's
normal settings, removable tape, ruler, pencil, and scrap cardboard as
loose supports. No glue, screws, heat, drilling or thread insertion.
Do not purchase a printer. The upstream step images are in the
[original MIT-licensed procedure](https://github.com/BIRDSOpenSource/BIRDS4-ProceduresAndReports/blob/d7eadd98f5327e1ddea82b640293d49bfdb09555/Procedures/BIRDS4-FM%20Assembly%20Procedure.docx)
(Rev 3, Aug 3 2020; SHA256
`014483efd59560b8d35ea6225f8155b8cc7961a92f0e4a19bb08c81b2616bcf4`).
Use the pictures to orient parts, not the metal fastening instructions.

| Print file | Quantity | Nominal print bounding dimensions (mm) | Source |
|---|---:|---|---|
| rail1–4.stl | one each | EC-027 | Frames 5A, 5B, 6X, 6Y |
| bracket.stl | 8 | 6.9 × 16 × 10.5 | Frame 4 |
| baseplate1.stl (BP1) | 1 | 83 × 6.9 × 5 | Frame 1 v6 |
| baseplate2.stl (BP2) | 2 | 83 × 6.9 × 5.5 | Frame 1F v12, bar only |
| baseplate3.stl (BP3) | 2 | 83 × 6.9 × 5 | Frame 2 v6 |
| baseplate4.stl (BP4) | 2 | 83 × 5.9 × 5 | Frame 2S v15 |
| baseplate5.stl (BP5) | 1 | 83 × 6.9 × 5.5 | Frame 3 v15, bar only |
| **Total** | **20** | Four rails, eight brackets, eight bars | Passive subset |

The two Frame 7 switch-support parts are intentionally omitted; no switch
or wiring is installed. The two types of grouped Frame 1F/3 source contain
13 solids each. Each largest solid is an 83 mm bar, 2817.640 mm³; the
remaining twelve small solids have lengths ≤4.01 mm. The exporter removes
only these small solids, records their dimensions/volumes and preserves
the bar body. This excludes embedded hardware-like geometry, not an
assertion of any particular fastener design. They are not printed separately.

The eight bars add 19,641.366 mm³ CAD volume to EC-027's 36,444.715 mm³:
56,086.081 mm³ total (about 69.5 g solid at illustrative PLA density
1.24 g/cm³). Allow 150 g planning material for the full set (about $3
of a $19.99 spool); neither this nor weight is a slicer result. At the
same Dec 22 US price check in EC-027, one 1 kg Printed Solid Jessie
PS-JPLA-TR-175 spool is $19.99 in stock, or gray PS-JPLA-GM-175 $24.99.
One ScotchBlue 2090-36AP roll $5.80 also covers the roughly 2 m total tape
allowance. See [EC-027 cost/availability links](Passive_Rail_Mockup.md#start-here-what-to-obtain).
Incremental cash **$0** with owned compatible printer, filament, tape,
ruler, pencil and scrap cardboard; **$25.79** if buying spool and tape
($30.79 gray), plus tax, shipping, electricity and failed prints;
no new tools priced. Service quotes are separate and not known.
The first new part to print after EC-027 is BP2 ×1, not all eight.
The second stage only proceeds if the first bar rests visibly against
its two rails without pressure. Confirm slicer preview and actual cost
before ordering a job; the print orientation is only a modeling choice.

## Position key

![Nominal end-layout key](../drawings/freecad/frame_mockup/end-layout.svg)

Viewed consistently from +Z, not flipped at the bottom: R1 at (+X,−Y),
R2 at (−X,+Y), R3 at (−X,−Y), R4 at (+X,+Y).
At the lower end (−Z), BP2 runs between R1/R3; BP1 between R2/R4;
two BP3 connect the ±X sides. At the upper end (+Z), BP2 runs between
R1/R3, BP5 between R2/R4, and two BP4 connect the ±X sides. Source assembled
envelope is nominally 100 × 100 × 113.5 mm; R3 and R4 are shorter by
2 mm at the bottom. Do not trim R1 or R2 to match them. The lower group
of bar envelopes is near Z −48.25…−43.25 mm, with Frame1F hardware-like
solids extending to −42.75; upper near +43.75…+49.25 mm. Those are
source reference positions, not acceptable printed tolerance stack-up.

## Supported dry layout, no fasteners

1. Complete the earlier EC-027 first rail/bracket check. Lay R1/R3 side
   by side horizontally, marked ends and bracket tabs facing as in
   original step 38. Rest one BP2 between their lower ends, following
   the upstream illustration and lower ring position key. The bar's
   end-hole features should face the corresponding rail features;
   keep each alignment surface visible. Use removable tape only to
   prevent pieces sliding during inspection. Never force a blocked
   hole or mismatch. If the first BP2 does not rest freely, stop.
2. If the first bar fits visually, print the remaining seven bars and
   complete the earlier four rail pairs. Label each by file name
   immediately on tape. Repeat the parallel pair for R2/R4 with BP1 at
   the lower ends, using original step 39. The rails must be arranged
   with their inside faces and brackets facing the intended center.
3. Use the two BP3 to bring both supported pairs together in the
   lower-end square pattern, based on steps 40 and 42. The upstream
   sequence adds a board in between; omit the entire electronics step.
   Work with the rail lengths horizontal on the table and prop loose
   parts with folded scrap cardboard where necessary. Tape is a
   positioning aid only. If the arrangement cannot rest without being
   held, photograph two separate pairs and mark square-layout FAIL.
4. Add upper BP2 and BP5, then the two BP4 at corresponding sides,
   using the upper position key and source step 43 for the frame
   relationship, not its torque or adhesive instructions. Keep
   the shell supported horizontally; do not stand it on its end or
   use either ring as a handle. Stop if adding a bar causes another
   to move or bind. Do not place camera, battery or board inside.
5. Photograph the resting layout from both ends and from one side.
   If supported alignment is not achievable, leave the model as
   separate pieces; do not claim a closed frame. Remove tape and
   store flat after inspection.

## First-use evidence (not run)

| Check | Pass only for this nominal dry exercise |
|---|---|
| Identity/quantity | 20 identified plastic pieces; no Frame7, hardware or electronics |
| Bar length | Each eight bars measures 83 mm ±1 mm with ruler; no warp or damaged mating face |
| First BP2 | Free resting placement between R1 and R3 as shown, both end-hole positions visibly correspond; no force or modifications |
| Ring positions | All eight bars correspond to the correct rail pair and end in diagram; no visibly crossed or reversed rail |
| Visual envelope | Resting end-view approximately 100 × 100 mm, within ±2 mm on each side by ruler for teaching only; rail lengths retain the 2 mm distinction |
| Supported placement | Photos of both rings and side while resting, no load/standing/lifting test; no piece has to be held or forced to keep another in place |
| Evidence boundary | PASS/FAIL/NOT RUN for each; no claim of actual structural, deployer, electrical or flight fit |

Save printer/service, filament, profile, scale, actual material and price,
photo filenames and any failure against this revision. Optional: a
30-second real first-use video can show the labeled pieces, ruler/fit
check and the honest outcome; date and commit in the evidence record.
Keep physical proof separate from generated renders and prompt/output
logs. This is not the orbital Print Test.

## Digital verification and source custody

BIRDS-4 CAD [pinned 3bab47a](https://github.com/BIRDSOpenSource/BIRDS4-CAD/tree/3bab47a0f53410ef79005d21321ff659726f0a1c),
MIT license included in both ZIP archives and retained in
[upstream archive](../SOURCES/components/BIRDS4_Structure/README.md).
[Source assembly extraction](../drawings/freecad/structure_reference/reference_geometry.json)
gives 22 frame instances, of which the two Frame7 are omitted here.
[Crossbar manifest](../drawings/freecad/frame_mockup/mesh_manifest.json)
records original STEP hashes, excluded solids/volumes and export counts.
[Exporter](../drawings/freecad/frame_mockup/export_crossbars.py) and
[standard-library verifier](../drawings/freecad/frame_mockup/verify_crossbars.py)
produce/check the archive. Five new crossbar meshes passed finite
vertices/closed edges, bounds, hash and excluded-volume accounting;
five rail/bracket meshes separately passed their prior checks.
The diagram is an end-view position key, not mating geometry or a
collision analysis. No slicer, printer, fit, stability, metal structure,
electrical system or spacecraft part was validated. D1-STR-001, G1,
power safety and The Print Test remain open. The project has not
released a metal chassis or flight bill of materials.
