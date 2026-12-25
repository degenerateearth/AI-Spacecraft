# Degen-1 first desk build — Rev A (EC-029)

**Civilian educational bench, not a spacecraft, flight release or payload
mount.** Goal: take a picture of Earth and get it onto paper eventually.
This kit is the cheapest real practice stage: a camera-to-page exercise
with a separately supported nominal 1U frame model. They do not connect
electrically or structurally. No launch, RF, custom power or battery.
Physical sample count is zero. Do not order flight parts from this repo.

## Start in one place

[Download the small starter kit ZIP](../starter-kit/degen-1-desk-kit-rA.zip)
or work from the branch checkout. The ZIP requires no full 39 MB repository
download, contains the two STL sets, exact parts guides, printable target,
offline software, relevant source STEP files and licenses. Extract it into
a new folder and open README-FIRST.md. The full upstream assembled STEP
and the engineering record are deliberately not duplicated in the kit;
read them in the full repository via the links in README-FIRST.md.
Linux synthetic-path and ZIP checks are documented below; Windows,
physical printing, camera, and frame dry fit remain NOT RUN.

## One bill of materials

Use what you already own. Prices reflect the specific listings checked
Dec 20–22, 2026, not a quote. Do not buy tools or equipment to substitute
for existing items; choose a stage you can build with what is on hand.

| Stage | Exact item / quantity | New cash |
|---|---|---:|
| A — no equipment | Existing computer with Python 3, Pillow, browser, free storage | $0 |
| B — camera | Existing Windows 11 PC with working built-in camera; or 1 Logitech C270 960-000694 with stock mounting clip and USB-A cable | $0 or $19.99–29.99 |
| B — target | One 300 × 220 mm minimum scrap corrugated base; one 200 × 165 mm stiff card + 70 × 70 mm scrap; one 190 × 130 mm paper patch | On hand |
| B/C — shared supplies | Tape, about 2.4 m total for target (0.4 m) and all passive frame parts (2 m); metric ruler, marker, scissors, scrap card for props; optional paper/ink | On hand or 1 ScotchBlue 2090-36AP roll $5.80 |
| C — rail and crossbar models | 4 distinct rails; 8 brackets; 8 crossbars (two each BP2/BP3/BP4, one BP1/BP5). 150 g estimated PLA allowance including scrap; **not** slicer mass. 1 kg spool Printed Solid Jessie PS-JPLA-TR-175 $19.99 (gray alternative PS-JPLA-GM-175 $24.99) | $0 if compatible printer and filament available; otherwise spool $19.99 |
| C — printer | Existing/borrowed compatible PLA printer, normal safe removal tools and slicer; or print service quote | Unknown if unavailable; do not buy printer |

Combined out-of-pocket if all supplies, camera, host, and printer on hand:
**$0.** With existing camera/host/printer and buying spool and tape:
**$25.79** (gray $30.79). With same host/printer but missing compatible
camera and supplies: **$45.78–55.78** for transition spool, tape and
one C270 (gray $50.78–60.78). Shared tape counted only once. Excludes
sales tax, shipping, print failures and electricity; service charges,
missing ruler/tools, computer/monitor or USB adapters not assumed. For
the latter, first get a real quote or skip frame stage. No spending
required by this document.

No PC webcam? [EC-034 phone photo route](Phone_Photo_Bench.md) uses an existing JPEG-capable phone, data cable and trusted PC with the same target stand, for $0 if already owned. No new camera mount, and physical import/capture not verified.

No printer owned? The separate [staged print-service handoff](Passive_Print_Service.md) includes all ten unchanged meshes and exact copy counts, plus a documented $0.10/g example. Actual quoted cost and print availability remain unknown; the original starter ZIP is frozen.

