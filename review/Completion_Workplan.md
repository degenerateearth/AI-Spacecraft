# Degen-1 engineering completion and self-audit

Checkpoint: 2026-12-03. Scope: civilian 1U Earth-imaging spacecraft and
ground-to-print chain. Goal: get as close as public evidence and reproducible
design work allow to [D1-DES-STD-001](Theoretical_Buildability_Standard.md).
This is a working branch, not a release. Do not merge into main. Do not
purchase, operate RF or hardware, file, or contact third parties in this pass.

## Configuration and claims

Every checkpoint must update the [configuration log](Configuration_Log.md)
with the changes, rationale, affected requirements and budgets, source and
verification links, and remaining limits. Keep it reader-facing; cite the
commit or file diff for the complete set of edits.

- Branch started from `c71f1eb0b3a234c2f0fb9ddcabb7293bf9181bc0`.
- The [detailed-design completeness register](../Components/design_baseline/COMPLETENESS_MATRIX.md)
  describes the current BIRDS-derived design; the earlier mixed-vendor
  [closure register](../Components/phase1_closure/README.md) is historical
  evidence, not the current architecture's BOM. Neither closes G1.
- Compile specifications and offline tests even where a physical interface is
  blocked. Do not use speculative integrated CAD, flight performance or
  simulation outputs to close component evidence or later release gates.
- Preserve original vendor URL, identity, revision, tested conditions and
  local-only/redistribution status. Confidence is scoped to the exact claim.
  Never substitute family or demo-board behavior for an exact part guarantee.

## Exit-criteria ledger

| D1-DES-STD-001 | Starting disposition | Next reproducible deliverable |
| --- | --- | --- |
| 1. Fixed mission and complete functional part coverage | Mission fixed; current component completeness open | Reconcile historical register to current design by function without importing obsolete part selections |
| 2. Exact COTS configuration and evidence | Candidate selections, incomplete properties | Start with radio-rail evidence ledger; then camera current/connector, EPS and battery limits and independent closure work |
| 3. Custom release packages | Partial interfaces/topologies, not released | Package per-assembly specifications, schematic/drawing, constituent BOM, manufacturing assumptions and measurable acceptance tests |
| 4. Integrated interfaces | Radio logical map checked, pin/timing/mechanical and fault interfaces open | Reconcile electrical nets and power states across OBC/EPS/harness/carrier, then mechanical and RF interfaces |
| 5. Traceable budgets | Scalar and hypothetical models available, no current integrated claim | Build input provenance tables, bounds and reproducible separate engineering screens before integrated rollup |
| 6. Fit to 1U/deployer reference | Preliminary geometry and open interferences | Use verified upstream structure geometry and actual tolerances; resolve or explicitly list interference blockers |
| 7. Flight and ground software | Design concepts; no released end-to-end chain | Implement hardware-independent image framing/reassembly, integrity checks and safe-state harness first; do not invent unresolved camera or correct radio register interfaces |
| 8. Build and verification plan | Preliminary integration plan | Specify inspection, assembly order and measurable verification criteria, distinguish executed software tests from future hardware tests |
| 9. Downstream dependencies | Tracked and uncompleted | Reconcile dated public provisional constraints and retain mission-specific approvals, quote/ICD, tests and independent review as downstream |
| 10. Reviewer traceability | Partial; earlier readiness checklist not a current proof | Maintain claim-to-source, calculation, interface and acceptance-check links, then audit each criterion from a fresh checkout |

## First verified checkpoint: archive custody

On the starting public checkout, the detailed verifier rejected 18 checked-in
text sources; each mismatch reproduced the archived size **and SHA-256** by
changing LF to CRLF, without editing the manifest. Git attributes now restore
those 18 exact byte streams on clean checkout. Detailed verification confirms
25 hashes and 36 absent local-only records. The historical verifier now
distinguishes record consistency (52 records, no errors in a public checkout)
from the 27 local-only archive files it cannot inspect. Strict mode in both
scripts rejects missing files; an intentional alteration of a tracked archive
failed its SHA-256 check. Reports are unchanged unless explicitly requested.
No component performance or flight acceptance follows from these checks.

The existing radio pinmap/isolation, harness and inhibit checks passed at the
starting commit. The scalar and thermal scripts ran; regeneration changed
CSV line endings and at least two last-digit floating-point values under
Python 3.12.16. No analytical model result changed classification, and
regenerated CSVs were not committed. Preserve TMI-001's limitations.

## Resume here

