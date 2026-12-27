# DEGEN-1
## 1U CubeSat preliminary engineering design — Revision A

Issued 14 September 2026. Status: **AUDITABLE PRELIMINARY DESIGN / NOT RELEASED FOR FABRICATION OR FLIGHT**.

The current goal is an [education-grade, theoretically buildable design](review/Theoretical_Buildability_Standard.md).
It requires exact verifiable parts, released custom designs, reconciled interfaces
and reproducible engineering analyses. Purchasing and physical testing are later
validation stages and are not required to complete the theoretical design.

## Start here

**Autonomous Phase 1 self-audit (Dec 26, 2026):** [read the outcome,
reproduced work, first physical step and remaining evidence](review/Autonomous_Phase1_Self_Audit.md).
This records the prior public-evidence-only pass, not a complete
spacecraft design or independent review. The owner restarted work Dec 26
with an assembly-first goal; see the next milestone below. Root
`SHA256SUMS.txt` is not current checkout verification; use Git commit
identity and the frozen kit manifest instead.

Degen-1 is a civilian 1U CubeSat concept for taking occasional Earth photos.
**Current build-readiness snapshot (Dec 25, 2026):**
[what a hobbyist can actually assemble, the frozen-kit reproduction check,
and remaining design gates](review/Build_Readiness_Snapshot.md). The
desk kit is available; no integrated powered spacecraft build is released.
- **One download for the first desk build:** [read the starter guide](review/Hobbyist_Start_Here.md) or [download the small kit ZIP](starter-kit/degen-1-desk-kit-rA.zip). It combines the ground-only camera exercise and passive 1U-size frame practice, with shared costs and checks. Not a spacecraft or flight hardware.
- **No hardware:** Try the [five-minute offline image-to-print walkthrough](software/offline/README.md#start-here-no-hardware-demo) with a synthetic image.
- **Build something on your desk:** Follow the [tabletop photo bench assembly guide](review/Tabletop_Photo_Bench.md) to make the target stand and use a stock camera. The physical assembly and Windows capture are documented, not yet verified.
- **Already own a phone?** [Phone photo to printable page](review/Phone_Photo_Bench.md) avoids a separate webcam purchase; physical capture/import not run.
- **Try a real 1U frame assembly step in plastic:** Follow the [passive rail practice guide](review/Passive_Rail_Mockup.md) with the exact BIRDS-4 frame-derived STL set. Ground-only, no electronics or standing chassis. Not physically verified. Follow the [passive frame closure guide](review/Passive_Frame_Mockup.md) for the eight additional crossbars and supported dry layout.
- **Optional frame check and next training route:** [download a full-size passive inspection sheet and compare documented educational kits](review/Passive_Inspection_and_Training_Kit.md). Digital-only verification; no flight selection or purchase.
- **No 3D printer?** [Staffed print-service handoff and staged costs](review/Passive_Print_Service.md) includes ten unchanged STL files and exact incremental quantities; actual quote and fit not verified.
- **What real satellites have demonstrated:** [reference mission evidence and partial first-reader audit](review/Reference_Mission_Evidence.md) separates BIRDS-4 Earth image results from the later BIRDS-5 unresolved communications evidence.
- **Next assembly-first milestone (Dec 26):** [MySat Basic integrated desktop guide](review/MySat_Basic_Desktop_Build.md) selects a single conditional education-kit reference, with one purchase/print checklist, photo handoff sources and explicit no-solar closure and preorder holds. Not a flight build or ready-to-order release. [Earlier kit comparison](review/Integrated_Education_Kit_Alternatives.md) is historical.
- **Spacecraft:** This branch is not a spacecraft build release. Battery/charger, harness, and integrated fit still have open checks. Do not order or power spacecraft hardware from these files. See the [current workplan](review/Completion_Workplan.md) for evidence and blockers.

## First engineering step

The controlling first engineering gate is [Phase 1 component evidence
closure](review/First_Engineering_Gate.md). DEGENERATE-1 must establish an exact,
commercially obtainable or explicitly custom-designed component for every
required function before further simulation, higher-fidelity CAD, procurement or
performance claims can control the project. Existing calculations and CAD remain
preliminary records and do not supply missing component properties.

The [Phase 1 closure review package](Components/phase1_closure/README.md) now
supersedes the earlier 29-line operating proposal for review. Its consolidated
register contains 52 flight, ground and support records: 5 bounded component-level
SUPPORTED records, 25 genuine custom work packages and 22 explicit COTS or
configuration evidence exceptions. No flight component is newly admitted, and
no custom work package is a released design. G1 therefore remains open.

The design targets one year of opportunistic imaging and housekeeping telemetry in LEO at low build cost using commercially marketed CubeSat subsystems. The owner selected occasional recognizable Earth images, US operation and nominal 450–500 km LEO, with no arbitrary spacecraft budget ceiling. Revision A proposed a CrystalSpace CS-101 camera; the evidence audit prefers SkyFox piCAM/FM, but neither is admitted to the Phase 1 baseline. Selected-location imaging or mapping would require a revised baseline.

The original pre-gate candidate architecture used an ISISPACE 1U chassis,
ICEPS2 power, and GomSpace avionics. The [open-bus architecture
trade](engineering/12_Open_Bus_Architecture_Trade.md) now rejects that mixed
commercial set as the design-development baseline because necessary public
interfaces do not close. Degen-1 will develop a BIRDS-derived 1U architecture
with project-released custom avionics and current exact BOMs. This is an
architecture direction, not an admitted component baseline; G1 remains open.

The original [component audit](Components/README.md) covers every existing B01–B16 BOM line. The stricter [Phase 1 functional audit](Components/Phase1_Functional_Audit.md), [105-row property matrix](Components/Phase1_Component_Property_Matrix.csv) and [evidence standard](review/Phase1_Component_Evidence_Standard.md) find that **no physical component has yet passed into the Phase 1 baseline**. Named products remain candidates until public primary evidence establishes every mission-relevant property. The audit identifies SkyFox `piCAM/FM` as a better documented camera candidate, corrects NanoDock DMC-3 availability, and records Pumpkin structure/panel alternatives without promoting them. None of these findings silently changes the controlled BOM.

**Historical commercial planning results (pre-gate; not the hobbyist desk-kit budget or a priced BIRDS-derived BOM):** 1.064 kg current best estimate, 1.276 kg including 20% growth; EUR46,500 base flight-hardware allowance (EUR29,350–70,100 range). These are engineering estimates, not supplier quotations. Spacecraft build, including engineering/prototype hardware, assembly and nonrecurring engineering labor, is EUR152,500 base before contingency. Testing, ground station, licensing, launch and operations are separate categories. The cost report explains inclusions and uncertainty.

The original scalar power model closes nominal energy at +18.4% with a tumble-average assumption and reported +0.124 Wh/orbit for fixed-attitude recovery. The later 11-node calculation is reclassified as **HYPOTHETICAL PARAMETRIC SENSITIVITY — NOT COMPONENT-SPECIFIC** after the [Thermal Model Incident](review/incidents/Thermal_Model_Incident.md). Its precise numerical outputs depend on unsupported thermal properties and cannot pass or fail the spacecraft or an identified component. Thermal feasibility, orbit lifetime, radiation, inhibit independence and final mechanical/interface compliance remain open. No analysis in this package demonstrates launch survival or twelve-month operation.

### Audit reading order

1. [First engineering gate](review/First_Engineering_Gate.md), [Phase 1 evidence standard](review/Phase1_Component_Evidence_Standard.md), and [functional component audit](Components/Phase1_Functional_Audit.md)
2. [Mission and architecture](engineering/01_Mission_and_Architecture.md)
3. [System budgets and analysis rationale](engineering/02_Budgets_and_Analyses.md)
4. [Interfaces and adapter specification](engineering/03_Interfaces.md)
5. [Mechanical and environmental design](engineering/04_Mechanical_Thermal_Radiation.md)
6. [Flight software and mission operations](engineering/05_Software_and_Operations.md)
7. [Assembly, integration and verification](engineering/06_Integration_and_Verification.md)
8. [Cost and procurement trade](procurement/Cost_and_Procurement.md)
9. [Open issues and review gates](review/Open_Issues.md)
10. [Imaging payload](engineering/07_Imaging_Payload.md) and [US compliance plan](engineering/08_US_Compliance.md)
11. [Launch and deployer planning baseline](engineering/09_Launch_and_Deployer_Baseline.md)
12. [Preliminary transient thermal-power analysis](engineering/11_Transient_Thermal_Power_Analysis.md)
13. [Requirements traceability](review/Requirements.md), [FMEA](review/FMEA.md), [sources](review/Source_Register.md)
14. [Known downstream dependencies](review/Known_Downstream_Dependencies.md)
15. [Phase 1 consolidated component register](Components/phase1_closure/component_register.md), [alternatives](Components/phase1_closure/alternative_review.md), and [build-and-operate completeness audit](Components/phase1_closure/completeness_audit.md)
16. [Open-bus architecture trade](engineering/12_Open_Bus_Architecture_Trade.md) and [upstream revision register](review/Open_Source_Upstream_Register.md)

### Reproduction and configuration

Run `python analysis/recalculate.py` for the original scalar budgets. Run `python analysis/thermal_transient.py --self-test` for the 11-node transient thermal-power model; its canonical inputs are `analysis/thermal_inputs.json` and its CSV/JSON/SVG outputs are regenerated. Both scripts use Python's standard library. Assertions and numerical checks verify model consistency, not flight hardware. The HTML audit book is an earlier generated snapshot; the individual Markdown documents and model inputs are authoritative within this package.

The original SVG is an allocation sketch. [CAD-001 FreeCAD model](drawings/freecad/README.md) now provides editable parametric component envelopes and a STEP review export, with explicit assumptions and fit conflicts. It is not manufacturing CAD or supplier geometry. The electrical diagrams specify functional interfaces, not a released pin-to-pin harness. PCB fabrication files, vendor proprietary ICDs, supplier quotes, hardware test reports and flight software implementation remain incomplete.

All external facts carry source IDs resolved in the source register. **V** denotes vendor-stated information; **A** denotes an engineering assumption/allocation; **C** denotes a calculation; **OPEN** denotes missing evidence. Published product changes supersede older brochures. Engineering approval signatures remain blank; AI authorship is not an engineering release.

## Project purpose — added after Revision A

Read the [Project Overview](Project_Overview.md) for the AI-assisted engineering experiment and the owner's [Project Constitution v0.1](Project_Constitution.md) for its principles and success levels. The Revision A audit book remains the earlier technical snapshot; these documents do not imply a new engineering or flight-readiness release.
## Consumer-AI experiment constraint

The baseline engineering interface is a standard $20/month ChatGPT Plus subscription, including Codex/Astra where available, with free/open-source engineering tools wherever practical. Paid AI or software is not introduced silently. See [AI toolchain and boundaries](review/AI_Toolchain_and_Boundaries.md), [historical September project status](review/Project_Status.yaml), and the separate [project cost ledger](procurement/Project_Cost_Ledger.csv).

Project gates and their required evidence are tracked in [MILESTONES.md](MILESTONES.md). GitHub updates are made at those review points.

Before planning major engineering work, consult the [Master CubeSat Readiness Checklist](review/Master_CubeSat_Readiness_Checklist.md). It audits this repository against an independent University of Hawaiʻi CubeSat development framework plus primary launch, NASA and US regulatory sources. The public-information-phase reassessment leaves the project at Constitution Level 0 with partial evidence toward Level 1. It distinguishes current work from final closure that depends on later vendor, regulator, integrator, test or expert evidence.

The [Launch and Deployer Constraint Gate](engineering/09_Launch_and_Deployer_Baseline.md) selects a standard 1U EXOpod Nova slot as a provisional mechanical reference. No launch, orbit, price, mission ICD or acceptance is selected. EXOLAUNCH and ISISPACE require written offers; ISS/NRCSD remains a lower-orbit fallback whose one-year residence is unproved.

The project is presently in a public-information development phase. Direct
contact for private or mission-specific evidence is tracked as a [known
downstream dependency](review/Known_Downstream_Dependencies.md), while public
analysis, CAD, simulation and test planning continue. This sequencing does not
waive public requirements or turn provisional inputs into release evidence.

Archived external-framework provenance and licensing are recorded in [SOURCES/README.md](SOURCES/README.md).
