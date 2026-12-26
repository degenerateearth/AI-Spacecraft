# Degen-1 — autonomous Phase 1 self-audit

**2026-12-26 Central · Outcome: desk rehearsal documented and digitally
reproduced; complete theoretical 1U spacecraft NOT achieved.**
This is the project's own audit, not independent engineering approval.
It concludes the current public-evidence-only autonomous design pass,
not the mission, the two-year hobbyist goal or all future engineering.

## 1. The experiment and its real result

The question is how far AI-assisted design can take an ordinary person
toward building a civilian education-grade satellite. The end goal,
**The Print Test**, is a recognizable Earth photograph captured by
Degen-1 in orbit, returned and physically printed. Neither a stock
photo nor a synthetic image fulfills that goal.

We have a traceable preliminary architecture, investigated exact parts
and interfaces, public-reference comparisons, an offline file-to-page
demo that actually runs, and a versioned separate desktop exercise.
We do not have an admitted flight component set, a released powered
engineering model, or a flown satellite. Do not purchase or fabricate
the preliminary spacecraft BOM. No expenditure, supplier contact,
physical hardware operation, regulatory filing or launch occurred.

| What is available | Evidence |
|---|---|
| [First desk build](Hobbyist_Start_Here.md) / [frozen 1.14 MB Rev A ZIP](../starter-kit/degen-1-desk-kit-rA.zip) | DOCUMENTED ground-only parts, costs under stated assumptions, assembly order, first-use checks; TESTED archive/software/mesh checks, not real hardware |
| [Existing-phone route](Phone_Photo_Bench.md) | DOCUMENTED existing equipment/no new camera; exercise program tested with fixture, actual transfer from phone NOT RUN |
| [Passive frame practice](Passive_Frame_Mockup.md) / [print service](Passive_Print_Service.md) | 20 individually supported plastic pieces; ten STL digital checks; no physical print, fit, loaded structure or retention proven |
| [Clean-host setup](Clean_Host_Rehearsal.md) | Fresh Linux synthetic-only environment TESTED; Windows and Mac wheel files retrieved and hash-matched, not executed |
| [Public-reference mission evidence](Reference_Mission_Evidence.md) | BIRDS-4 reported image return; not transferable to Degen-1. BIRDS-5 communication unresolved in the cited technical sources |
| [Original spacecraft record](../Project_Overview.md) | Preliminary DOCUMENTED/CALCULATED/MODELED candidate work, not a complete build release |

## 2. Cold start from a hobbyist's perspective

Fresh anonymous default-branch clone on December 26:
`c71f1eb0b3a234c2f0fb9ddcabb7293bf9181bc0`.
The landing README has **no engineering-completion, starter-kit or
Hobbyist_Start_Here pointer**. Discoverability FAIL on main; the exact
review branch is required. No merge or change to default branch
authorized. Fresh anonymous engineering checkout at
`b0a160de8963f68ac178428809340550df4654fa`.
A reader provided that branch can follow its Start Here to the kit.

One additional integrity trap: the root `SHA256SUMS.txt` is not a current
whole-checkout manifest. Read-only check of 324 listed paths showed
168 matching and 156 mismatching on main; 174 matching and 150
mismatching on the engineering checkout, zero listed paths missing on
either. This is a stale/mismatched manifest, not proof of tampering or
a substitute for Git commit identity. Preserve the historic file; don't
use it to validate this branch or infer current completeness. Use the
actual commit identifier and the separate frozen package manifests.