1. Extend radio switched-domain inventory beyond the resistor calculation:
   account for C2/C4, switch recommended/load capacitance, the module,
   translator pins, cross-rail paths and board uncertainty by exact source.
   A partial known total is not an upper bound; leave decay time and G1 open
   if the complete envelopes cannot be supported. Separate public gaps from
   later characterized inputs and choose a documented alternate if warranted.
2. Reconcile exact camera and battery evidence and begin offline image
   transport and safe-state tests when hardware-independent. Architecture
   work must not silently redefine the mission, operational spectrum,
   launch/deployer, or application-layer security.
3. Work through the remaining ledger and update this file with verified
   artifacts, operating assumptions, changed status and next tractable step.
   When no independent work remains, audit against all ten criteria and report
   each as met, partially met or blocked with evidence and next owner action.

### 2026-12-03: radio switched-domain evidence checkpoint

[Rail inventory](../Components/design_baseline/D1-COM-001_switched_domain.md)
ties the existing rail parts to exact current sources and identifies a newly
documented quick-discharge switch variant for trade, not substitution. Complete
capacitance/injection envelopes, current-limited startup and circuit release
remain open. Move to additional Phase 1 camera/battery evidence and reversible
offline image-transport work rather than repeating the same radio source sweep
without new evidence. Keep the radio hardware package open in the ledger.

### 2026-12-03: camera, cell and harness evidence; offline image reconstruction

- [Battery](../Components/design_baseline/D1-BAT-001.md): pinned Panasonic's
  exact-model sheet and corrected the inverted height tolerance. Charge and
  discharge test references do not establish pack acceptance limits.
- [Camera](../Components/design_baseline/D1-CAM-001.md): verified the archived
  datasheet hash, sourced and hashed the public STEP, and recorded the 90/95 mA
  listing/datasheet discrepancy. Never treat either number or the nominal CAD
  as release evidence for current limit, optics or contact finish.
- [Harness](../Components/design_baseline/D1-HAR-001.md): documented that both
  nominated insulation diameters are below the selected JST contact minimum;
  recorded the exact catalog alternate for investigation, not substitution.
- [Offline decoder](../software/offline/README.md): reconstructs strictly
  bounded, already-isolated UART records, rejects malformed/duplicate/missing
  records, and trims padding using the trailer. Seven host cases passed
  including an independently encoded/decoded synthetic VGA JPEG and CLI
  rejection without overwriting an existing result. No real camera capture,
  radio protocol, flight software or physical acceptance was tested.
- Public archive check remains PASS with 25 verified files and 38 local-only
  exceptions; the three downloaded vendor files also verified when present.

Next: reconcile the JST contact design against the exact TE tolerances and
JST PA contact drawing; evaluate BQ25172 charger restart and input-current
behavior against primary limits. Separately specify and test application-layer
image transfer using injected loss, retries and whole-file integrity, without
assuming an RF transport payload or calling G1 complete.

Treat the A3200/CSP and AX100 Mode 5 descriptions in
[engineering/05](../engineering/05_Software_and_Operations.md) and CS-101
description in [engineering/07](../engineering/07_Imaging_Payload.md) as legacy
hardware references. Carry over mission requirements, not those interfaces.
For the eventual audit, trace the offline work to CDH-002, PAY-004 and GRD-004
in the [UH-based readiness checklist](Master_CubeSat_Readiness_Checklist.md)
and D1-GS-IMG-001 / D1-GS-PRN-001 in the completeness matrix. The UART decoder
is one small portion of that chain; no readiness row closes on this evidence.
This checkpoint used Pax with a cloud shell, GitHub access, public manufacturer
documents, Python and a locally available Pillow codec. No purchase or paid
add-on was used; this does not verify that identical tools, quotas or run time
are included with the constitution's original $20/month Plus baseline.

### 2026-12-03 scheduled checkpoint: image integrity and EPS reset behavior

- [Offline image transfer](../software/offline/README.md): the capture–transfer
  test recovers a 27,719-byte synthetic fixture after injected loss and
  reordered/duplicate delivery. Whole-file SHA-256 still catches changed data
  with a valid recomputed segment CRC. All 13 offline tests passed (six new)
  under Python 3.12.16 with the optional VGA codec check exercised.
- [EPS](../Components/design_baseline/D1-EPS-001.md): preserved exact TI data,
  derived the conditional programmed charger-output range, and separated
  timer resets from fault pauses. Illustrative restart arithmetic shows why a
  per-window timer cannot close cumulative charge. No part or setting changed.
