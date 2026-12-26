# Build-readiness snapshot — EC-036 (2026-12-25)

**Use this page to decide what you can actually build.** This is an
interim self-audit against D1-DES-STD-001, not an independent review or
final release. Scope: civilian education, occasional Earth imaging
and printing a returned photograph. December 2028 is the hobbyist
physical-build planning horizon, not a launch deadline or promise.
No parts were bought, fabricated or operated.

## 1. Today's entry points and physical limits

| Deliverable | Current evidence | What to do with it |
|---|---|---|
| [Frozen desk kit Rev A](../starter-kit/degen-1-desk-kit-rA.zip) | 50 manifest files; Linux offline software demo and archive/mesh byte checks reproduced. No physical sample. | Start with it at $0 if host and target materials owned. |
| [Current desk build guide](Hobbyist_Start_Here.md) | Documented stock-camera stand and separately supported 20-piece 1U-sized plastic model. Not physically assembled. | Ground exercise only with existing stock gear; do not attach electronics to the model. |
| [Owned-phone route](Phone_Photo_Bench.md) | Digital orientation/size/digest fixture passed; actual phone import and capture not run. | No webcam purchase necessary if suitable existing phone, cable and host. |
| [Staffed print handoff](Passive_Print_Service.md) and [inspection supplement](Passive_Inspection_and_Training_Kit.md) | Separate archive and digitally checked Letter templates; no actual service quote, slice, print or fit. | Optional ground practice. Illustrative print charge, not a quote. |
| [Integrated classroom alternatives](Integrated_Education_Kit_Alternatives.md) | Documented kits, incomplete exact revision, availability or landed-cost evidence; no kit selected. | Research only, not Degen-1 or flight-qualified. |
| Original 1U spacecraft | G1 open; exact configuration, released custom hardware, compatible integrated interfaces and power safety not established. | **Do not order, fabricate or power spacecraft parts from this branch.** |

The [first desk guide](Hobbyist_Start_Here.md) has the dated
shared parts/cost table, assembly order, measurable first-use checks
and physical evidence record. Existing host/phone/cable/card/tape
can avoid new cash expense. Compatible printer plus new filament/tape
was estimated at $25.79 before shipping/tax; actual service
charge and missing tools are not assumed. Not a spacecraft cost.
The frozen archive predates the later phone, inspection and
print-service supplements. Use the current linked guides alongside it.

## 2. Cold-start reproduction correction

A fresh anonymous checkout of branch head
`26b310d69178e82a51fbf4131e97c2aa4419f130` was inspected. The Rev A
ZIP remains 1,140,610 bytes, SHA-256
`4b0d7f1a1549c1463b8eff58b77226949e39aca3e2c4845546381dd6ade266cf`.
The manifest refers to 50 files plus itself. Three current files
already differ from their frozen archive copies:
`review/Hobbyist_Start_Here.md`, `review/Tabletop_Photo_Bench.md`,
and `software/offline/README.md`. Running the old generator from
today's branch would overwrite the published Rev A with new content.
The current generator constructs in memory, checks exact published
length and digest, and refuses to write on mismatch.

Byte reproduction from an independent anonymous release checkout
at commit `e7677a61c35b557ad6d6e5afa6946eb273f4b744` succeeded:
Python 3.12.16, zlib runtime 1.4, both downloaded and independently
generated archive 1,140,610 bytes with the exact digest above; git
status clean after regeneration. To reproduce, use a **new** checkout
and pinned revision:

```sh
git clone --branch degen-1/engineering-completion https://github.com/degenerateearth/AI-Spacecraft.git degen1-release-a
cd degen1-release-a
git checkout --detach e7677a61c35b557ad6d6e5afa6946eb273f4b744
python3 starter-kit/build_kit.py
```

Do not overwrite a working checkout. ZIP compression may differ on
other Python/zlib platforms; check the published hash and report
any mismatch rather than silently issuing a replacement. To verify
without building, extract the published ZIP into a fresh directory
and run `python3 verify_kit.py` (Windows `py -3 verify_kit.py`).
The bundled manifest checks bytes, not independent authentication.

Four relative file references in the **frozen** docs do not resolve
inside the archive: the ZIP linking to itself, the full structure
review and the Chromium print verification review (linked twice).
These are not inputs to the desk demo. The checkout's corresponding
paths are [the frozen ZIP](../starter-kit/degen-1-desk-kit-rA.zip),
[structure design record](../Components/design_baseline/D1-STR-001.md)
and [Chromium print verification](Chromium_Print_Verification.md).
The bundled README links to the full branch; the next kit revision
should make these links explicit and include later bench supplements
without rewriting the released artifact.

