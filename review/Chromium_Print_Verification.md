# EC-009: Offline Chromium PDF handoff verification

Run on 2026-12-06, against the unchanged EC-007 print template at
`58f7eae32b8f9574453965c2792b5211a68849be`. Generated a four-quadrant
RGB VGA JPEG, passed the known digest and maximum uint64 image ID to
the archive CLI, then used Playwright's
[Chromium PDF API](https://playwright.dev/python/docs/api/class-page#page-pdf).
No camera, live telemetry, web requests from the print page, or printer.
Both media formats rendered as a single portrait page. The exact 20-digit
ID and complete 64-hex-digit digest were present inside the 40 pt test
inset. The 640 × 480 PDF image retained its 4:3 ratio within the verifier's
0.005 ratio tolerance. All four inset corner samples passed and manual
inspection of 65 dpi Poppler rasters corroborated no visible clipping.

Tools: Python 3.12.16, Pillow 13.0.0, Playwright 1.62.0, PyMuPDF 1.26.6.
Chromium Headless Shell 140.0.7339.0, distributed by
[@sparticuz/chromium 140.0.0](https://www.npmjs.com/package/@sparticuz/chromium/v/140.0.0).
The default browser binary was not available. The first renderer attempt
printed the image but omitted all text owing to the sandbox's font
configuration. The verifier rejected that output. Successful run used the
package's Open Sans fonts with Fontconfig pointed at their unpacked location.
The local launch wrapper also supplied `--disable-gpu` and
`--disable-features=FontationsFontBackend,FontDataService`.
This is not verification of the browser/driver installed at a ground site.

- Chromium executable SHA-256: `59bcdf9126d2aa9598d1904da665558547f1d843d4dba933ca1fe3ebf840f2e6`.
- npm package SHA-256: `6b36e3ab1fa1d84787a5ae0615c4aae861ccaf4b6a8c8cbf93b40205e05cde18`.
- Synthetic JPEG SHA-256: `ecf53b499ec9e4dbd2df2f5e1d6aff27b6bdf619bd79315043d6dfa3082bf259`.
- Generated HTML SHA-256: `d181293de1831bcd17a0b8c926c426e8e1665cbfcde0424021931be97ce2620d`.

| PDF | Media size (pt) | Image box (pt; x0, y0, x1, y1) | Recorded SHA-256 |
| --- | --- | --- | --- |
| US Letter | 612 × 792 | 65.25, 93.75, 547.50, 455.25 | `037239b8776f4b6867e03245280f8178cd88a770109ca4e71d63ee75253668d0` |
| A4 | 595.92 × 842.88 | 57.75, 93.75, 539.25, 455.25 | `9dae772403f8b74a8b9f01134832d38287b1cf7ffacc1a77bf4181f11316e3da` |

Media tolerance is 2 pt per dimension to allow browser rounding.
PDF hashes identify this run, not bit-for-bit repeatability: PDF timestamps
and fonts can differ. Repeat with the
[optional host verifier](../software/offline/verify_browser_print.py).
No PDFs, browser binaries, or font packages are checked into the repository.
This adds bounded verification of D1-GS-PRN-001 / GRD-004 and criterion 7.
It does not close the capture-to-paper workflow: physical printer/margins,
color, RF, live provenance and downstream acceptance remain unverified.
