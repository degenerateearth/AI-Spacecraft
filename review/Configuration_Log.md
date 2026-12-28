# Configuration log

Rev A — 2026-09-14. Initial issued package for Degen-1. Owner scope: occasional recognizable Earth images, US-operated, nominal 450–500 km LEO, flexible rideshare if it lowers cost/complexity, lowest reasonable COTS build cost, distinct program cost categories and no arbitrary financial ceiling.

Working calculations were revised before this release to add the CS-101 camera, aperture-panel derating, updated stack allocations, Mode 5 radio framing and independent regulator interface. Only the issued imaging configuration is included in the deliverable package. No hardware has been acquired, modified or tested.

The package is a preliminary engineering design with formal open items. Subsequent revisions must log changed assumptions, affected requirements, budgets, vendor revisions and verification evidence. A hash manifest identifies this issue's exact files.
Rev B — 2026-09-14. Updated the constitution and supporting documentation to make the consumer-AI/free-software constraint explicit. Added the eight-category cost ledger, status schema, and AI toolchain boundary procedure. No spacecraft mission, design, or success-level claim was silently changed.

CAD-001 — 2026-09-14. Translated Revision A allocations into a FreeCAD 1.1.3
parametric envelope model. Retained documented Z locations and expanded EPS/AntS
from old sketch placeholders to published envelope dimensions. Assumptions and
23 bounding-envelope overlaps recorded; real material interference is not proven.
Added native/STEP exports, generation script, source traceability, mass ledger,
software verification and O19–O22. No flight hardware, FEA, thermal simulation,
expert review, design release or higher success level results from this work.

PA-001 — 2026-09-15. Audited exactly the existing B01–B16 BOM lines. Added one
component card per line, a sortable master audit, source/order-route check and a
reproducible generator that fails if BOM IDs, quantities or cost allowances drift.
Recorded current vendor facts separately from project requirements, assumptions
and unknowns. B01's public €3,450 listing exceeds its €3,000 base allowance; the
controlled BOM was not rebased. B08 availability remains unconfirmed. No new
component, purchase, supplier contact, test or procurement release resulted.

ERA-001 — 2026-09-15. Selected the University of Hawaiʻi *A Guide to CubeSat
Mission and Bus Design*, Edition 1, as an external development framework and
supplemented it with primary CubeSat, NASA, FCC, NOAA, FAA and future launch-ICD
sources. Audited the full repository against 108 applicable readiness items:
3 complete, 21 provisionally addressed, 26 in progress, 28 not started and 30
blocked. Added O23–O29. Corrected project status from Level 1 to Level 0 with
partial evidence toward Level 1 because internal design closure, hardware,
testing, regulatory approval and expert review do not exist. No architecture or
mission change resulted.

LDG-001 — 2026-09-15. Compared three public 1U launch/deployer paths and
selected a standard EXOpod Nova 1U slot as provisional mechanical reference.
Retained ISISPACE/ISILaunch as the commercial alternate and Voyager/NRCSD as a
lower-orbit fallback. Moved LCH-001 from BLOCKED to IN PROGRESS. Public sources
do not establish an available 450–500 km slot, firm 1U price, mission ICD or
one-year orbit residence. This planning decision changes no component, CAD
geometry, launch commitment, orbit, cost estimate, licensing status or
Constitution success level. Evidence: engineering/09, Launch_Deployer_Trade.csv,
S33–S40, O01/O30/O31 and R03–R05/R11.

PIR-001 — 2026-09-15. Defined the present public-information development phase
and separated work that can proceed now from final closure requiring vendor,
integrator, regulator, test-facility or expert evidence. Added the known
downstream dependency register and reassessed the 108-row readiness matrix.
Retained the public EXOpod Nova baseline as provisional. No external contact,
component, requirement waiver, flight release or success-level change resulted.

THM-001 — 2026-09-15. Executed the approved D1-AN-THM-001 preliminary
transient thermal-power model using standard-library Python and public/project
inputs. Modeled all 1.0635 kg in 11 nodes across 10 orbital, environment,
attitude, heater-fault and conductance cases. Central nominal, cold, hot and
fixed-camera recovery cases do not close battery temperature and stored energy;
a deliberately low-conductance nominal sensitivity closes, making the thermal
interface a controlling design variable. R08/R10/R22 now record simulated
failure; O03 remains critical; THM-002 and EPS-007 moved to IN PROGRESS. No
hardware, paid software, external contact, test, expert review, architecture
change or success-level increase resulted.

TMI-001 — 2026-09-15. Recorded the **Thermal Model Incident** after the owner
challenged whether D1-AN-THM-001 represented an actual vendor part or physical
test. It did not. Reclassified all outputs as HYPOTHETICAL PARAMETRIC
SENSITIVITY — NOT COMPONENT-SPECIFIC, withdrew hardware-validation readiness
credit, reopened R08/R10/R22 interpretation, and instituted a critical-property
evidence gate for component selection and future simulation. Original results
remain preserved as experimental evidence. No hardware was tested and no expert
review occurred.

CMP-002 — 2026-09-15. Added D1-CMP-STD-001 and applied the owner's strict Phase
1 evidence requirement to required spacecraft and ground functions. Generated
an initial 86-row component/property matrix, later expanded to 105 rows after
auditing two Pumpkin structure/panel alternatives. No physical component passed the Phase 1
baseline gate. Corrected NanoDock DMC-3 availability using its current product
page, 2025 option sheet and qualification certificate. Added SkyFox piCAM/FM as
a better documented candidate and marked CS-101 unsuitable while that alternative
exists, without changing the controlled BOM. Archived eight exact manufacturer
documents locally with hashes; excluded copyrighted PDFs from Git. No purchase,
supplier contact, hardware test, baseline component selection or success-level
change occurred.
Six Pumpkin manufacturer documents/pages were then added to the local archive,
bringing the manifest to fourteen exact files.

GATE-001 — 2026-09-15. The owner directed that component evidence closure must
be the first step. Established D1-GATE-001 as the controlling first engineering
gate, ahead of further simulation, higher-fidelity CAD, procurement or integrated
performance claims. Existing preliminary work remains preserved without added
credibility. No component passed, no baseline hardware changed and no purchase or
external contact occurred.