| New reader question | Result |
|---|---|
| Can I tell what the mission is and know what is released? | PASS once on engineering branch; main discoverability FAIL. |
| Can I obtain and verify the desk package? | PASS. 1,140,610 bytes; SHA-256 `4b0d7f1a1549c1463b8eff58b77226949e39aca3e2c4845546381dd6ade266cf`; 50 manifest entries plus manifest, all match on fresh extract. |
| Can I reproduce software from the ZIP? | PASS on Linux Python 3.12.16/Pillow 13.0.0, 20/20 tests, no skips; recovered 9,503-byte synthetic JPEG `63d25d63822f1c985c039ba51d91f483776442ff202cef0bb21b2abebb414446`. Clean install independently performed Dec 25. Use synthetic scope and security limits in EC-037; not a Windows/Mac execution result. |
| Can I inspect parts and assemble in order? | DOCUMENTED ONLY for the separate tabletop target/stock camera and unpowered frame: exact quantities, template and dry-placement checks. Ten mesh checks/20 piece inventory and 13-entry separate print handoff verified. No actual assembly. |
| Can I identify an exact, obtainable complete spacecraft BOM and all-in cost? | FAIL. Candidate catalog prices and preliminary budget are not a selected parts list or present procurement quote. |
| Can I safely wire/first-power the actual spacecraft and establish objective pass/fail? | FAIL. No released integrated design or verified safety evidence. Stock camera/tabletop only is documented; do not infer spacecraft readiness. |
| Can I know actual costs without a new purchase? | PARTIAL. Desk target and existing phone/cable/host may cost $0 incremental if owned. Optional plastic service requires actual quote; $2 pilot at 20 g allowance is illustrative only. Tooling, shipping and tax unknown; do not count them as zero. |
| Can I reproduce all sources without hidden context? | PARTIAL. Public source URLs and dated logs exist; some vendor source files are intentionally local-only or unavailable and four historic archive relative links require the full checkout. Source custody is not equivalent to an independently reproduced or complete design. |

The first tangible physical step is the already documented local
phone-to-paper or stock-camera target exercise using owned equipment.
No battery, new radio, powered satellite chassis or flight parts.
The optional separate one-rail/two-bracket print-service pilot can wait.
Real printing/capture and supported dry-placement remain NOT RUN.
The builder would record actual result and actual cost, including
failure, rather than AI assigning a passing mark.

## 3. Formal education-grade design exit audit

Against [D1-DES-STD-001](Theoretical_Buildability_Standard.md);
no partial row counts as a pass. Evidence categories apply to the
particular record, not the complete system.

| Exit criterion | Disposition | Why it is not a completed design |
|---|---|---|
| 1. Mission/function coverage | PARTIAL | Mission fixed; [functional records](../Components/design_baseline/COMPLETENESS_MATRIX.md) have candidate or unknown parts, no admitted exact set. |
| 2. Identifiable available COTS | OPEN | [G1](First_Engineering_Gate.md) admits zero flight components; no exact complete small-lot procurement route. |
| 3. Released custom design | OPEN | Requirements and concept records only, not a complete fabrication/acceptance package. |
| 4. Reconciled interfaces | OPEN | Integrated electrical/mechanical/data and fault-safe states not established. |
| 5. Reproducible budgets | OPEN | [Initial calculated estimates](../engineering/02_Budgets_and_Analyses.md) are not regenerated from selected parts; uncertainty remains. |
| 6. Integrated envelope and fit | OPEN | [CAD findings](../drawings/freecad/FINDINGS.md) are candidate geometry, not released integrated clearance or strength evidence. Passive model is an unrelated teaching aid. |
| 7. Complete software architecture | PARTIAL | Host fixture/archives and printed-page digital checks reproduce. Operational flight/ground chain is not released. |
| 8. Assembly and verification | PARTIAL | Desk build order and pass/fail documented, digital fixture tests performed; complete spacecraft assembly/release and environmental procedures not established. |
| 9. Downstream dependencies identified | DOCUMENTED | [Dependency register](Known_Downstream_Dependencies.md) identifies operator, suppliers, physical/expert and launch/regulatory verification; none performed. |
| 10. Reviewer traceability | PARTIAL | [Configuration log](Configuration_Log.md), [source register](Source_Register.md), [interim snapshot](Build_Readiness_Snapshot.md) allow inspection, but historical manifest/default-branch and inaccessible source/release gaps prevent full closure. |

G1 subcriteria: (1) full exact function set OPEN; (2) all COTS evidence
OPEN; (3) released custom items OPEN; (4) reconciled interfaces OPEN;
(5) selected-part budgets OPEN; (6) source record PARTIAL; (7) no
unresolved contradictions in accepted configuration OPEN. No promotion
of the original 5 limited ground-supported items, 25 custom work
packages or 22 candidate exceptions into an integrated baseline.

