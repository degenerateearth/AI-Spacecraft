# EC-042 — MySat Basic desktop build: what remains

December 27, 2026. This is a civilian educational tabletop model,
not the Degen-1 spacecraft or a flight release. The selected reference
is **MySat Basic, post-Jan. 1, 2026, without optional solar, battery or
radio hardware**. Start with [build guide](MySat_Basic_Desktop_Build.md).
Do not buy hardware on the basis of this unfinished package.

## Cold-start ordering and assembly check

| Question from a first-time hobbyist | Evidence in the repository | Status |
|---|---|---|
| What do I order? | One exact kit and supplier, tools and consumables in the [build guide](MySat_Basic_Desktop_Build.md). $128 preorder, no dependable delivered date or landed cost. | HOLD |
| What should the enclosure printer make? | [16-piece file/quantity inventory](MySat_Basic_Print_Inventory.csv), exact manufacturer revision, hashes, nominal 91.5 g. | Documented; physical match/quote not observed |
| Can I assemble without improvising? | [Illustrated guide review](MySat_Basic_Print_Inventory_Review.md) confirmed the guide transitions from walls to the omitted solar option; the exact two-plain-Plate closure is absent. | HOLD |
| What computer/software does it need? | [Host and delivered revision checklist](MySat_Basic_Host_Readiness.md) identifies actual board/firmware gate and supported software sources. | Documented; delivered revision/Windows setup not observed |
| Can I save an original photo? | Vendor pinned source displays a local JPEG data URL; browser display fixture verified below. | HOLD: original file save from actual kit not observed |
| Does it work on my desk? | Fresh target, original image file and physical print record in build guide. | NOT RUN |

## Local display rehearsal, not an onboard photo

Created an original synthetic 96 x 64 RGB test image with a black
border, red and blue squares, and label D1 TEST 42. Pillow JPEG
quality 80, optimization enabled. File length 1,791 bytes;
SHA-256 `75ad78fd0662231258be70f12220d5731a5e1a45ada1791969946bb7acb682af`.
A local HTML page embedded this file as an image using the same
generic JPEG data-URL display format described in EC-039. It had
no device interface, vendor code, commands, firmware or live service.

In a controlled Chrome preview on the Linux cloud host, the
page's image was visible, complete, and reported natural dimensions
96 x 64. The available browser media-save action was refused for
the data-URL protocol, so **no browser-saved file was obtained
and no byte-for-byte save comparison was performed**. Do not treat
rendered pixels, a screenshot, or decoding a known fixture as
evidence of actual original-file saving in the vendor UI.

No device was connected, no camera invoked, no Windows host tested,
no file captured from a vendor interface, and no physical page
printed. The EC-039 original-file and paper acceptance records
remain NOT RUN. The local preview was stopped. No source files
from the vendor or temporary test image were redistributed.
No further synthetic fixture refinement will remove this gap.

## Next evidence, not another desk simulation

The two material nonphysical blockers are the missing Basic-specific
assembly documentation and the preorder with unconfirmed fulfilled
cost and revision. The manufacturer's official [Basic product
listing](https://www.mysatkit.com/product/mysat-basic-kit/) and
[contact page](https://www.mysatkit.com/about-us/) identify
`hello@mysatkit.com` as the general inquiry address. An appropriate
next action, **only with the owner's authorization**, is to request
clarification of the Basic desktop package and the current matching
manual. No purchase, payment, supplier contact or address disclosure
made during this run.

Ask for:
- the complete current Basic-specific no-solar enclosure assembly
  guide (including final plain-Plate closure and matching fasteners)
  and which version of the frame files is applicable;
- whether one post-Jan.-2026 Basic kit can actually ship to the US,
  expected dispatch timing and estimated shipping/fees before any
  commitment;
- what software/document revision corresponds to the delivered kit,
  and whether its normal desktop camera UI can save a local original
  JPEG rather than a screenshot.

No seller assurance substitutes for actual inventory, unpowered
fit, normal safe vendor-supported tabletop setup, and a fresh
harmless labeled target captured and exported to paper. Do not
ask for flight or radio-specific support. Flight qualification and
orbital image return are separate. While waiting for meaningful
new evidence, retain the existing branch and do not fill the logs
with repeated static-source searches or hypothetical changes.