CMP-003 — 2026-09-15. Created D1-CMP-SET-001, a complete proposed operating
set with 19 flight and 10 ground physical-component lines. Added exact COTS
candidates where supported, eight named custom-development assemblies, and five
explicit `NO COMPLIANT PART IDENTIFIED` ground/integration selections. Recorded
the piCAM substitution's bookkeeping-only mass/cost effect. The set is not a
Phase 1 baseline; 0 components were admitted and no controlled BOM, purchase,
hardware, external contact or evidence level changed.

CMP-004 — 2026-09-16. Completed Revision A of the Phase 1 closure review package.
Expanded the earlier 29-line proposal to a 52-record flight, ground and support
register after reviewing 50 additional manufacturer-document URLs and archiving
27 exact retrieved files with hashes. Replaced the proposed AntS family with the
better-documented SAM-S candidate without admitting it; selected bounded ground
components for bench power, antenna, printing, LNA and surge protection; defined
25 custom work packages; and retained 22 evidence-incomplete COTS/configuration
exceptions. Added missing rotator cables/control, nonconductive antenna support,
RF interlock/filtering, protected power, media/consumables, closeout, EGSE,
handling and verification fixtures. Internal register/hash verification passed
with zero errors. G1 remains open: no flight component or custom design was
admitted, no hardware was purchased or tested, and no new CAD, simulation,
performance or flight-readiness claim resulted.

DES-001 — 2026-09-16. The owner clarified that purchase is not a design
requirement and set a viable theoretical spacecraft design meeting educational
standards as the goal. Established D1-DES-STD-001. The completion standard now
requires exact verifiable COTS selections, released custom designs, reconciled
interfaces and reproducible analyses, but does not require purchase, fabrication
or physical testing. Evidence labels remain unchanged: theoretical completion
cannot imply tested, qualified, independently reviewed or flight-ready status.

ARCH-001 — 2026-09-16. Compared the mixed commercial baseline with BIRDS,
PyCubed, OreSat, VST104-Sierra, OpenLST and UPSat using public primary design
records. Selected a BIRDS-derived 1U architecture as the design-development
reference because it best matches the mission and exposes the complete spacecraft
concept. Degen-1 will release its own current avionics layouts and exact BOMs;
unpublished BIRDS core layouts and obsolete parts are not treated as evidence.
OreSat, VST104, OpenLST and UPSat remain subsystem references. This decision
does not close G1, admit a component, validate a performance claim or transfer
flight heritage to Degen-1.

DD-001 — 2026-09-16. Opened the BIRDS-derived detailed-design selection
register and selected exact battery, camera, radio-module, solar-cell,
backplane-connector and principal EPS parts. Added custom OBC, EPS, backplane,
radio-carrier, panel and pack records with explicit release paths. Selected a
passive magnetic-control assembly using one K&J `D84` and two custom 95 mm ×
1 mm HyMu 80 rods based on Quetzal-1 geometry and flight evidence. The magnet
is exact COTS; the rods and retainers remain custom. No Degen-1 dynamics result,
pointing claim, hardware test or transferred flight heritage was created.

DD-002 — 2026-09-16. Selected the D1-ANT-001 architecture: a custom four-element
436.5 MHz canted turnstile based on the tested OreSat feed record and a
four-channel resistor-release system based on Quetzal-1 flight hardware.
Selected exact principal feed, termination, connector, load-switch, burn-
resistor, indication-switch and I/O-expander parts. Defined custom element,
line, mechanism and PCB work packages, prototype geometry, electrical bounds,
interfaces, rejected alternatives and the RF/deployment verification path.
Pinned and archived open-source evidence with license files and hashes. This
selects a custom design direction; it does not establish integrated RF
performance, release reliability, launch compliance or physical test evidence.

DD-003 — 2026-09-16. Selected the D1-STR-001 nominal frame architecture from
the MIT-licensed BIRDS-4 flight-model CAD at a pinned commit. Archived the full
assembly and eleven unique frame STEP files and added a reproducible FreeCAD
extractor. The 22 top-level frame instances occupy a nominal
100 × 100 × 113.5 mm envelope. An all-6061 density calculation gives 152.363 g,
but remains an assumption because grouped upstream parts include hardware and
do not control every material. Selected certified 6061-T6 and a controlled
hard-anodized rail finish for the Degen-1 derivative. Native drawings,
tolerances, fasteners, interfaces, analysis and verification remain open; no
fabrication, fit check, load test or transferred qualification was claimed.

DD-004 — 2026-09-17. Selected the D1-FAB-001 launch-inhibit and front-access
architecture. Replaced the earlier `SDS002` with exact low-current-qualified
`SDS002RULC` switches and replaced the -4.5 V-characterized `SQA403EJ` with
`SiA4265EDJ-T1-GE3`, whose on-resistance is specified at -2.5 V and -1.8 V.
Selected two exact Same Sky switched-jack/plug pairs, a JST ten-position service
interface and seven independently controlled series MOSFET devices. Archived
the pinned BIRDS FAB evidence and current manufacturer PDFs. A reproducible
Boolean checker passes all 43 stated state/single-stuck-on cases. This is logic
evidence only; schematic, PCB, mechanical actuation, worst-case electrical and
thermal analysis, full fault tree and physical verification remain open.

DD-005 — 2026-09-17. Issued D1-HAR-001 as the complete connection-level harness
baseline for the current architecture: one battery loom, five independent
solar-panel looms, three independent deployer-switch leads, one camera cable,
one exact 100 mm U.FL RF cable and one removable service cable. Selected exact
TE/Raychem Spec 55 wire variants, JST PA locking connector configurations,
Molex PicoBlade housings/carrier header, the Hirose RF assembly and Western
Filament PTFE lacing. Selected exact YAGEO Nexensos `32208571` Pt1000 elements
for the five solar panels, while retaining their attachment, lead transition and
readout as custom verification work. A schedule checker accounts for all twelve
assemblies and their preliminary conductor quantities. CAD-routed cut lengths,
camera mating finish, panel lead transitions, strain relief, electrical/RF
analysis and all physical workmanship/test evidence remain open.

