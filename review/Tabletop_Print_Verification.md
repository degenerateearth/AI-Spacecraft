# EC-026 — Cold-start tabletop and Letter print check

2026-12-22 · Ground-only digital evidence. No camera, RF, physical assembly,
3D printing, physical paper, or powered spacecraft hardware used.

## What a new reader can reproduce

A fresh anonymous checkout of the engineering branch at
352cca5ebc7912ae8f9956b2f3796a39a1a6de9b led from Start Here to the
[tabletop guide](Tabletop_Photo_Bench.md), then to the
[cabled capture workflow](Cabled_Camera_Bench.md#capture-and-verify) and the
offline commands. The default main landing still does not advertise this
branch; do not silently merge it. The offline tools README now points back
to the assembly guide. A fresh run directory prevents accidentally replacing
a previous receiver file in the documented Windows commands.

The [earlier browser verifier](Chromium_Print_Verification.md) was repeated:
Letter and A4 checks passed. Then the optional
[tabletop print verifier](../software/offline/verify_tabletop_print.py)
rendered the target in an offline Chromium context, cropped its upright
face as a raster fixture, added a conspicuous SYNTHETIC-026 test ID,
and exercised the sender/received-file/archive CLI path. This was a Linux
equivalent of the PowerShell recipe; PowerShell itself was not executed.

| Check | Observed |
| --- | --- |
| Target page | One landscape US Letter (792 × 612 pt), no clipped labels |
| Target cut outline | 199.997 × 164.998 mm |
| Fold foot | 24.9997 mm (center of dashed path) |
| 50 mm bars | 49.9993 mm horizontal and vertical |
| Synthetic handoff | 640 × 480 RGB JPEG, 15,716 bytes; independent sender digest matched |
| Wrong expected digest | Exit 2, mismatch, no rejected archive directory |
| Separate output page | One portrait US Letter (612 × 792 pt), image 482.25 × 361.50 pt within margins |
| Output comparison | Mean RGB absolute difference 0.728/255 after rasterizing PDF and resizing; threshold <8 |
| Visual inspection | Poppler render at 100 dpi: all four shapes, synthetic ID, rehearsal notice and complete digest readable |

The [ready-to-print Letter target](Tabletop_Photo_Target_Letter.pdf) is the
first PDF from this run. Print actual size and confirm both 50 mm bars with a
ruler. The second PDF is diagnostic only, not a photograph. Its fixture
contains the test ID and the page states that it is not a Degen-1 capture.
No physical result is claimed. 

## Reproduction

From repository root:

    python3 software/offline/verify_tabletop_print.py new-tabletop-evidence

Optional Python dependencies are Pillow, Playwright and PyMuPDF; use a working
Chromium and host fonts. The verifier accepts `--chromium /path/to/chromium`.
On this Linux host the default executable was absent. Re-used the exact
Chromium Headless Shell 140.0.7339.0 from @sparticuz/chromium 140.0.0 and
the package's Open Sans fonts, as recorded in EC-009 (package and executable
SHA-256 were rechecked before use; both matched). Browser and fonts are not
redistributed here. Local wrapper specified the fonts and disabled GPU and
FontationsFontBackend/FontDataService as in EC-009. Pillow 13.0.0.

Evidence identifiers for this run (timestamps and rendering dependencies
may change subsequent PDF hashes):

- Target PDF: `40aea2d7b8423ef3385620b130a4aa6883eae3fe041050bb6957633697df2aee`.
- Sender and archive JPEG: `2a2466643f92d9efa6493868c2789c6c0bd1b36d54fb08113c5a93fe7d7fb5b7`.
- Bench output PDF: `f471424147d3848bb8da067b5de1d314235563669e66cb9e8282a0fddf5de2d2`.

The hand-cut and non-printer route remain available at $0 incremental if
the listed supplies and compatible host/camera are already owned. No flight
BOM, interface, energy budget, gate or Print Test status changes.
The next independent design milestone should move beyond the camera stand:
select a documented, costable 1U physical assembly stage based on the
BIRDS reference, respecting open hardware safety interfaces. No flight
hardware ordering or powering is released.