- [Harness](../Components/design_baseline/D1-HAR-001.md): corroborated the PA
  contact candidate's nominal window; the TE drawing re-fetch returned 403,
  so no new claim about wire tolerance or crimp acceptance was made.

Next: retrieve the exact TE limits or evaluate another documented wire/contact
pair; specify independent safe-state and charge-permission requirements,
including observable state and restart handling; extend ground file handling
from offline integrity to an auditable archive/print artifact. G1 stays open;
no RF or physical test has run. See EC-005 in the configuration log.

### 2026-12-04 checkpoint: offline ground handoff and charging safety

- [Ground archive/print handoff](../software/offline/README.md) preserves the
  verified JPEG and its digest, emits a hashed manifest and a self-contained
  print page with decoded pixels. All 16 host tests passed (three new);
  Python 3.12.16, Pillow 13.0.0. Synthetic capture and injected loss only.
  Pixel/content validation is not browser print-preview or physical printing.
- [Charge permission draft](../Components/design_baseline/D1-EPS-001.md):
  CP-01–04 specify fail-closed sensing and power, reset-resilient allowance,
  local inhibition and a separately established pack envelope. No circuit,
  parameter or physical test is released.
- EC-006 resolved published wire tolerance ranges on paper. Two direct PDF
  download batches did not yield auditable bytes for the preferred exact
  TE/JST copies here. Preserve the cited source revisions and do not
  record an archive hash from a different revision or an error page.

Next: validate the printable page on an ordinary browser, pin exact harness
sources and reconcile PA-only signal and power cavities, and trade charge
permission hardware and state accounting. G1 remains open. See EC-007.

### 2026-12-05 checkpoint: preliminary PA termination matrix

The [PA cavity trade](../Components/design_baseline/harness_pa_cavity_trade.csv)
maps EC-006 to 14 power and 18 signal flight cavities; ten service cavities
are counted but not assigned an alternate. Camera and preterminated coax
remain outside the PA trade. A regenerated worksheet matched the tracked
output, and host tests rejected four altered schedules. The 1.07 g wire-only
mass delta and straight-wire resistance are paper calculations, not a budget
revision or hardware evidence. Further PDF mirror attempts yielded no usable
exact bytes in the shell; prior verified source identities remain documented.

Next: establish browser pagination for the ground handoff, proceed with a
charge-inhibit independence/state-accounting trade, and continue exact harness
source custody and tolerance/tooling reconciliation. Do not choose a harness
alternate without electrical/fit and acceptance evidence. See EC-008.

### 2026-12-06 checkpoint: browser-to-PDF ground handoff

[EC-009](Chromium_Print_Verification.md) verified one-page portrait Letter
and A4 PDFs from the unchanged ground archive CLI and print template.
The verifier checked image bounds, aspect and raster corners plus the exact
maximum uint64 ID and complete JPEG digest. It rejected a fontless PDF
before passing both formats with working fonts. This advances the
software portion of GRD-004; physical paper and live camera/RF are open.

Next: trade charge-inhibit independence and durable allowance accounting;
continue exact harness source custody and tooling/load/routing evidence.
No release, integrated budget revision or G1 disposition changed.

### 2026-12-07 checkpoint: charge-permission accounting trade

[EC-010](Charge_Permission_Trade.md) compares charger/OBC-only control,
always-on bookkeeping and an independent hardware window with a durable
debit before enable. The last is the preferred study, not a selection.
The review model passed four tests over 570 reachable states and 5,700
event transitions for dimensionless allowances 0–8; it assumes durable
monotonic state and a bounded hardware grant. No pack limit or bench result.

Next: screen exact local inhibit and persistence candidates, build the
common-cause fault matrix, and continue harness documentary/tooling work.
R10, EPS-004 and G1 stay open.

### 2026-12-08 checkpoint: charge-inhibit candidate screen

[EC-011](Charge_Permission_Candidate_Screen.md) compared a window detector,
two input interruption options and a journal candidate. The 5.5 V
TPS22917 is unsuitable directly on the nominal 6.0 V charger bus.
Three exact TI PDFs were retrieved and hashed; the Infineon PDF was
read via indexing without usable downloaded bytes. Six shared-fault
cases split physical inhibition from accounting assumptions. No role
is released; R10, EPS-004 and G1 stay open.

Next: screen a non-retriggerable grant approach and independently
observable deny, trade durable freshness versus fail-closed availability,
and continue the separate harness tooling/source evidence work.