DD-006 — 2026-09-18. Paused website work at owner request and resumed radio
interface evidence closure. D1-COM-001 Revision B withdraws unsupported TX/RX
current bounds and transfers the manufacturer-drawn 3.00 +/- 0.1 mm height.
D1-COM-IF-001 records power-range and pin-direction inconsistencies, required
TCXO evidence, carrier connections and release/verification tasks. No hardware
testing, integrated analysis or maturity increase credited.

DD-007 — 2026-09-18. Archived and audited the exact Ebyte product-page demo
without executing vendor code. Conditional generic TCXO settings do not close
exact-module setup. Archived the Chinese manual and Dorji DRF1268T primary
datasheet for an alternative trade; documented its out-of-band power condition.
No substitution or maturity increase. Restored Git HTTPS helper discovery and
pushed prior engineering commits to the existing GitHub remote.

DD-008 — 2026-09-18. Owner directed focus to physical spacecraft. Paused
ground/image-transport work; exploratory host code was not added to baseline.
Reconciled radio DIO2/TXEN with backplane pin 45 now reserved NC at carrier.
Issued complete logical 22-pin module/50-pin carrier mapping; physical isolation
and schematic remain unreleased. Screened Dorji schematic and HopeRF primary
datasheet without promoting incomplete evidence to a replacement selection.

DD-009 — 2026-09-18. Defined proposed onboard radio isolation subcircuit
using two exact SN74AXC4T774PWR, four exact KEMET bypass capacitors and ten
Yageo resistors. Issued 32-pin IC connectivity and eight-channel direction
map; assigned carrier J2.17 enable and J2.49/50 host-side supply. Datasheets
archived and hashed. Leakage/discharge, level/timing compatibility, mass and
schematic/layout remain release work; no hardware test or evidence-gate closure.

DD-010 — 2026-09-20. Added exact 470 ohm passive radio-rail discharge
resistor R11 to the proposed carrier circuit. Archived exact Yageo and TI
evidence; propagated resistor-only EPS load. Reproducible tolerance/TCR
screen reports load and allowable injection threshold, with discharge time
explicitly unknown. Datasheet test loads and reverse leakage were not treated
as spacecraft discharge or forward leakage guarantees. Circuit remains open.

## Engineering completion branch (not a design release)

Branch: `degen-1/engineering-completion`. Base: `c71f1eb`. Main is not modified.
The [completion workplan](Completion_Workplan.md) records the ten exit criteria
and links the detailed evidence. For each new checkpoint, record what changed,
why, affected requirements/interfaces and budgets (or explicitly no change),
source identity/revision, tests and their limits, and unresolved items. Link
the file-level diff and the evidence. Corrections must preserve the previous
claim and its reason for replacement in the log or linked evidence.