See [tabletop guide and order routes](Tabletop_Photo_Bench.md#parts-tools-and-complete-cost-assumptions),
[rail guide and dated spool/tape prices](Passive_Rail_Mockup.md#start-here-what-to-obtain),
and [frame guide](Passive_Frame_Mockup.md#parts-and-tools). Recheck
availability before using any price; no purchase or supplier contact occurred.

## Build order and evidence

| Step | Do this | Pass condition |
|---|---|---|
| A | [Offline demo](../software/offline/README.md#start-here-no-hardware-demo) | One synthetic recovery, digest matches, labeled page opens. |
| B1 | [Target stand](Tabletop_Photo_Bench.md#assemble-and-capture) and stock camera setup | Stable target/camera, four distinct marks and fresh ID. No computer/camera on cardboard. |
| B2 | [Capture and verify](Cabled_Camera_Bench.md#capture-and-verify), distinct original/sender/receiver files, fresh run directory | Visual marks and ID, verified 640×480 RGB JPEG ≤100,000 bytes, matching SHA-256, local-rehearsal page. Wrong digest fails. |
| C1 | [Print one rail and two brackets](Passive_Rail_Mockup.md#layout-and-assembly), label and dry place | All three rest freely, slots correspond visually. Stop if blocked. No screws, glue or force-fit. |
| C2 | Complete remaining three rail pairs, then [print one BP2 and dry fit](Passive_Frame_Mockup.md#supported-dry-layout-no-fasteners) | Rail pair and bar can rest without force; complete the other seven bars only after pass. Keep all models supported on table. |
| C3 | Complete supported end-ring layout | 20 identified parts, ±2 mm visual teaching envelope, no held/forced joint. If it fails, store separate pieces. No load or chassis claim. |
| D (optional) | Take a second real photo of the passive layout next to the fresh card using the already-safe camera; keep shell fully supported and outside the camera/PC mount. Use a fresh run folder and ID. | Four marks and ID remain visible in archive; photo proves appearance only, not fit/strength/capture in/on a spacecraft. Record separate physical shell checks from photo checks. |

No requirement to complete C when printer access is absent. Do not put
a camera or electronics inside the model; it lacks verified structural
retention. No new power connection is part of C. In step B, use stock
camera only as documented by its manufacturer. Paper printing optional:
only a real Earth image from Degen-1 printed on paper qualifies as The
Print Test.

## One first-use record

Copy the checklist into a new local text file called
`first-use-YYYYMMDD.txt`. Keep the source image and original evidence,
including failures. This is for the builder, not a certification.

- Date / builder alias (optional) / kit revision / GitHub commit:
- Host/OS, Python/Pillow versions, camera exact model:
- Purchases / items already owned / actual shipping and costs:
- Stage A synthetic result, manifest and preview filename: PASS / FAIL / NOT RUN
- B1 target stable, camera stable, fresh ID, distance: PASS / FAIL / NOT RUN
- B2 original filename, distinct sender and received file, archive ID, SHA,
  normalization dimensions/mode/bytes, visible marks, wrong-digest rejection:
  PASS / FAIL / NOT RUN
- C1 printer/profile/material, actual scale, rail/bracket dimensions and
  dry-placement photos: PASS / FAIL / NOT RUN
- C2 BP2 free fit, remaining bars correctly identified: PASS / FAIL / NOT RUN
- C3 lower/upper ring and side photos, measured envelope (without load):
  PASS / FAIL / NOT RUN
- D optional second image and archive: PASS / FAIL / NOT RUN
- Problems/contradictions, next safe corrective step:
- Real paper print: NOT RUN unless actually printed; this is NOT The Print Test.
- Optional 30-second video: wide view of real kit, close view of ruler and
  fresh ID, real result (or failure), date/commit. No rendered or synthetic
  result represented as physical evidence.

For an integrated classroom kit rather than the split desk exercise, see [EC-035](Integrated_Education_Kit_Alternatives.md). A $128 electronics kit is a conditional lead only; no delivered quote, matched revision or safe operational demonstration verified.

## Next documented integration gap (not a choice of flight hardware)

C270 dimensions from [Logitech's original setup manual](https://www.logitech.com/assets/46735/4/hd-webcam-c270.pdf)
are about 31.91 × 72.91 × 66.64 mm, while the simplest modeled central
rail-free strip from the nominal BIRDS-4 rail envelopes is 63 mm across
X (±31.5 mm); the width is not demonstrably accommodated in that strip
with the stock clip or cable. This comparison is not a full collision
model or a declaration that all orientations fail. Keep the stock
camera external rather than force a fit.

For later **ground-only** compact camera research the Adafruit **5733**
is a concrete low-price option: [maker page](https://www.adafruit.com/product/5733)
lists 25 × 8 × 4.5 mm PCB, 640 × 480, UVC, included USB-A adapter cable,
price $6.95 and in stock (checked Dec 23); [DigiKey 1528-5733-ND](https://www.digikey.com/en/products/detail/adafruit-industries-llc/5733/21839820)
lists $6.95 and maximum body height 4.8 mm; stock listing active, tariff
and delivered price unverified; ordinary ground delivery displayed
$8.49, illustrative $15.44 before tax/other fees. The bare board and
cable/connector envelope, mounting-hole geometry and strain relief are
not controlled by these dimensions; no enclosure or mounting is supplied.
Do not buy or install this as a drop-in camera. A compact **enclosed**
USB camera or documented factory carrier remains preferable for a
novice; DFRobot [FIT0701](https://www.dfrobot.com/product-2089.html)
also bare, 30 × 25 × 21.4 mm, $10 at [DigiKey](https://www.digikey.com/en/products/detail/dfrobot/fit0701/13166487),
stock shown, not a drop-in. Arducam UB022901 manufacturer listing
[40 × 28 × 45 mm enclosed module](https://www.arducam.com/arducam-imx179-usb-camera-with-case-ub022901.html)
but current exact US single-unit purchase route and full bracket/cable
envelope not verified. No component accepted/released. Next meaningful
ground integration work: compare documented enclosed camera with all
parts/clearances known against existing nominal passive shell or choose
existing documented CubeSatSim enclosure/ground-only training
configuration; don't invent an internal bracket or power system to close
a paper fit. G1, D1-STR-001, original battery/charger, harness, spacecraft
integrated fit and Print Test remain open independently of this exercise.

## Reproduce and verify the kit

Rev A is frozen at commit
[`e7677a61c35b557ad6d6e5afa6946eb273f4b744`](https://github.com/degenerateearth/AI-Spacecraft/tree/e7677a61c35b557ad6d6e5afa6946eb273f4b744).
Do **not** rerun the Rev A generator against newer documentation expecting
the same ZIP. Use a separate checkout of that commit for byte reproduction
or simply extract the already-published ZIP. The current branch guard
refuses to overwrite the frozen archive on drift.
[Reproduction audit and current milestone status](Build_Readiness_Snapshot.md)
identifies the supplementary documents that are not in the ZIP.
The archive includes a SHA-256 manifest; open README-FIRST.md after
extracting, then run `python3 verify_kit.py` to check all bytes. With Pillow
installed, `python3 -m unittest discover -s software/offline -v` and
`python3 software/offline/demo.py demo-output` exercise the same local
software path; the mesh verifiers are listed in README-FIRST.md.
The package is an educational split build and does not admit a structural
or powered CubeSat configuration.