The nine other theoretical criteria are not closed merely because
criterion 9 identifies future responsibilities. The prescribed
"complete, evidence-traceable theoretical design" statement is not
earned. No flight-ready date or probability of mission success inferred.

## 4. Why stop the repeated paper iterations now

[Reuse-first decision](Reuse_First_Bench_Baseline.md),
[integrated education alternatives](Integrated_Education_Kit_Alternatives.md),
and [camera evidence](Reference_Camera_and_Real_Image_Rehearsal.md) already
compare documented civilian paths. They do not show a low-cost
obtainable coherent imaging spacecraft and safe integration release.
Additional December 26 source screen confirms similar limitations:

- [CUNY Raspberry Pi prototype conference record](https://digitalcommons.usu.edu/smallsat/2021/all2021/1/)
  reports a sub-$400 education exercise but is explicitly withdrawn.
  Do not rely on that figure or treat it as an available parts list.
- [RS-supported educational prototype](https://www.rs-online.com/designspark/bringing-space-engineering-down-to-earth-with-a-fleet-of-open-source-educational-cubesats),
  builder article August 2026, reports one actual ground photo demo
  and a £230 kit estimate; the full newly designed fleet documentation
  was described prospectively. [Builder's blog](https://shecodesthecosmos.co.uk/)
  did not surface the complete released bundle in this search. Not a
  known delivered US price, independently repeated or flight result.
- [qbSat v2](https://github.com/jhammerberg/qbSat-v2) is educational
  mock hardware; MIT repository points outside Git for assembly assets.
  Exact whole assembly revision, delivered price and file-level rights
  for external material not verified. No source material copied.
- [OreSat0](https://www.oresat.org/satellites/oresat0) is a real 1U
  student satellite with reported received data. Its [dashboard](https://www.oresat.org/dashboard)
  says it reentered in September 2024, contrary to stale homepage
  wording. Its mission was a bus demonstration, not recognizable Earth
  imagery. The [OreSat0.5](https://www.oresat.org/satellites/oresat0-5)
  sensor mission is 2U, not a 1U drop-in. No exact affordable current
  novice-ready imaging package or landed price established here.

None changes the current physical decision, and no third-party
hardware is adopted. Do not keep designing speculative variants or
repeating source shopping as if that makes a build more ready. The
most useful next evidence requires a real desk result, current
controlled supplier/kit configuration evidence and qualified physical
engineering review before any powered build. These are not claimed
done, nor does this imply every future public source is exhausted.
The autonomous pass stops at the evidence boundary for now; resume
when new consequential information or a new authorized practical
milestone exists. Preserve the mission and do not merge main.

## 5. Source map for a future human-friendly account

A later explorable project explanation should trace each claim rather
than show a readiness percentage. Use these four sections:

1. **The question and The Print Test:** [mission](../Project_Overview.md),
   [standard](Theoretical_Buildability_Standard.md). An AI-generated
   design experiment, not a completed launch.
2. **What actually reproduced:** [desk starter](Hobbyist_Start_Here.md),
   [frozen release and hash](Build_Readiness_Snapshot.md),
   [clean-host proof](Clean_Host_Rehearsal.md),
   [historical real NASA photograph rehearsal](Reference_Camera_and_Real_Image_Rehearsal.md).
   That NASA photograph is not a Degen-1 capture.
3. **What remains missing:** this audit, [G1](First_Engineering_Gate.md),
   [source register](Source_Register.md) and [configuration log](Configuration_Log.md).
   Clearly differentiate document/model/test evidence from physical.
4. **First actual physical evidence:** [existing phone](Phone_Photo_Bench.md)
   or [tabletop target](Tabletop_Photo_Bench.md), optionally
   [passive practice](Passive_Print_Service.md). A real local camera
   file and paper output demonstrate the desk workflow only; not orbit.

No new site, launch claim or private conversation is published by this
audit. Keep future explanation and engineering evidence separable.