Main still points to `c71f1eb0b3a234c2f0fb9ddcabb7293bf9181bc0`
and has no Start Here pointer to the engineering branch (EC-032).
A first-time visitor landing on main therefore fails discoverability.
This cannot be remedied by an engineering-branch-only edit; no merge
or default-branch change authorized. Share the direct [engineering
branch](https://github.com/degenerateearth/AI-Spacecraft/tree/degen-1/engineering-completion)
while the work is under review.

## 3. Formal exit-criteria interim disposition

Read the [controlling standard](Theoretical_Buildability_Standard.md)
and [first engineering gate](First_Engineering_Gate.md) for full
criteria. OPEN means evidence missing or incompatible; a partial
record or future verification plan is not an accepted component.

| Criterion | Disposition | Evidence boundary |
|---|---|---|
| 1. Fixed mission / exact functional coverage | PARTIAL | Mission documented; flight functions not mapped to an admitted set. [Completeness matrix](../Components/design_baseline/COMPLETENESS_MATRIX.md). |
| 2. COTS identity, properties and order routes | OPEN | G1 open, no flight COTS candidate admitted; exact configuration and obtainable routes unresolved. |
| 3. Released custom items | OPEN | Design records exist, not released constituent BOMs and integrated build packages. |
| 4. Integrated interfaces and safe state | OPEN | Candidate interfaces and paper screens are not an accepted interoperable bill of materials, fit or safe first-power-up. |
| 5. Reproducible selected-part budgets | OPEN | [Original estimates](../engineering/02_Budgets_and_Analyses.md) predate selection; thermal model hypothetical; no selected-part all-in estimate. |
| 6. 1U and deployer fit | OPEN | Preliminary geometry plus passive model, not integrated fit or fabrication release. [CAD findings](../drawings/freecad/FINDINGS.md). |
| 7. Software | PARTIAL | [Offline image-to-page](../software/offline/README.md) tested with synthetic and historical NASA image; no released operational flight/ground chain. |
| 8. Build and verification | PARTIAL | Desk guide documents ordered objective checks; physical camera/print/fit and spacecraft checks NOT RUN. |
| 9. Downstream work identified | DOCUMENTED, NOT DONE | [Dependency register](Known_Downstream_Dependencies.md) identifies operator, site, licensing, integration and expert/physical validation. No approvals. |
| 10. Reviewer traceability | PARTIAL | Dated config logs and source register, prior 108-item audit; historical snapshots not current closure and main discoverability fails. |

Do not sum these categories into a percentage complete. The September
[machine-readable project status](Project_Status.yaml) and master
checklist are historical snapshots; the [workplan](Completion_Workplan.md)
and [configuration log](Configuration_Log.md) track current evidence.
The bench path is an independent exercise, not satisfaction of the
spacecraft criteria. Actual orbital Earth image on paper ("The Print
Test") remains **not achieved**.

## 4. Priorities from this audit

Follow-up EC-037: [clean-host setup and dependency evidence](Clean_Host_Rehearsal.md)
records fresh Linux install, all 20 tests, 50 extracted kit hashes,
verified Windows/macOS wheel downloads (not execution), and the synthetic-only
version security boundary. This does not advance physical first use.

1. Protect the frozen release and keep the first-reader route accurate.
   Verified here; no hardware readiness claim.
2. For a first physical bench milestone, actual execution by a future
   builder is missing evidence, not additional mockup styling. Keep
   existing kit and explicit pass/fail records; no procurement or user
   action requested at this stage.
3. Before claiming a complete spacecraft, reconcile a coherent accessible
   reference configuration and safety/interface evidence with qualified
   review and the design standard. Do not release incomplete candidates
   or treat a simulator/training kit as orbital hardware. Stop cosmetic
   variations of passive guides, camera shopping or repeat source surveys
   that cannot alter the build decision.
4. Keep launch, authorization, fabrication and actual Print Test separate.
   Remaining physical/expert/vendor evidence must not be invented.
   Main remains untouched.

### Verification of the checkpoint

- Updated guard against current inputs: exit 1, no ZIP write; published
  SHA-256 unchanged. Guard with exact pinned inputs: exit 0 and same
  1,140,610-byte digest. No new archive published.
- Fresh extract: 50 manifest hashes pass, archive CRC pass, all 20
  offline tests pass; synthetic recovered JPEG digest
  63d25d63822f1c985c039ba51d91f483776442ff202cef0bb21b2abebb414446.
  Current checkout's offline suite also passes all 20.
- Checked 176 relative file targets in the edited Markdown pages,
  zero missing in checkout (not an assertion about every anchor or
  remote link). No new physical or spacecraft tests executed.
