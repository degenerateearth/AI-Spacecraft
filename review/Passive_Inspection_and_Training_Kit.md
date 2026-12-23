# EC-030 — Passive inspection sheet and documented training-kit route

2026-12-23. **Ground-only / no hardware operation; no new flight component.**
The Rev A desk kit remains the lowest-cost first assembly. This checkpoint
adds an optional actual-size visual inspection aid and identifies a
real, independently documented educational camera/frame kit for a later
training route instead of inventing an attachment or fitting a bare board
to the supported plastic practice shell.

## Printable frame inspection supplement

[Download two-page Letter landscape inspection PDF](../drawings/freecad/frame_mockup/passive-inspection-letter.pdf).
It is a supplement to [first desk build Rev A](Hobbyist_Start_Here.md),
not a replacement for its guides. The existing ZIP remains frozen at
EC-029; download this PDF separately. It contains:

- Page 1: two nominal 100 x 100 mm end-envelope references (viewed from
  +Z), corner labels and upper/lower bar identities.
- Page 2: independent nominal 113.5, 111.5 and 83 mm visual length
  references, a twenty-piece count and evidence blanks.
- 50 mm horizontal and vertical calibration marks on **each** page.

Print at 100% on US Letter landscape, not fit-to-page. Check both scale
bars against a ruler before comparing anything; if either is not
50 mm within 1 mm, use the ruler alone. Work with loose pieces and
the supported horizontal layout in [EC-028](Passive_Frame_Mockup.md).
Use the end diagrams for orientation and comparison against a photograph;
do not stand the model upright or attempt to fit it into the boxes.
The rectangular corner marks are schematic, not mating geometry or
deployer gauges. No electronics, force, fasteners, structural load,
or flight-tolerance claim. Use the separate first-use record for real
PASS / FAIL / NOT RUN values, not a digitally generated image.

**Digital evidence:** ReportLab 4.4.10 generator and PyMuPDF verifier
are next to the PDF. Both 792 x 612 point pages opened and rendered
without visible clipping; the PDF vector dimensions independently
measure two 100 x 100 mm squares, four 50 mm orthogonal calibration
lines, and 113.5, 111.5, 83 mm nominal lengths (rounded to 0.01 mm).
Two builds produced identical SHA256
`da7a73ce4a4e53c20d27a791e417a4a73468c370a94f870b76c4cd2b1bc105b3`.
Digital bounds are not proof of printer scale or margins. Ten prior
mesh checks and 20 offline tests passed. Physical sample count: zero.

## Next learning route: use a documented complete educational kit

The earlier C270 is a stock exterior webcam and stays external.
The small Adafruit 5733 board is not enclosed; the separately listed
Arducam USB modules still do not establish a complete mounted/connector
envelope and current affordable US stock for the exact configuration.
Do not improvise an internal fixture or add a custom power subsystem.
The alternate path, if a future integrated educational simulator is
desired, is the **manufacturer's complete AMSAT CubeSatSim no-solder
training kit**, kept separate from Degen-1. Its camera and matching
enclosure are supplied as part of one documented reference, rather than
assuming a random camera fits the BIRDS shell. No simulator PCB, camera
or enclosure is selected into the Degen-1 flight design.

| Route | Dated cost and availability | Tools and important omissions |
|---|---|---|
| Existing Degen-1 split desk build | USD 0 with all owned, USD 25.79 spool/tape or USD 45.78–55.78 with webcam before tax/shipping/extras; see EC-029 | Owned computer and optional printer; no integrated electronics or flying hardware |
| AMSAT complete CubeSatSim kit, listing identifies current v2.3 | [Official store](https://www.amsat.org/product/cubesatsim-kit/) checked Dec 23: USD 550, US shipping included, page displayed 3 in stock / backorder allowed | Factory-assembled boards and controller/camera, 4-piece printed frame (including camera side), necessary mounting components, prepared media, power cable and included small screwdriver; scissors required. Vendor estimates ~90 minutes. Host/other equipment, tax and service not confirmed. |
| AMSAT v2.0 partially populated PCB set | [Official PCB listing](https://www.amsat.org/product/amsat-cubesatsim-pcb/) indexed four months before check: USD 35 US shipping included, 2 displayed; recheck stock. Kit seller estimates additional ~USD 400 from DigiKey/Amazon, so ~435 before tools/shipping/tax. | Soldering skill, printer/service, SD preparation, components; old v2.0 revisions must not be mixed with v2.3. Not novice-friendly; costs estimate only. |

Vendor resources: [Project overview](https://www.cubesatsim.org/),
[illustrated kit inventory and instructions](https://cubesatsim.org/download/kit-instructions.pdf),
[kit videos](https://cubesatsim.org/kit-videos),
[original project repository](https://github.com/alanbjohnston/CubeSatSim),
[2026 educational build account](https://cubesatsim.org/Meet-the-CubeSatSim.pdf).
These establish a documented educational apparatus and reported classroom
use, not an independent replication or launch qualification. The vendor
PDF is titled kit instructions v2, while store listing calls the current
kit v2.3; the received version and revision-matched manual would need
confirmation before further assembly. No third-party kit files or software
are copied. The upstream code carries GPL-3.0; asset licenses must be
verified before any reuse.

**Choice:** continue the no-purchase low-cost Degen-1 desk route first.
For the later separate integrated training goal, prefer the complete
factory kit over bare-camera modification or the partial PCB option if
the owner chooses a simulator budget and the exact revision is confirmed.
This is an evidence-backed future reference, not a purchase request;
the kit is a higher-cost classroom system, not a drop-in 1U satellite.

A future unpowered receiving check may record listing date, receipt,
exact kit/manual revision, supplied factory camera / enclosure, boards,
brackets, screw/tool inventory, shipping and condition. Verify the
parts against the vendor inventory before assuming compatibility. Keep
all device power disconnected; no charging, RF, antenna work, powered
operation, internal camera modification, or alternate wiring in this
checkpoint. If the manual/version disagrees, stop and mark NOT VERIFIED.
Use the vendor's current instructions rather than replicating electrical
assembly in this repo. If the physical desk build is eventually available,
a photograph of the passive model using the existing external camera
remains the simplest genuine local capture-to-page milestone.

## Next independent milestone

The kit comparison resolves a decision about the *educational reference*
rather than the original flight design. Improve the existing single-desk
guide's novice access and reproducibility with no extra purchase: assess
the first physical print route using documented service pricing or available
slicer evidence; avoid another custom camera mount. Then continue the
remaining original civilian spacecraft design evidence/audit in a
separate path. No claims of physical assembly, actual camera capture,
RF, G1, charger safety, flight BOM, budget, or The Print Test closure.
