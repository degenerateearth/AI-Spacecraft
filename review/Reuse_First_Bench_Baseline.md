# EC-022 — Reuse-first bench baseline
2026-12-19 · **Decision and source review; no hardware release**

Start with checkout → test image → archive/print page, using the existing
[Start Here](../software/offline/README.md#start-here-no-hardware-demo).
For the first physical milestone, put a real camera image through that same
workflow on an open tabletop, with the imaging source separate from the receiving
software. Follow the staged assembly and flat-sat test pattern of AMSAT, not its
complete simulator BOM. Keep actual spacecraft design and launch separate.

| Reference | What a hobbyist can inspect | Decision and evidence limit |
|---|---|---|
| AMSAT CubeSatSim | [v2.0 assembly manual](https://files.cubesatsim.org/pages/v2.0/CubeSatSim%20v2.0%20Wiki%20Instructions.pdf) covers block diagram, parts, assembly, and tests; [wiki BOM and build steps](https://github.com/alanbjohnston/CubeSatSim/wiki#bill-of-materials); [v2.3 software release](https://github.com/alanbjohnston/CubeSatSim/releases/tag/v2.3), observed tag e542a4e4c371c3fd1f2917ae761b58b33521c12d. Keep hardware and software revision pairing explicit. Repository carries GPL-3.0; check individual assets before copying. | **First bench reference:** open-table checks before stacking or enclosing, build one stage at a time, and make check results visible. The published build is an educational ground demonstrator, not a flight bus. Do not buy its entire kit or import its power, radio or pinouts. Published build-cost examples are not a Degen-1 quote. |
| Kyutech BIRDS-5 | [Build guide](https://github.com/BIRDSOpenSource/BIRDSOpenSource.github.io/tree/6ca9019d7bb50a5d376540d7490ea4864a77ea96), [board drawings](https://github.com/BIRDSOpenSource/BIRDS5-PCB_Designs/tree/8da373e60d0aa8841146c78fe6d74940a01bd5a6), [parts list](https://github.com/BIRDSOpenSource/BIRDS5-Parts_list/tree/c5ab9884684190afe6abd231336a7d1674d9b1cf); each repository shows MIT. The board archive includes backplane, solar and access-board material; the parts list spans additional assemblies. Verify file-level provenance for any reuse. | **Primary later 1U comparison:** keep the existing BIRDS-derived interface/register, not a new board selection. [NASA confirms BIRDS-5 mission deployment](https://www.nasa.gov/blogs/stationreport/2022/12/02/iss-daily-summary-report-12-02-2022/) with 1U PearlAfricaSat-1 and ZIMSAT-1 and 2U TAKA. This does not prove that every published artifact is an exact as-flown revision or that Degen-1's camera, pack or modified interfaces match. No generic 1U/2U form-factor swap. |
| PyCubed | [Pinned hardware tree](https://github.com/pycubed/hardware/tree/d1adfd0c207dd5951ab175af53b3b7c1c72a5212) includes KiCad, Gerbers and interactive BOMs for v01/v02/v04/v05. Hardware CC BY-SA 4.0; software/firmware MIT unless otherwise noted. | **Alternative, not drop-in:** useful example of an inspectable BOM and schematic-to-board mapping. The [maintainer identifies v02 on KickSat-2 and v05 on V-R3x](https://github.com/pycubed/forums/discussions/18); the [V-R3x team paper](https://rexlab.ri.cmu.edu/papers/vr3x.pdf) separately documents a 2021 orbital demonstration. The public tree, [v05c schematic](https://pycubed.org/mainboard-v05%203.pdf), and as-flown fabrication/firmware configuration are not shown byte-identical. A different bus, compute stack and power system would add integration work, not retire it by analogy. |

Repository revisions above were observed via public Git remote listing on Dec. 19.
No third-party files were copied. Preserve attribution/license notices when
redistributing MIT material, GPL obligations when redistributing covered AMSAT
code, and attribution/share-alike for applicable PyCubed hardware derivatives.

## First milestone: one cabled image rehearsal, independent of flight EPS

**Scope decision:** host plus ordinary camera used through its documented
standard interface; no bare-wire camera, custom EPS, charging, solar, RF,
antenna, flight chassis or connection to any Degen-1 electronics. Start with
an already-available camera if compatible; do not buy a custom board for this.
A zero-new-parts rehearsal is possible only if the camera, cable and host are
already on hand; no model, stock, landed cost or hardware configuration is
established here. A printer is optional for this milestone.

1. **Now: zero hardware.** Run the linked offline demo from a clean checkout.
   Pass when the intentionally missing segment is detected, retransmission
   recovers the exact synthetic JPEG, and the labeled page and manifest exist.
2. **Next deliverable, before a camera is recommended:** document one exact
   camera/host/cable configuration or a documented owned equivalent; confirm
   OS driver support, output capture workflow, exact parts/tools and dated
   small-quantity stock/cost if buying. Draw the data-only topology and state
   which equipment provides its own power. Do not infer a raw connector pinout.
3. **Future bench acceptance, not yet executed:** record one newly captured
   local test-card photo and its original file, derive a labeled 640×480 RGB
   JPEG within the current 100,000-byte software allocation, compute a
   sender-side digest, and confirm the archive matches it and displays the
   expected card. Record a rejected wrong-digest case with no completed archive.
   Keep captured, normalized and recovered bytes distinct. Call this a bench
   camera-to-page result; no RF, on-orbit image, or real Print Test credit.

The smallest outstanding deliverable is the complete capture recipe and
reproducible acceptance fixture, followed by model/availability verification.
The independent charger and pack work remains necessary **before** a powered
spacecraft prototype but is not a dependency of the isolated camera bench.
Revisit residual/reverse current only against the selected power design and
do not use it to block the independent bench milestone. No parts purchases,
wiring release, hardware operation, mission change, or G1 closure.
