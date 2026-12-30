# D1-REG-001 — US compliance plan and release controls

> **Historical record, 2026-12-30.** This Revision A orbital compliance plan is preserved. Current hobbyist radio and balloon notes are in [14_Build_and_Test_Plan.md](14_Build_and_Test_Plan.md). Orbital licensing remains outside the US$2,000 cap; see [15_What_Orbit_Would_Add.md](15_What_Orbit_Would_Add.md).

Revision A | Design for compliance; authorizations have not been obtained.

The operator is US-based by owner instruction. The exact legal entity, ownership, operating purpose, ground site, launch provider and frequency are not yet specified. Therefore a final applicability determination and compliant frequency assignment cannot be completed here. This register identifies the decisions and evidence required to close them, with a mandatory no-launch gate for all applicable authorizations.

## Radio route

Treat a bona fide imaging technology experiment as a candidate for a conventional FCC Part 5 experimental authorization, subject to FCC review. If the mission is an operational/commercial remote sensing service, evaluate Part 25, including whether every streamlined small-space-station criterion can be certified. Do not use Part 97 simply because its hardware is inexpensive. FCC guidance distinguishes these paths [S25,S26].

437 MHz/AX100-U is retained only as a conditional hardware/link-planning case. A Part 5 application does not automatically authorize that band, protect against interference or authorize the earth station. Freeze assigned uplink/downlink frequencies, bandwidth, emissions, power/EIRP, antenna patterns, ground sites and duty cycles before antenna tuning and RF purchase. If the approved band differs, change the radio/antenna/ground chain and reclose cost and link budgets; a programmable radio cannot transcend its filters or spectrum rules. If amateur operation is actually eligible, obtain applicable IARU coordination and FCC filings; IARU coordination is not a substitute for national authorization.

Arrange ITU filings/coordination through the responsible administration under the selected service. Include earth-station transmitting authority, identification and command/control conditions. Check fees, filing-system rules and processing requirements in force at submission. Primary FCC guidance was verified, but direct current eCFR retrieval for 5.64 and 25.122 was unavailable in this session; no claim of an exhaustive clause-by-clause legal audit is made. Before CDR the regulatory lead must obtain and baseline the then-current applicable text.

## Imaging authorization

Request a NOAA/Office of Space Commerce CRSRA determination using the initial contact process and obtain a Part 960 license if required [S24]. The owner-selected Earth imaging capability is within the scope that requires this review. Disclose full sensor/lens capabilities and all processing modes, not just the intended coarse thumbnail products. Resolve license tier, geographic/data conditions, cybersecurity/command provisions, reporting and any foreign agreements. Maintain a license modification process for material changes. No imaging operations begin before required authorization.

## Debris, safety and launch

Provide orbit lifetime, collision probability, trackability, accidental release, stored energy and reentry/demise analyses. Design for disposal as soon as practicable and within the applicable five-year post-mission requirement [S16]. The current candidate orbit is not certified to meet that deadline. Include failed-spacecraft and early-mission-loss cases; do not depend on a functioning OBC for natural decay. Assess battery passivation and persistent solar charging after mission end.

No maneuver capability is included. Obtain tracking/catalog identification arrangements, register operator contacts and support conjunction response with the relevant tracking service and partners. Coordination cannot eliminate collision risk and is not an avoidance maneuver. Submit the required object/mission information through the applicable US process; confirm registration responsibilities with the launch provider and operator counsel.

The launch provider ordinarily holds the launch authorization; Degen-1 supplies payload information, safety evidence and permits for integration. FAA payload review/determination handling and exemptions are addressed through the provider under 14 CFR 450.43 [S27]. A satellite radio or imaging license does not alone constitute manifest acceptance. The deployer ICD controls mechanical envelope, battery, switch architecture, timing, venting, environmental test levels and shipment/delivery procedures.

Obtain battery cell/pack identity, safety tests including applicable transport documentation, hazards assessment, material/outgassing records and as-built configuration. Evaluate export/import classification, technical-data controls and foreign supplier transfer terms with the supplier/compliance lead. A vendor's general export claim does not determine the classification of the integrated spacecraft. Ground installation requires site permissions and applicable RF exposure, electrical, mast and local requirements.

## Compliance deliverables and owners

| Deliverable | Responsible role | Required before |
|---|---|---|
| Legal entity, mission purpose and license-path memorandum | Operator/regulatory lead | RF procurement |
| FCC space and ground authority; ITU/IARU as applicable | Regulatory lead | Transmission/launch as applicable |
| NOAA determination/license and full-capability description | Payload/regulatory lead | Authorized imaging and launch release |
| Orbit/debris/demise/trackability evidence and end-of-life plan | Mission analyst | Application/CDR, updated as built |
| Deployer/launch signed ICD and safety acceptance | Systems/integrator | Fabrication freeze / delivery |
| FAA payload information and review handling | Launch provider/operator | Manifest acceptance |
| Export/import and battery transport documentation | Procurement/compliance | Supplier transfer/shipment |
| Operational reports, modifications and end-of-mission notices | Operator | Throughout mission |

Compliance is an acceptance constraint on the cost trade. If the inexpensive UHF/imaging combination cannot obtain the necessary authorizations, select another lawful architecture instead of treating a permit waiver as an assumed cost saving.