### 2026-12-09 checkpoint: affordable prototype sourcing

[EC-012](Hobbyist_Sourcing_Screen.md) adds dated distributor routes and
small-order price observations for charger candidates, PA contacts and tools.
A roughly $1,076 pair of dedicated crimp tools dominates the PA prototype
cost; a $0.52 per-position factory lead is worth checking for a depowered
mock-up, not a flight substitute. No hardware was selected.

Next: verify the exact small mock-up housing/route and tool compatibility;
continue independent charger cutoff, durable state and harness acceptance.

### 2026-12-10 checkpoint: isolated PA connector fit coupon

[EC-013](PA_Depowered_Fit_Coupon.md) ties the two-position JST housing and
with-boss mate to the factory lead's drawing, pins two manufacturer-document
hashes, and defines a small standalone coupon with latch and pin-map
acceptance checks. The six-piece screen is about $1.66 before freight and
bench supplies. No parts ordered or hardware tested; no BOM change.

Next: use this evidence to review the larger housing/routing interfaces and
flight tooling acceptance separately. Continue independent charger-window
and durable-state fault analysis before any first-power-up procedure.

### 2026-12-11 checkpoint: independent charge-window timer screen

[EC-014](Charge_Window_Timer_Screen.md) compares two non-retriggerable
timer candidates and rejects a retriggerable part as sole duration control.
A seemingly safe clear release on the TI candidate can produce a pulse
with a pending input; rearm must therefore be separated from both reset
release and fault recovery. Added sourcing and seven discriminating
verification cases. No nominal charge duration or hardware chosen.

Next: review a deny-dominant rearm topology and independently observable
current versus permit state; model stale-ledger recovery explicitly before
attempting a released schematic or powered prototype.

### 2026-12-12 checkpoint: charge-ledger freshness

[EC-015](Charge_Ledger_Freshness.md) gives a counterexample to booting from
a checksum-valid journal after intact rollback. It screens lockout versus a
separate durable frontier and defines rejection of ambiguous pairings. The
bounded Python review check confirms 45 current, 120 stale and 120
counter-ahead observations for abstract capacities 0–8. No circuit, part,
pricing or pack limit was established.

Next: complete the deny/current-observation fault matrix across surviving
rails, disconnected sensing and stuck-on interruption, and keep harness
source/fit closure independent. A physically independent default-deny
path and proven durable state remain prerequisites for a powered proposal.

### 2026-12-13 checkpoint: failure coverage for charger deny and observation

[EC-016](Charger_Deny_Current_Observation.md) defines eight paper fault cases
and an example diagnostic monitor with dated source and sourcing evidence.
Net current at the pack cannot by itself prove the charger branch is off;
confirm all charge paths and ensure that stale or faulty readings cannot
clear deny. No part, limit or schematic established.

Next: map the paper current boundaries against the current EPS feed/return
inventory and screen interruption/observation paths for common-cause faults.
Continue exact harness fit evidence separately; powered work is not released.

### 2026-12-14 checkpoint: EPS current boundaries and RBF diode exception

[EC-017](EPS_Current_Boundary_Review.md) distinguishes the charger output
node, actual pack interface and protected load bus. A remaining body diode
can conduct in one direction after the opposing device fails short, so the
RBF pair alone cannot support a single-fault bidirectional claim. Corrected
the design record, not the hardware. Next: resolve return/EGSE/backfeed
paths and compare separately bounded physical cutoff and observation.

Final self-audit also includes Trace's first-time hobbyist walkthrough:
begin at the public repo landing page and use a clean anonymous checkout.
Follow public links without private notes; verify discoverability of the
review branch, reader instructions, reproducible offline demo, exact
small-order parts, realistic total costs, wiring and safe first-power-up
limits. Flag current gaps and contradictions; do not energize hardware
or equate a plan with reproduction or flight readiness.

### 2026-12-15 checkpoint: hobbyist cold-start rehearsal