EC-001 · 2026-12-03 · [Archive custody and audit ledger](https://github.com/degenerateearth/AI-Spacecraft/commit/768c09a).
Reproduced checkout-only hash failures on 18 archived text inputs. Adjusted
Git checkout line endings to restore source bytes without rewriting evidence
hashes. Updated both baseline verification scripts and the closure README:
ordinary public checks disclose missing local-only sources; strict checks
reject missing files. Verified the 25 then-present local hashes and deliberately
confirmed detection of an altered tracked source. Established the completion
workplan and baseline status. Evidence custody only; no mission requirement,
part selection, budget or accepted hardware claim changed.

EC-002 · 2026-12-03 · [Radio switched-rail evidence](https://github.com/degenerateearth/AI-Spacecraft/commit/edb4603).
Added the exact-source switched-domain inventory and linked it from the
discharge study. A documented quick-discharge switch is an alternate for trade,
not a substitution. Full capacitance, cross-rail injection, startup and decay
bounds remain open; no radio schematic, integrated budget or G1 disposition
changed. See [the rail inventory](../Components/design_baseline/D1-COM-001_switched_domain.md)
for source versions, conditions and verification limits.

EC-003 · 2026-12-03 · [Battery, camera, harness and offline image decoder](https://github.com/degenerateearth/AI-Spacecraft/commit/e405f12cd4deb6fd38e678c30504298ec323c16b).
Corrected the exact battery cell's maximum height from 52.0 to 50.5 mm and
separated standard/low-rate and rapid-charge temperature limits. Archived and
hashed the exact Panasonic sheet and SkyFox integration STEP via public
pointers; kept vendor binaries out of Git. Rechecked the camera datasheet,
logged conflicting typical current figures and left startup current and
lens/contact configuration open. Flagged incompatible JST crimp/insulation
dimensions; the alternative is unselected. Updated the completeness matrix
and the harness check/report to make this limitation visible. No part
substitution, released fit, new electrical limits or integrated budget revision.
Added the offline piCAM reconstruction reference, tests and operator notes;
this contributes to PAY-004, GRD-004 and CDH-002 without closing any. Seven
host tests passed from a clean checkout, including synthetic VGA JPEG
reconstruction; the public archive check passed with 25 verified files and
38 local-only exceptions. No camera, radio or physical hardware was operated.

EC-004 · 2026-12-03 · Reader-facing documentation reconciliation. Backfilled
EC-001 through EC-003 into this main configuration log and defined what belongs
in each future checkpoint. Documentation only; no requirements, parts, budget,
verification results or maturity status changed.

EC-005 · 2026-12-03 · Offline transfer integrity, charger reset evidence and
crimp screening. Added [transfer reference and tests](../software/offline/README.md)
to exercise synthetic capture through selective resend, CRC rejection and
whole-file digest verification. Thirteen host tests passed (six new) using
Python 3.12.16; this advances PAY-004/GRD-004/CDH-002 without closing them.
Pinned TI SLUSDY5 bytes in the [source manifest](../SOURCES/components/LOCAL_ARCHIVE_MANIFEST.csv)
and documented the [restart ambiguity and current screen](../Components/design_baseline/D1-EPS-001.md)
affecting R10/EPS-004, still open. Updated the [harness evidence](../Components/design_baseline/D1-HAR-001.md)
with the JST catalog and nominal margins; no exact TE tolerance or crimp
release. No RF framing, part, budget, mission requirement or G1 state changed.
No purchases, hardware operation, paid add-on or independent review occurred.

EC-006 · 2026-12-04 · Split harness wire/contact trade, analysis only.
Resolves EC-005's missing published finished-wire tolerance; no build release.
[TE drawing 55A0111 Rev R, Table I](https://www.mouser.com/datasheet/2/418/1/NG_CD_55A0111_R-668425.pdf#page=1)
gives 26 AWG at 0.7620–0.8636 mm and 24 AWG at 0.8890–0.9906 mm
(converted from inch limits). Both ranges fail the existing SPHD-001's
1.0 mm minimum in the [JST standard PA catalog, p. 6](https://www.jst-mfg.com/product/pdf/eng/ePA-F.pdf#page=6).
The SPHD-002's 0.76 mm insulation minimum leaves only 0.002 mm for the
existing 26 AWG signal wire, while the nominal 19 × 38 strand area
(~0.15 mm²) is within its 0.08–0.21 mm² window. Its 24 AWG label does
not suffice for the selected 19 × 36 wire, whose nominal strand area
(~0.24 mm²) exceeds 0.21 mm². Areas are geometric estimates from the
nominal single-strand [AWG diameters](https://www.coilcraft.com/en-us/other/awg/),
not measured conductor-area acceptance.

For power only, [TE 55A0811 Rev AA, Table I](https://datasheet.ersaelectronics.com/static/datasheets/te-connectivity-raychem-cable-protection/te-connectivity-raychem-cable-protection-55a0811-10-2-1kf.pdf#page=1)
supports a paper trade: red and black 55A0811-24-2 / -24-0 with the
original SPHD-001. OD 1.0922–1.1938 mm and the nominal 19 × 36 area
fall within its catalog envelope; listed maximum 20 °C wire resistance
is unchanged. Mass delta at equal allocated length is
`(2.30 − 2.00) lb/1000 ft × 453.59237 g/lb ÷ 304.8 m/1000 ft × 2.40 m ≈ 1.07 g`.
For PA-only signals, 55A0811-26 is a less marginal OD trade with SPHD-002;
its 1.0668 mm upper limit exceeds the [camera terminal's](https://www.molex.com/en-us/products/part-detail/0500798001?display=pdf)
1.04 mm maximum, so do not generalize it to the camera cable.

Next pass: pin the exact source bytes and revisions, reconcile the
[D1-HAR-001](../Components/design_baseline/D1-HAR-001.md) material and cavity
schedule by interface, then check exact availability, crimp tooling and
pull acceptance, bend/routing, voltage drop and load/thermal limits. Camera
header finish remains unknown. No physical verification, part substitution,
change to controlled budget, or G1 closure. The power mass difference is a
trade input only.

EC-007 · 2026-12-04 · Auditable offline ground handoff and charger
permission criteria. Added [archive and print reference](../software/offline/README.md)
to the synthetic transfer path. Preserves JPEG bytes, records artifact
digests and writes a standalone print page from normalized pixels.
All 16 offline tests passed, including byte/pixel equality, CLI digest
rejection and no-overwrite (Python 3.12.16, Pillow 13.0.0). This advances
D1-GS-IMG-001 / D1-GS-PRN-001 and PAY-004/GRD-004/CDH-002 without closing
them; browser print preview, paper and real camera/RF remain unverified.
Added [CP-01–04](../Components/design_baseline/D1-EPS-001.md) as draft
acceptance behavior for R10/EPS-004, without changing limits or selecting
hardware. Exact harness PDF byte custody remains open; EC-006 source
references and nominal trade stay intact. No mission, part, budget, G1
status or physical verification claim changed. No paid add-on was used.

EC-008 · 2026-12-05 · Mapped the EC-006 wire/contact trade to the
[PA cavity table and reproducible screen](../Components/design_baseline/D1-HAR-001.md).
Separated 14 power and 18 signal options from ten unassigned ground cavities;
retained the camera/coax exclusion. Recorded the flight wire-only 1.07 g
delta and 20 °C straight-wire resistance as derived trade inputs. Two host
tests passed, including four changed-schedule rejection cases; the 16 offline
image tests and baseline archive check also passed. No released cavity map,
requirements, part, limit, integrated budget or G1 disposition changed.
Exact TE/JST PDF custody, crimp workmanship, routing, load/thermal and
physical verification remain open. No hardware operated or bought.

EC-009 · 2026-12-06 · Added a repeatable
[Chromium PDF verifier](../software/offline/verify_browser_print.py)
and [recorded evidence](Chromium_Print_Verification.md). The unchanged
archive CLI passed the synthetic Letter/A4 tests with one portrait page
each, intact 4:3 image and complete ID/digest. Fontless output was rejected.
Advances the software evidence for D1-GS-PRN-001 and GRD-004 without
closing criterion 7, direct paper output, or RF and live provenance. No
mission, application behavior, interface, part, budget, safety limit, or
G1 disposition changed. No hardware operated or bought.

EC-010 · 2026-12-07 · [Compared charge permission and accounting options](Charge_Permission_Trade.md)
for CP-01–04 / R10 / EPS-004. Added a review-only model and four host tests:
570 states and 5,700 event transitions across allowances 0–8, including
reset, loss of a reservation and ambiguous state. The invariant assumes a
confirmed monotonic debit and independent bounded hardware grant; stale
records and physical inhibition are unresolved. No requirements, limits,
parts, application firmware, integrated budgets or G1 disposition changed.
No hardware operated or bought.

EC-011 · 2026-12-08 · [Screened four charge-permission candidates](Charge_Permission_Candidate_Screen.md)
and documented six common-cause failure cases for CP-01–04 / R10 / EPS-004.
Rejected TPS22917 directly on the frozen 6.0 V bus; support for other roles
is conditional and no substitute was selected. Recorded three TI source
hashes without modifying controlled archives; no Infineon hash claimed.
No part, limit, operating interface, controlled budget, code, or G1
disposition changed. No hardware operated or bought.

EC-012 · 2026-12-09 · Added a
[hobbyist sourcing screen](Hobbyist_Sourcing_Screen.md) for charger
electronics and PA harness tooling. Prefer lower total cost and practical
small-quantity ordering when technical and safety requirements still hold.
Documented price/stock limits and a depowered, bench-only precrimp lead
trade; no assumption that wire is equivalent, and no sourcing or fit
release. No mission, part, integrated budget or G1 disposition changed.

EC-013 — 2026-12-10. Added the [isolated PA fit coupon](PA_Depowered_Fit_Coupon.md)
to resolve the paper-mating question before a larger harness mock-up.
Traced APAPA22K305 Rev 2 to the standard PAP-02V-S and the with-boss header,
pinned two manufacturer-document hashes, recorded small-order pricing and
alternate routes, and added a future latch and two-closed/four-open pin-map
check. Clarified the lead's inside-length tolerance and distinction between
unit- and quantity-tier estimates. Evidence affects D1-HAR-001's fixture
verification path only. Parts subtotal is not landed cost; no controlled
requirements, BOM, budgets, electrical interfaces or G1 disposition changed.
No hardware, RF or purchasing activity. Repository host checks are regression
evidence only; they do not verify the fit coupon.

EC-014 — 2026-12-11. Added the [charger timer and rearm paper screen](Charge_Window_Timer_Screen.md)
for CP-01–04, R10 and EPS-004. Compared exact orderable candidates and dated
small-lot U.S. routes; identified a TI clear-release trigger hazard and rejected
a retriggerable timer as the sole bound. Logged seven fault/observation cases,
TI datasheet hash, ADI indexed-only limitation and remaining physical and
journal evidence. Verified against existing host regressions only. No
requirements, settings, BOM, budgets, integrated interface, hardware or
G1 status changed.

EC-015 — 2026-12-12. Documented why a checksum-valid charge journal alone
cannot recover a spent allowance after complete power loss and intact rollback.
[Review and arithmetic check](Charge_Ledger_Freshness.md) distinguish default
lockout, which costs charging availability, from a separately evidenced
durable frontier, which costs parts and validation. The bounded check
covered 45 current, 120 stale and 120 frontier-ahead observations.
Checked exact FRAM and TPM-spec references; no device or settings chosen.
CP-01–04, R10 and EPS-004 remain open. No interface, budget, hardware or
G1 release changed.

EC-016 — 2026-12-13. Added [eight charger fault cases](Charger_Deny_Current_Observation.md)
that distinguish software intent, physical interruption and independent current
observation. Demonstrated why a net zero can hide charger activity and why
a stale observation is unknown, not a pass. Screened one TI shunt observer and
recorded its datasheet hash and dated small-order listing; no choice released.
CP-01–04, R10, EPS-004, budgets, harness and G1 remain unchanged and open
where previously open. No hardware operated or tested.

EC-017 — 2026-12-14. [Mapped five EPS boundaries](EPS_Current_Boundary_Review.md)
and corrected the D1-FAB-001 claim that an opposed two-device RBF pair
blocks in both directions when one device is shorted. The surviving
body diode leaves a possible directional path. Scoped this paper finding
to the pair, kept positive and return/EGSE gaps explicit, and pinned the
Vishay source hash. CP-01–04, R10, EPS-004 and G1 remain open; no part,
BOM, budget, procedure or wiring selection changed. Added Trace's
cold-start hobbyist walkthrough to the final audit workplan.

EC-018 — 2026-12-15. Added a work-branch Start Here, corrected contradictory
offline README statements, and exposed a self-contained synthetic-image
transfer and print demo for the cold-start hobbyist audit. The demo drops
one segment, confirms incomplete data cannot be released, resends it,
compares the reconstructed JPEG byte-for-byte with the source, and archives
the original and its self-contained print page. Both the page and JSON label
synthetic provenance. Uses the existing in-repo transfer and archive code
from EC-007–009 (parent 6422c0e), plus Pillow; no external imagery. Changes
affect only software verification and reader documentation; no requirements,
interface limits, BOM, budgets, or G1 disposition changed. No added paid
tools or hardware. Main was deliberately not modified. The default public
README still does not direct a new visitor to this walkthrough.

Verification from a clean Linux checkout: Python 3.12.16 with Pillow 13.0.0
installed in a new venv, 18 offline + 4 safety-review + 2 design-baseline
tests passed. Baseline source check verified 25 hashes with 39 known local-only
files absent; 43 Boolean inhibit checks passed (logic only). The documented
demo command recovered segment 10 of 19 and left all three files. This run's
JPEG SHA-256 was `63d25d63822f1c985c039ba51d91f483776442ff202cef0bb21b2abebb414446`;
HTML SHA-256 was `c1858cb36d31552c344cd9c2661cc70ded3fd2e05b3aa30875ebbc7a73090ff8`.
The browser executable on this host was unavailable; this checkpoint did
not reverify pagination or print to paper. macOS and Windows were not tested.

EC-019 — 2026-12-16. Added [a service and return path review](Service_Port_Return_Backfeed_Review.md)
and clarified the D1-FAB-001 service connector hold. Traced five return
boundaries and all ten service cavities by group. The schematic and breakout
do not yet establish that host-driven signals cannot feed an unpowered rail.
Two hashed Microchip programming specs show why the main PIC18 and reset
PIC16 cannot share an assumed MCLR/VPP drive contract. No part selection,
BOM, budget, schematic, wiring, operating permission or G1 change. Public
host regressions verify repository consistency only, not electrical isolation.
Verification: 24 host tests passed; 25 archived source hashes verified with
39 known local-only absences; 43 Boolean inhibit checks passed. The Boolean
model does not cover the analog return and protection paths reviewed here.

EC-020 — 2026-12-17. [Compared cutoff locations](Charger_Cutoff_Placement.md)
and distinguished TS command, STAT indication, input interruption and
delivered-current evidence. Hashed the exact BQ25172 data sheet; scoped
disabled leakage and restart claims to the actual TI conditions. Flagged
output-node capacitance and sensing changes if the cutoff moves to OUT.
Clarified D1-EPS-001's Revision-A values are not a build release and eclipse
does not prove immediate input collapse. Host regressions passed: 24 tests,
25 source hashes (39 known local-only absences), and 43 Boolean checks.
No build, settings, BOM, costs, interface allocation or G1 change.

EC-021 — 2026-12-18. [Partitioned the charger storage and return roles](Charger_Residual_Charge_Bound.md)
at both candidate cutoffs and preserved separate charger-branch and
physical-pack accounting. The exact TI pin-local bypass joins are supported
by the rechecked SLUSDY5 PDF hash; fitted bulk/return joins remain open.
The fail-closed host arithmetic covers delay, finite reservoirs, sustained
sources and allocated uncertainty without netting discharge. Both physical
cases remain unbounded with the current evidence. Six new synthetic unit
tests passed; total 30 host tests, 25 source hashes (39 known local-only
absences) and 43 Boolean topology checks. No hardware, new selected parts,
setpoint, schematic, interface, budget, test release or G1 change.

EC-022 — 2026-12-19. Compared revision-linked AMSAT CubeSatSim, BIRDS-5
and PyCubed primary build, source and license records. Changed work order
to an isolated wired camera-to-page bench milestone before additional
paper-only spacecraft power trades, using the intact no-hardware demo as
its entry point. BIRDS interface basis, R10/EPS-004, CP-01–04, G1,
budgets, BOM and The Print Test criteria unchanged. No hardware or RF
operated, no component selected, no original assets copied, no external
contact. Evidence and acceptance gaps: [reuse-first baseline](Reuse_First_Bench_Baseline.md).

EC-023 — 2026-12-20. [Cabled camera rehearsal](Cabled_Camera_Bench.md)
adds a documented USB-only topology, dated single-unit cost references and
a local-still sender/receiver workflow. Twenty offline tests passed on
Linux, including synthetic wide still, exact archive, wrong digest with
no output, and invalid input. Camera, Windows setup and printer untested.
Touches PAY-004/GRD-004 evidence only; none closes. No flight BOM, power,
mass, data allocation, gate or Print Test status change. No external
contact, purchase or hardware operation.

EC-024 — 2026-12-21. [Tabletop photo bench Rev A](Tabletop_Photo_Bench.md):
documented the hand-cut target stand, normal mounting and stock camera
connection, parts and conditional costs, and an explicit first-use record.
Linked it from the engineering branch landing page. $0 incremental assumes
the listed supplies and compatible Windows host/camera are already owned.
No real setup, capture or print, no purchase, no RF, no custom powered
hardware and no flight BOM, interface, budget, G1 or Print Test change.
Pre-publication Linux check: all 20 offline tests passed, and the Start
Here link, capture section anchor, cut sizes and acceptance record were
checked from the branch checkout. These are not physical test results.

EC-025 — 2026-12-21. [Tabletop photo bench Rev B](Tabletop_Photo_Bench.md)
adds a printable self-contained HTML drawing for the 200 × 165 mm card and
25 mm fold. The manual route, cardboard material, USB interfaces, and
conditional cost baseline stay unchanged; printing adds optional paper
and ink. Anonymous checkout confirmed the branch README links to the guide
and main's README has no branch/bench pointer. Checked SVG size, fold
position, both 50 mm scale bars, Letter page fit by dimensions and absence
of external dependencies. Twenty offline software tests passed. Headless
browser rendering could not run on this host; actual pagination and physical
scale, assembly and capture remain unverified. No flight BOM, budgets,
G1, or Print Test change. Main unchanged.

EC-026 — 2026-12-22. [Digital tabletop check](Tabletop_Print_Verification.md)
published a measured Letter PDF from the existing HTML; added an optional
reproducer and a cross-link from the offline entry point. Fixed the cabled
recipe's receiver-overwrite risk by isolating each trial in a fresh run
directory. Both original Chromium Letter/A4 tests and the independent
tabletop fixture passed: target 199.997 × 164.998 mm, fold 24.9997 mm,
two 49.9993 mm bars; separate output includes all four marks and the
synthetic ID and digest; wrong digest fails without a completed archive.
Twenty offline tests passed. Physical target, camera, Windows shell, paper,
flight assembly, BOM, budget and G1 remain unverified/unmodified. Main
untouched; no hardware, purchase, contact or RF. Next: advance a bounded
1U physical assembly stage rather than expand tabletop-only details.

EC-027 — 2026-12-22. [Passive rail practice](Passive_Rail_Mockup.md):
found the independent BIRDS-4 FM Assembly Procedure Rev 3 at d7eadd98
(2020-08-03), step 31, and distinguished this from the BIRDS-5 bus
reference. Five nominal-scale STL exports from retained 3bab47a CAD,
four different rails and eight brackets, mesh manifest, MIT notices,
dimensioned orientation key and a resized upstream exploded illustration.
Five closed-mesh/hash/bounds checks and 20 offline tests pass. Full assembly
compound export failed on this FreeCAD host; no slice, print, physical
fit, thread engagement or assembly was tested. Costed ordinary PLA/tape,
no flight fasteners, no power or purchases. D1-STR-001 and G1 stay open;
no spacecraft BOM, interfaces, budgets or Print Test change. Main unchanged.

EC-028 — 2026-12-22. [Passive frame closure](Passive_Frame_Mockup.md):
eight end-ring crossbars from BIRDS-4 pinned CAD, five distinct STL
exports with checksums and MIT notice. Frame1F/3 contain 13 solids; one
83 mm body retained and twelve small solids per source excluded with
volume and dimension accounting. Two Frame7 switch-support parts omitted.
Mapped lower/upper rail pairs from assembled STEP and steps 38–43 of the
Rev 3 procedure, skipping all electronics/metal fastening. 20-piece
supported dry layout, no structural joining, no physical fit claim.
Five crossbar and five rail meshes checked, 20 offline tests passed.
Full theoretical solid material ~69.5 g PLA; incremental cost $0 with
owned supplies/printer or $25.79 spool/tape before extras based on today's
price references. Added first-use evidence and optional short video
record. No purchases, slicer, physical trials, RF, flight BOM, interfaces,
budget, G1 or Print Test change. Main unchanged.

EC-029 — 2026-12-23. [First desk build Rev A](Hobbyist_Start_Here.md)
consolidates the two educational paths in a small self-contained ZIP:
50 manifest-backed files (1,140,610 bytes; SHA-256
4b0d7f1a1549c1463b8eff58b77226949e39aca3e2c4845546381dd6ade266cf).
Includes nominal STLs, standalone source STEP files/MIT notices, exact
guides, target PDF, software, and byte verifiers; excludes the 23 MB
full upstream assembly/flight engineering record. Shared BOM/tape counted
once, $0 owned supplies, $25.79 spool/tape, $45.78–55.78 if C270
also missing (before tax/shipping/extras). Fresh extraction verified 50
files, ten meshes and 20 unit tests; demo recovered segment 10 of 19
and archived 9,503-byte synthetic JPEG SHA-256
63d25d63822f1c985c039ba51d91f483776442ff202cef0bb21b2abebb414446.
No actual browser/Windows, physical capture, print, slice or fit in this
checkpoint. Compact camera research: $6.95 Adafruit 5733 board includes
USB-A cable but lacks fitted enclosure/cable envelope; no selection or
mounting. C270 outer envelope not demonstrated compatible with the
nominal central strip. No purchases, new flight design, G1, BOM,
power, RF, integrated fit or Print Test closure. Main unchanged.

EC-030 — 2026-12-23. [Passive inspection and training reference](Passive_Inspection_and_Training_Kit.md):
new independently reproducible PDF, 2 Letter landscape pages; digital
100x100 mm envelopes, 50 mm horizontal/vertical bars each page,
113.5/111.5/83 mm visual length marks and 20-piece count. PDF SHA256
da7a73ce4a4e53c20d27a791e417a4a73468c370a94f870b76c4cd2b1bc105b3,
two builds identical. Render inspected, exact digital dimensions
checked, ten mesh and twenty offline tests passed. Physical paper,
printer, camera and fit NOT RUN. Branch start links to new supplement;
EC-029 ZIP frozen. AMSAT no-solder kit store $550 shipped US, displayed
3 in stock; partial PCB route $35 plus vendor ~400 parts not confirmed
all-in. This is a later separate educational reference, no retrofit,
powered operation or flight part selection. No spend, contact, G1,
flight BOM, power, RF or Print Test change. Main unchanged.

EC-031 — 2026-12-23. [Passive print-service handoff](Passive_Print_Service.md)
adds unchanged existing ten STLs, exact four incremental batches
(3/9/1/7 pieces), per-STL hash/bounds/quantity and retained BIRDS MIT
license in standalone 923,508-byte ZIP. SHA256
30399a021d7fdd6a403b6041e503ac2979c0872b7fd74395e472b8c3b27f88dd;
two builds match. Official Buckham policy and 2026 bulletin $0.10/g,
20/150 g illustrative material allowances yield $2/$15, not quotes;
Owatonna fee unverified (historical free policy not current evidence).
Actual service eligibility, accepted quote, turnaround, printing,
fit and all physical trials NOT RUN. Independent handoff and original
ZIP checks, ten mesh checks, PDF geometry and 20 host tests passed.
No existing starter ZIP/geometry altered, spend, contact, new flight
BOM, G1, power, RF, integrated fit or Print Test closure. Main unchanged.

EC-032 — 2026-12-24. [Reference mission evidence and cold-start checkpoint](Reference_Mission_Evidence.md).
BIRDS-4 image-return evidence (90/80 vs 89/81 distinct source counts),
reported power-related early losses; BIRDS-5 team March/October 2023
no received signals, unresolved cause; October 2025 Zimbabwe
operation claim not reconciled into verified image result. Recorded
two source PDF hashes and references, no redistribution. Architecture
direction unchanged; historical commercial planning budget labeled
separate from desk kit and not derivative quote. Fresh main/branch
checkouts with credential helper disabled: main discoverability FAIL;
100 relative file links existent; 50-file kit, 20 host tests, ten
mesh checks, handoff ZIP and inspection PDF verified; synthetic 9503
byte image matched reference. Physical trial/preliminary design,
G1, integrated fit, power and Print Test remain open. No spend,
contact, operation, new flight BOM, or main merge.

EC-033 — 2026-12-24.
[Reference camera and real Earth photograph rehearsal](Reference_Camera_and_Real_Image_Rehearsal.md)
adds independently sourced OV5642 family evidence, no exact BIRDS module
or lens SKU. Legacy B0068 $72.95 unstocked/12-week listing; newer B006801
$51.24 on demand, unknown ETA, not a confirmed drop-in. Original stock
USB bench path remains least cost. Dataset V2 CC BY 4.0 and file route
identified, no bytes retrieved. Separate NASA AS17-148-22727 real source
181294 bytes; normalized 49075 bytes with exact digest/source and
print/pixel evidence, rejected wrong digest (exit 2, no output), 20 tests
passed. No published image bytes or new camera code, no physical camera,
RF, print, procurement, contact, flight parts, budgets, G1 or The Print
Test closure. Updated evidence source register and branch offline entry
point. Main and prior versioned archives unchanged.

EC-034 — 2026-12-24 Central. [Existing phone photo bench](Phone_Photo_Bench.md).
Adds a $0-when-owned phone/cable alternative linked from the branch
entry, first desk guide and target assembly guide, without changing
the frozen kit ZIP. Official Apple JPEG/USB guidance and 12 MP limits;
synthetic rotated 12 MP JPEG restored with EXIF removed, 3,260-byte
normalized archive matched SHA, 24 MP and wrong digest failed closed.
[Fixture recipe](Phone_Photo_Fixture.md) and 20 existing tests passed.
Seeed $8.90 indexed two suppliers; mechanical envelope/modern Windows
support not established. Official Pi Zero camera case documents
Module 1/2 compatibility and Module 3 incompatibility; complete
current procurement not established, no selection. No physical USB
import, fit, camera, print, procurement, power, RF, G1 or flight claim.
Main and frozen starter archives unchanged.

EC-035 — 2026-12-25. [Integrated classroom alternatives](Integrated_Education_Kit_Alternatives.md).
Source-based recognition of genuine kit options: MySat Basic $128,
2026 package revision and print quantities confirmed by vendor guides
(46,916 and 17,570-byte public exports hashed); $137.15–143 illustrative
kit+printing, shipping and actual availability unknown. No frame
redistribution license found. Checked PROVES kit price/deposit/version
mismatch, public code/hardware license and NASA/CPP reuse precedent
without claiming image return; Artemis inquiry route and MIT hardware
source. Added entry links, source register and workplan. Retain existing
desk build, no new selected configuration, spending, operation, source
reuse, physical test, G1 or flight closure. Main unchanged.

EC-036 — 2026-12-25 Central. [Build-readiness snapshot and cold-start
release integrity](Build_Readiness_Snapshot.md). Fresh anonymous current
and historical release checkout; three input docs diverged from Rev A.
Pinned EC-029 regeneration at Python 3.12.16/zlib 1.4 reproduced
1,140,610 bytes, SHA-256 4b0d7f1a1549c1463b8eff58b77226949e39aca3e2c4845546381dd6ade266cf.
Guard refuses differing output, preserving released ZIP. Documented
four missing in-archive references and exact checkout destinations.
Updated branch README, first desk guide, workplan and this record.
Interim ten-criterion audit, no G1, physical first-use, launch or Print
Test closure; no purchases, operation or source-data redistribution.
Main unchanged. No BOM/budget changes.

EC-037 — 2026-12-25 Central. [Clean-host desk demo installation](Clean_Host_Rehearsal.md).
Previously installed-dependency verification was extended to a new
venv, exact hash-checked Linux/Windows/Intel and ARM macOS wheels,
Linux no-index install, tampered-wheel refusal, 20/20 current and
20/20 extracted Rev A tests, 50 manifest entries, and matching
9,503-byte synthetic JPEG. Dated lock is for fixture reproduction
only; recorded current maintainer advisory, patched 13.1.0 not yet
available on PyPI, no ImageMath use in desk scripts. No new hardware,
camera, paper print, RF, integrated component, G1, or flight validation.
No kit archive change or main merge.

EC-038 — 2026-12-26 Central. [Autonomous Phase 1 self-audit](Autonomous_Phase1_Self_Audit.md).
Fresh anonymous main and engineering clones, strict ten-criterion
design/G1 and cold-start walkthrough. Main lacks starter pointer; root
324-entry checksum file does not match current checkout (main 156,
engineering 150 nonmatching, none missing). Historic manifest retained.
Fresh Rev A extract 50 file hashes, 20/20 software tests, 10 mesh checks,
print service handoff 13 entries verified. Additional public-source
screen did not substantiate a complete low-cost 1U imaging build.
Current autonomous public-evidence pass stops incomplete; actual
desk/qualified integration evidence remains absent. Source map for
future public-facing account. No hardware, spend, contact, main merge,
physical, G1, flight or Print Test closure.

EC-039 — 2026-12-26 Central. Owner restarted with assembly-first
scope. [One integrated conditional desktop build](MySat_Basic_Desktop_Build.md)
selects MySat Basic post-Jan. 2026 no-solar education model as reference;
not a procurement release. Guide, contents and supplemental document
exports hashed; current preorder-only price $128 and Jan 2027 shipment
plan, vendor-specific hardware inventory, 16 prints / nominal 91.5 g,
$137.15 kit+illustrative library printing and $147.59 with missing
tool examples before extras. Exact Basic no-solar closure step,
delivered revision/quotation, physical fit/setup and actual original
camera-file-to-paper check remain open. Pinned firmware supports local
JPEG handoff at source level, vendor operating guide distinguishes
USB setup from local Wi-Fi camera interface; no physical verification.
No vendor files copied, no changes to frozen starter or spacecraft BOM.
README/source register/workplan updated. Main untouched.

EC-040 — 2026-12-27 Central. [MySat Basic exact source-file handoff](MySat_Basic_Print_Inventory_Review.md).
Current manufacturer frame head still 7ae0beb (April 2026), ten
distinct pinned source file names, per-file SHA-256/bytes, direct
links and 16-copy CSV inventory, nominal 91.5 g. Visually inspected
guide PDF pp.43–47 and supplement pp.9–11, confirms missing
specific final plain-Plate closure instructions despite valid
no-solar count; both original PDF hashes recorded. No files
redistributed, no physical print, quote, fit, power, hardware,
purchase or flight readiness. Current $128 preorder-only status
unchanged. Frozen Degen-1 kit and main remain untouched.

EC-041 — 2026-12-27 Central. [Computer readiness and delivered-version
gate](MySat_Basic_Host_Readiness.md) records manufacturer V1.4.1
release/board support, CP2102 inventory and primary host prerequisites.
LittleFS 1.6.3 publisher metadata requires IDE 2.2.1+, stricter than
the guide's 2.0+; exact release asset metadata and ESP32 package
release identified. Vendor README and guide/contents hashes checked.
No actual PC/kit revision, driver install, live firmware, device
operation or original photo export verified. Order and no-solar
closure HOLD, unchanged BOM and frozen starter, no main merge.

EC-042 — 2026-12-27 Central. [MySat Basic completion gate](MySat_Basic_Completion_Gate.md).
Cold-start ordering/assembly and first-use checklist consolidated.
Original benign 96 x 64 JPEG rendered complete in Chrome on local
preview, but available media-save action refused data URL; no
saved-byte or physical test pass. Closed preview. Exact Basic
enclosure instructions, delivered quote/revision and actual
desktop acceptance remain open; recorded a narrow supplier
clarification path requiring owner authorization, no contact.
No frozen starter or spacecraft BOM change, no main merge.
