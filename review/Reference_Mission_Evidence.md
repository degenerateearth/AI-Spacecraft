# EC-032 — Reference mission evidence and first-reader checkpoint

2026-12-24. **DOCUMENTED upstream results; Degen-1 has no flown or
physical sample.** The owner asked to favor real published builds and
make a buildable repo. An openly documented satellite, a launched
satellite, an operational satellite, and a satellite returning an image
are different claims. The reference architecture is worthwhile only
if both successful outcomes and failures remain visible. This is an
evidence correction and a partial hobbyist cold-start audit, not a
completed final audit or a design release.

## Which reference actually completed the image-return task?

| Reference | What the team documented | What Degen-1 may claim |
|---|---|---|
| BIRDS-4 (2021 deployment) | The project [posted an image of Earth and ISS](https://birds4.birds-project.com/events/birds-4-first-camera-mission) captured during release. Shrestha et al. report 90 captured and 80 downloaded images, 2.33 MB, with recognizable land in some and partial mission success. The later Purio et al. imaging paper reports 89 captured and 81 successfully downloaded (same approximate total bytes). | Actual small-satellite Earth-image-return precedent; counts differ by report, not a combined success statistic. BIRDS-4 CAD and assembly files are a relevant teaching reference. Not a Degen-1 image, part selection, or qualification. |
| BIRDS-4 failures | The same Shrestha paper (§5) reports early loss of two satellites attributed by the team to power-system problems. | BIRDS-4 heritage includes both success and failure, not unconditional reliability. No assumed current Degen-1 design safety. |
| BIRDS-5 (2022 deployment) | Kyutech's March 2023 fault-tree report, slides 4–5 and 57–58, reports no confirmed communication from any of the three deployed satellites at that checkpoint; investigations on a backup model did not establish an unequivocal cause. The October 2023 conference abstract repeats the absence of received signals. | Valuable assembly records, parts list and failure analysis, **not demonstrated in-orbit image-return success for this revision**. Do not infer successful operations from a safety review, completed build, or deployment photo. |
| ZIMSAT-1 later account | Zimbabwe's October 30–31, 2025 UN statement says the satellite became operational in 2023, but contains no dated communication logs, image-return records, or technical recovery explanation. | Retain the difference in dated accounts; no claim of permanent failure or verified recovery. No independently substantiated image return from this evidence. |
| AMSAT CubeSatSim | Existing manufacturer-documented ground teaching kit; separate model and camera. See [EC-030](Passive_Inspection_and_Training_Kit.md). | A possible later classroom simulator, not an orbital imaging result. No Degen-1 electrical integration. |

**Decision:** maintain BIRDS-derived educational architecture with
BIRDS-4 as the specific demonstrated imaging precedent; BIRDS-5 supports
documented assembly/parts and lessons learned, not successful flight
qualification. Do not copy the later bus as though newer automatically
means reliable. No replacement or additional component is admitted. The
Degen-1 passive desk kit retains the existing nominal BIRDS-4 meshes.
A separate supported webcam exercise remains the least-cost path to a
local image archive, not to a flight-ready satellite. Keep the actual
Earth-image objective minimal: recognizable picture, no requirement for
targeted imaging, advanced image classification, or video.

The upstream reports independently reinforce the existing safety and
evidence gates. A future build must establish that power and integrated
operation are safe from its own documentation and actual validation,
not from an ancestor's launch date. A suspected component in an
unresolved historical failure is not a proved failure mechanism and
does not justify an unreviewed substitution. No numerical reliability
predictions, power design modifications or hardware operations are
derived from these reports.

## Reproducible primary-source record

Sources accessed 2026-12-24. Record the observed document and hash only;
do not redistribute the papers or photos. The cited public sources are
not automatically licensed by the CAD repository's MIT license.

- **S80** Shrestha et al., [BIRDS-4 1U CubeSat Missions and On-Orbit Results](https://nanosat11th.itu.edu.tr/assets/papers/BIRDS-4.pdf), §5–5.1, p. 3. Downloaded PDF 1,203,727 bytes; SHA256
  `e344753dac510b9e42ff70cd455dcfb72e2168ceb15bfc25d15c1f0bc1cebcaf`.
  PDF creation metadata October 2022; the figures are that report's counts.
- **S81** Purio, Maeda, Kim, Masui, Yamauchi and Cho, *In-Orbit Results of
  a Commercial-of-the-Shelf (COTS) Imaging Payload for Birds-4 1U CubeSat
  Constellation*, IGARSS 2023, pp. 376–379,
  [DOI 10.1109/IGARSS52108.2023.10281857](https://doi.org/10.1109/IGARSS52108.2023.10281857).
  [Kyutech researcher's publication abstract](https://hyokadb02.jimu.kyutech.ac.jp/html/91_ja.html)
  directly supplies the 89/81 counts; full paper not inspected, no hash.
  No internal reconciliation of the two result counts is available.
- **S82** Kyutech, [Lessons Learnt and Findings from BIRDS5-FTA, BIRDS Bus
  Open Source Webinar 14](https://birds-project.com/open-source/pdf/20230308_Birds5_project_OpenSourceWebinar.pdf),
  March 8, 2023, slides 4–5, 57–58; later recommendation slides 59–62 are
  proposals, not subsequent flight validation. Downloaded PDF 6,481,915
  bytes; SHA256 `ccb2c9246a66ea3a6a9606cf0d5dd076fc14c878ffae8362ee4d5ec13b5c6051`.
  Otani et al., *Lessons Learned and Best Practices from the BIRDS-5
  Project*, IAC October 2023, [Kyutech author abstract](https://hyokadb02.jimu.kyutech.ac.jp/html/100001224_ronbn_ja.html)
  confirms the communications issue; full conference paper not inspected.
- **S83** Zimbabwe, [statement on international cooperation in peaceful
  uses of outer space](https://estatements.un.org/estatements/11.0040/20251031100000000/BBFFc_QXkQp/UaAoYCRf_nyc_en.pdf#page=1),
  October 30–31, 2025, p. 1. Government statement, not a technical
  telemetry or image record. No file hash; reviewed web PDF text.

## Partial hobbyist cold-start walkthrough

Observed default branch `main` at
`c71f1eb0b3a234c2f0fb9ddcabb7293bf9181bc0`, fresh HTTPS checkout
with credential helper disabled and terminal prompts disabled.
A new visitor to [the repository](https://github.com/degenerateearth/AI-Spacecraft)
sees the original preliminary engineering README and historical
commercial budget, but no pointer to the new hobbyist branch, the
desk kit, or the stage-specific budget. **Discoverability FAIL.** The
branch can be selected manually with GitHub's branch selector:
`degen-1/engineering-completion`; the [direct branch landing page](https://github.com/degenerateearth/AI-Spacecraft/tree/degen-1/engineering-completion)
is the intended current review entry point. Main stays untouched.
At final handoff, recommend a clearly labeled main pointer after
owner review; do not merge or silently alter default-branch scope.

From another fresh HTTPS checkout of engineering branch
`6beab831188708987bfc62e37aaf72a31dbec057`:

| Reader check | What actually happened |
|---|---|
| Find a single start guide, affordable practice stages and download | PASS. Branch README directly links the introductory guide, starter ZIP and no-printer route. The original EUR46,500 hardware allowance further down is historical commercial planning, not the bench budget or a quote for the derivative. |
| Navigate guides to artifacts | PASS, file existence only. Checked 100 relative local file links across README, desk starter, US-letter camera and inspection documents, passive rail/frame/print-service guides and offline README. No absent files; anchors/external links not exhaustively retested. ZIP omits full-source references by design and README-FIRST provides branch URLs. |
| Extract and verify archive | PASS. Extracted into new empty folder, 50 kit file hashes matched. No prior local artifacts used. |
| Run offline starter and tests | PASS on Linux, Python 3.12.16 / Pillow 13.0.0 already available; 20 tests passed. Simulated recovery of segment 10/19, synthetic JPEG 9,503 bytes SHA256 `63d25d63822f1c985c039ba51d91f483776442ff202cef0bb21b2abebb414446`. Local HTML generated; no physical print or browser preview run in this checkpoint. Python/Pillow installation and Windows/macOS not independently tested here. |
| Passive parts and exact counts | PASS for digital files only. All ten rail/crossbar meshes passed their verifiers; 20 pieces, staged handoff ZIP checks and digital 100%-scale inspection sheet passed. Library quotes and actual physical print/fit remain UNVERIFIED. |
| Follow instructions on a real desk | NOT RUN. Camera stand assembly, real local photo, actual paper, passive fit, tools/materials and service quote are still first-use verification tasks. No evidence of a fabricated model. |
| Order/assemble a functioning 1U satellite | FAIL / NOT RELEASED. No consolidated admitted spacecraft BOM, safe released electrical interconnection, or integrated enclosure validated. G1 and power safety remain open. A desk model or a learning kit does not fill this gap. |
| Actual Earth photo from Degen-1 printed on paper | NOT RUN. The print test remains a future success milestone. |

This review deliberately gives no credit for the existence of a test
plan instead of its execution. A novice with the direct review-branch
link can run the no-hardware software demo; a novice arriving only at
main still cannot discover it from the README. The starter's affordable
passive frame and local camera exercise are document-complete at the
digital level, but no design-ready claim is made for the overall
spacecraft. Next checkpoint: close an actual remaining civilian
component-evidence gap using revision-specific public documentation
or document why a better reference is necessary. Avoid additional
passive-only refinements absent real fit findings. Full final criteria
and independent review remain open.

Follow-up EC-033: [camera-specific evidence and real-photo file rehearsal](Reference_Camera_and_Real_Image_Rehearsal.md)
records the team-published dataset and OV5642 family evidence, distinguishes
the currently unstocked catalog module from the newer on-demand product,
and preserves the missing flown part/lens identity. No source-flight
result or power safety claim changed.