[EC-018](Configuration_Log.md) gives a first-time reader on the review branch
a [no-hardware image-to-print demo](../software/offline/README.md#start-here-no-hardware-demo).
The printed-page preview is plainly labeled synthetic; the example neither
uses the camera nor exercises a wire format, RF, or a physical printer.
The same command is exercised in the test suite, including archive hashes,
overwrite refusal, and a missing-dependency error. The default branch still
lacks a discoverable handoff to this branch; keep that as an audit finding.
This fixes one reproducibility barrier, not bench or flight readiness.

Next engineering priority remains explicit return, EGSE, and backfeed mapping
before cutoff/observation selection. The hobbyist audit must still check parts,
landed cost, assembly, safe power-up and verification from a cold start.

### 2026-12-16 checkpoint: service and return paths

[EC-019](Service_Port_Return_Backfeed_Review.md) inventories return pairs,
alternate bonds and the service signal groups. The chip families have
different programming-entry contracts, so the generic pin name does not
release a connection. Next, resolve the target and external tool boundary,
annotate exact rails/return joins and compare the charger cutoff with a
distinct observation path. Continue exact, small-lot sourcing only where
the interface is bounded. No physical validation credit. The synthetic
preview's archive integrity was reproduced, but browser Letter pagination
remains unverified, independent of this engineering checkpoint.

### 2026-12-17 checkpoint: charge cutoff placement

[EC-020](Charger_Cutoff_Placement.md) rejects TS/STAT and the existing load RBF
as substitutes for a dedicated charger cutoff and observation. Retains an
input-side concept for comparison, not selection; an output-side candidate
must resolve OUT voltage sensing and local capacitor behavior. Next define
exact capacitor and return joins, then bound the residual, reverse and
alternate currents for the independent cutoff and observation trade.

### 2026-12-18 checkpoint: residual charge accounting

[EC-021](Charger_Residual_Charge_Bound.md) maps which bypass and bulk
capacitors would remain on the live side of each retained interruption,
without inventing ground bonds or a fitted schematic. It records a
fail-closed charge bound at separate charger and pack boundaries. Both
options remain unbounded with the current evidence. Next resolve the
converter residual/reverse envelope, complete the physical capacitor and
return inventory, and establish the pack allocation before comparing
complete costed options. No powered step is released.

### 2026-12-19 checkpoint: reuse-first bench baseline

[EC-022](Reuse_First_Bench_Baseline.md) adopts AMSAT's staged flat-sat
workflow for the first bench milestone, retains BIRDS as the nearest 1U
interface reference, and holds PyCubed as a documented but non-drop-in
alternative. Lead with a modest host/camera rehearsal independent of the
unreleased spacecraft power system. Next make the capture recipe
reproducible, then verify one exact economical camera/host/cable combination
and its pass/fail checks. December 2028 is a hobbyist build planning horizon,
not a launch or readiness claim. Prior charger evidence and G1 remain open.

### 2026-12-20 checkpoint: cabled camera recipe

[EC-023](Cabled_Camera_Bench.md) documents the exact stock USB camera and
no-new-parts alternative, the capture-to-page steps and objective acceptance
checks. The software normalizes a bounded still, preserves the original,
and provides a sender digest independently of the receiver copy. Next
exercise the written recipe on a real host and camera when authorized;
for independent work, make the public bench entry point easier to discover
and audit without treating the rehearsal as flight evidence.

### 2026-12-21 checkpoint: tabletop assembly, Rev A

[EC-024](Tabletop_Photo_Bench.md) adds an on-hand cardboard target fixture,
the stock mounting options, the cabled layout, parts and cost assumptions,
assembly order and a fill-in pass/fail record. It is discoverable from this
branch's Start Here. Next independent work: cold-read the assembly and
check its linked setup and software path; later capture and record the real
photo on a staffed host when authorized. Main remains untouched; its landing
page may not point to this branch. No spacecraft hardware or gate closure.

### 2026-12-21 checkpoint: full-size target, Rev B

[EC-025](Tabletop_Photo_Bench.md#optional-full-size-target-template) adds a
single-page, offline target template with cut and fold lines, four distinct
marks, a fresh ID field, and two independent scale checks. Hand-cut assembly
stays the default for builders without a printer. An anonymous checkout
confirmed that this branch's Start Here leads to the bench, but the public
default README has no pointer to the branch or tabletop guide. Keep that
as a real discoverability gap for the final audit; do not merge main.
Next independent check: reproduce the printed-page layout digitally and
cross-check the entire capture-to-page route using only the linked guides.
No physical tape-up, camera capture or printing verified.

### 2026-12-22 checkpoint: digitally verified tabletop, Rev C

[EC-026](Tabletop_Print_Verification.md) reproduces the optional full-size
target as a one-page landscape Letter PDF and the synthetic local-still
archive as a separate one-page portrait Letter PDF. Geometry, scale bars,
rehearsal notice, full digest, rasterized image and negative digest check
verified; real Windows camera, physical assembly and printing remain
untested. The offline README also links the tabletop build guide; main's
default landing discoverability gap remains. Next independent design
checkpoint: prioritize a bounded, documented 1U physical assembly stage
from the BIRDS reference with exact parts and cost, not further optional
tabletop refinements. Respect unresolved G1 and power safety holds.

### 2026-12-22 checkpoint: passive 1U rail practice

[EC-027](Passive_Rail_Mockup.md) identifies the actual BIRDS-4 Rev 3
mechanical procedure and extracts the four distinct rail and eight bracket
instances for the step-31 educational practice set. Five closed STL meshes,
manifest, license, layout and original step image are provided. One rail
and its two brackets first, repeat for the other three only after a real
visual dry-fit; ordinary PLA and removable tape, no load/flight torque.
Current small-lot prices and conditional cost recorded. Mesh checks and
20 offline tests pass; no slice, print, physical fit or metal hardware.
Next: passively close the frame with documented cross-members from this
same source (grouped fastener solids need separate accounting), rather than
more tabletop-card refinements. Main unchanged; G1 remains open.

### 2026-12-22 checkpoint: supported passive frame closure

[EC-028](Passive_Frame_Mockup.md) extends EC-027 to twenty plastic pieces,
four rail pairs and eight end-ring bars. Five new nominal closed meshes,
manifest, license, position key, documented material cost and supported
dry-placement order are published. Isolation of the two grouped source
bar bodies and the omitted small solids is explicitly recorded; no
standalone structural assembly or physical fit is established. Both
mesh archives and 20 offline tests passed. Next consolidate the two
separate educational build paths into one cold-start milestone card with
an honest path from photo bench and passive shell toward a real 1U
prototype; identify the next specific, documented civilian integration
blocker without adding a new custom powered subsystem. Keep main, G1 and
all power/flight holds unchanged.

### 2026-12-23 checkpoint: download-and-build desk kit

[EC-029](Hobbyist_Start_Here.md) packages the first desk assembly as a
single 1.14 MB downloadable archive, with a shared cost/BOM, evidence
record, linked guides, original nominal STEP subset and MIT notices.
Fresh isolated extraction confirmed 50 expected files, all ten mesh
checks and 20 offline tests; local synthetic demo recovered missing
segment 10/19, with byte-exact archive and labeled page. Model remains
supported, unpowered plastic and separately located camera. The C270
stock enclosure is not established to fit in the shell; a $6.95
bare-board UVC candidate was screened but lacks enclosure/cable
mounting evidence. Next independent work: choose a demonstrably
documented enclosed compact ground camera configuration with a real
US small-lot order route, or reuse an educational enclosure and
mechanical practice route rather than improvising a mount. Do not
promote any camera to flight or abandon the original mission; keep
G1 and power holds open. Main's public discoverability gap persists.

### 2026-12-23 checkpoint: passive inspection and documented training route

[EC-030](Passive_Inspection_and_Training_Kit.md) adds a printable two-page
100% Letter inspection supplement: two 100 mm end envelopes, four
50 mm scale bars, 113.5/111.5/83 mm length references and inventory
record. Digital dimensions, render, deterministic hash, ten mesh and
20 offline tests passed. EC-029 ZIP unchanged; separate PDF linked
from branch start. AMSAT's documented complete no-solder CubeSatSim
listed $550 shipped US, three in stock; $35 partial PCBs and estimated
$400 additional parts do not give a novice-ready kit. Prefer existing
split desk build for low cost, and manufacturer kit as a separate
future integrated educational reference instead of a new camera mount.
No new procurement or integration release. Next independent work:
evidence-based affordable first print access and remaining original
civilian design/audit; no powered simulation hardware, flight purchase
or main merge. G1 and all physical checkpoints remain open.

### 2026-12-23 checkpoint: printer-free access to passive model

[EC-031](Passive_Print_Service.md) packages all ten previously verified
STL files unchanged into a standalone print-service handoff ZIP, 20
pieces split into four sequential batches (3/9/1/7) with quantities,
hashes and MIT notice. Faribault official policy and fall 2026 bulletin
document $0.10/g; $2 for a 20 g pilot or $15 for a 150 g allowance are
illustrative, not quotes. Owatonna request form supports PLA; fee unknown.
No buying printer, contacting or submitting; test first pair and first
bar before ordering remainder. Two deterministic builds, independent
package verification, ten mesh checks, digital PDF checks and 20
offline tests passed. No slice/print/fit, no new flight components
or gate closure. Next: prioritize remaining civilian design evidence
and cold-start audit, not additional passive-only convenience work.

### 2026-12-24 checkpoint: source flight evidence and partial cold-start audit

[EC-032](Reference_Mission_Evidence.md) distinguishes actual BIRDS-4
Earth-image return (two reporting counts preserved) and reported
power-related losses from BIRDS-5's March/October 2023 unresolved
communications evidence. Later ZIMSAT-1 operation statement is recorded
without claiming technically verified recovery. Two PDFs hashed; no
redistribution. Updated architecture/source register and README to
prevent heritage/budget confusion. Fresh main checkout still lacks
starter-branch pointer; main not changed. Fresh engineering checkout
verified 100 local file links, original 50-file archive, synthetic
recovery image, 20 tests, ten meshes, print handoff and inspection PDF.
Physical trials and flight release remain NOT RUN; this is not the
final hobbyist or engineering audit. Next prioritize a tractable
civilian component evidence gap, not another passive cosmetic change.

### 2026-12-24 checkpoint: camera-family source and real photo rehearsal

[EC-033](Reference_Camera_and_Real_Image_Rehearsal.md) verifies BIRDS-4's
OV5642 family from the mission newsletter and Kyutech thesis, but
not the original module/lens SKU. Legacy B0068 is unstocked in three
U.S. routes; its B006801 successor costs $51.24 on demand with ETA
unknown at RobotShop, not a confirmed substitute. Identified official
BIRDS CC BY 4.0 dataset v2; download did not complete. Separately
ran local file-to-print path with NASA historical Earth photo:
49,075-byte normalized image, matching digest/pixels, negative digest
test and 20 offline tests passed. No BIRDS raw bytes, hardware,
physical print, RF or flight readiness. Next independent work:
only a practical and independently documented civilian assembly/
component alternative with exact availability and identity, rather
than deeper analysis of an unavailable legacy camera. Existing
tabletop parts, G1, power safety and main unchanged.

### 2026-12-24 checkpoint: owned phone alternative and size limit evidence

[EC-034](Phone_Photo_Bench.md) adds an existing-phone route using the
same assembled target and independently documented local USB photo
import, zero incremental cost where all listed gear is owned.
A 12 MP EXIF-rotated synthetic JPEG matches the correct restored
orientation and archive; 24 MP over-limit JPEG and wrong digest reject
without output. 20 regression tests passed. Two-source indexed Seeed
webcam price/stock and official Pi Zero case compatibility checked,
but no verified internal mount or complete available Pi assembly.
Keep existing USB/phone route, no new product or mounting release.
Next: prioritize a genuinely different documented civilian education
assembly path or a consequential source-backed open design issue;
do not repeat camera shopping or passive-only refinements. Physical
bench, integrated fit, G1, flight and Print Test remain open.

### 2026-12-25 checkpoint: integrated educational kit availability

[EC-035](Integrated_Education_Kit_Alternatives.md) screens MySat Basic,
PROVES and Artemis as independent alternatives. Two publicly linked
MySat maker guides retrieved and hashed: updated 2026 Basic excludes
solar option, 16 printable pieces and 91.5 g nominal mass; $128
electronics listed, illustrative $137.15–143 before other costs.
Documented assembly with revision/shipping/redistribution/physical
acceptance gaps; no selected kit. PROVES actual school flight-assembly
precedent, $100 old V2 deposit toward $3,000 sold out, v3 quote unknown;
CPP/NASA dates not reconciled to actual Taygeta image return. Artemis
under-$5k development target, inquiry only. Pinned public licenses
checked; no third-party content imported. Keep prior first desk build,
not additional shopping; next focus on consequential audit of
buildability dependencies and discoverability. No G1 or other
physical gate closure.

### 2026-12-25 checkpoint: first-reader release integrity (EC-036)

[Interim build-readiness snapshot](Build_Readiness_Snapshot.md) maps
the real desk milestone and all ten theoretical exit criteria,
including unresolved main discoverability and physical gaps.
Cold-start audit found three tracked inputs drifted from frozen Rev A.
Independent historical checkout reproduced the 1,140,610-byte
archive with published SHA-256; current generator refuses to write
any non-identical bytes under that filename. Four out-of-archive
relative references documented and linked; no released ZIP changed.
No flight parts, hardware operation, G1 closure, price/stock claims
or actual Print Test. Next: prioritize genuinely consequential
evidence or review gaps; avoid further passive convenience iterations.

### 2026-12-25 checkpoint: clean-host first-use prerequisite (EC-037)

[Exact dependency and fresh-host evidence](Clean_Host_Rehearsal.md)
closes the missing installed-dependency reproduction step for the
synthetic desk demonstration on Linux. Four CPython 3.12 wheels
downloaded and hashed; Windows and two macOS wheels not executed.
A new Linux venv installed from a local verified wheel and ran all
20 tests; extracted Rev A likewise passed 20 tests and 50 hashes.
Corrupted wheel rejected; historic release unchanged. Known
ImageMath advisory and unavailable patched release mean the lock
is only a synthetic-fixture reproduction artifact. Physical capture,
paper/print fit, integrated G1 and mission remain open. Next:
prioritize only consequential evidence for the original civilian
design or the strict final audit; no further desk convenience work.

### 2026-12-26 checkpoint: autonomous pass self-audit (EC-038)

[Strict self-audit and evidence map](Autonomous_Phase1_Self_Audit.md)
repeats a fresh public cold start, tests the package, documents the
root manifest mismatch and evaluates all theoretical and G1 criteria
without awarding closure for a plan. Present pass ends with an
independently unverified, ground-only first desk exercise and an
incomplete spacecraft design. Further speculative or repeated
paper iterations do not remove the material blockers. Resume on new
consequential source or owner-authorized physical/expert evidence;
no flight procurement or release. Main unchanged.

### 2026-12-26 evening checkpoint: owner-directed assembly restart (EC-039)

Owner restarted Degen-1 with a single assembleable hobbyist build as
the priority, not further theoretical refinement. The [conditional
MySat Basic tabletop reference](MySat_Basic_Desktop_Build.md) provides
one documented supplier kit, a complete 16-print inventory, required
tools, dated price assumptions and stage-by-stage source map. Vendor
now explicitly preorder only, Jan 2027 shipping plan; actual delivered
revision, landed cost, no-solar second-plate final closure instructions
and physical checks remain HOLD. Pinned firmware source supports
original stored JPEG handoff to local browser; no new live code or
device test. First useful next task: locate the precise vendor
post-2026 Basic top/rail closure instructions and verify matching
frame and host requirements without inventing substitutions. Preserve
prior desk kit and flight evidence gaps. No purchase, operation, launch
or main merge.

### 2026-12-27 checkpoint: exact manufacturer print-file handoff (EC-040)

[Source-file and illustrated guide review](MySat_Basic_Print_Inventory_Review.md)
adds a ten-file pinned [print inventory](MySat_Basic_Print_Inventory.csv)
with individual byte lengths, SHA-256, URLs and copy counts
(16 total, vendor nominal 91.5 g). Actual PDF illustration review,
main guide pp.43–47 and supplemental Basic table pp.9–11, still
does not establish exact no-solar final closure. No files reused
or copied, no new kit selection, price still $128 preorder,
no physical fit or quote. Next focus an independently useful
assembly readiness step: exact delivered-revision/host and safe
vendor-supported setup prerequisites; find primary Basic closure
source if available, never invent. No flight changes, procurement,
hardware operation, main merge.

### 2026-12-27 afternoon checkpoint: host/revision inventory (EC-041)

[Host readiness and delivered-version checklist](MySat_Basic_Host_Readiness.md)
makes the existing desktop guide's computer stage specific, identifies
vendor package V1.4.1 support bounds and plugin IDE minimum, and
distinguishes published prerequisites from actual installation.
No delivered kit or owner-PC inspection, no firmware/device test.
Remaining independent task: evaluate whether the locally displayed
JPEG can be saved byte-for-byte via an ordinary browser on a harmless
fixture matching the documented display mechanism, without a device.
Only claim the tested host/fixture; actual Windows/kit image export
remains a physical gate. Do not repeat the closure search without new
evidence. Preorder, Basic closure, physical fit/setup and actual photo
acceptance still open; no flight, purchase or main changes.

### 2026-12-27 evening checkpoint: cold-start remaining gate (EC-042)

[MySat Basic completion gate](MySat_Basic_Completion_Gate.md) records
the six first-use questions and actual synthetic JPEG display
observation. Browser media save was refused on the data-URL
protocol; no original-file export pass. Physical acceptance, quote,
shipped revision and specific plain-Plate closure remain HOLD.
No additional local fixture work addresses those gaps. Seek owner
authorization for a narrowly scoped manufacturer clarification, or
wait for new primary documentation/actual availability; avoid
repeated paper-only changes. No supplier contact, procurement,
operation or flight release.
