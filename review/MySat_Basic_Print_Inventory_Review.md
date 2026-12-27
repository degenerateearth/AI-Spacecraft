# EC-040 — Exact source-file handoff and illustrated guide check

2026-12-27 Central. **Conditional desk-model print inventory, not a
fabrication release, verified fit or order quote.**

The [single integrated educational build](MySat_Basic_Desktop_Build.md)
previously included part designations and counts but not exact STL
filenames. A new reader can now use
[MySat_Basic_Print_Inventory.csv](MySat_Basic_Print_Inventory.csv),
with the actual ten filenames, quantities, vendor nominal masses,
upstream source URLs, byte counts and SHA-256 hashes.

## File/quantity source

The manufacturer's [frame repository](https://github.com/MySatKit/MySatKit-Frame)
was retrieved separately and its main branch was still at
[7ae0beb94beee0d7b51f4bf144fc30ca3b2aa78e](https://github.com/MySatKit/MySatKit-Frame/tree/7ae0beb94beee0d7b51f4bf144fc30ca3b2aa78e)
(April 22, 2026). Its README directly points to the illustrated guide
and to the Basic print inventory. The vendor's
[frame advanced-information page](https://www.mysatkit.com/frame-advanced-information/)
specifies the no-solar Basic quantities; both are source-specific
rather than a guess from the different Degen-1 passive frame.

| Vendor file name | Quantity |
|---|---:|
| Plate_v.1.1.STL | 2 |
| Side_Wall_v.1.0.STL | 2 |
| Front_wall_v.1.3.STL | 1 |
| Shield_Wall_v.1.0.STL | 1 |
| Insert_Side_Wall_v1.1.STL | 2 |
| Insert_Shield_v.1.1.STL | 1 |
| Insert_Star_v.1.3.STL | 1 |
| Insert_camera_v.1.2.STL | 1 |
| Insert_LED_v.1.1.STL | 1 |
| Bar_v.1.0.STL | 4 |
| Total | 16 |

These are ten distinct vendor files. Their bytes and SHA-256 are
derived directly from the pinned Git blobs. No filename appears
twice in the CSV, and each row identifies one actual upstream file.
Do not include Shield_v.1.1.STL (the kit supplies it) or anything in
the optional/not-for-self-fabrication folder. The 91.5 g vendor
nominal total is not a slicer mass or price quote. The order gate
still holds; obtain actual kit revision and matching scope first.
A print service can quote the sixteen exact parts without assuming
other CAD files, but no service has been contacted. Do not use the
existing Degen-1 passive rail STL archive for this different model.

## Full illustrated guide check

Retrieved the public
[MySat Guide EN](https://docs.google.com/document/d/146EPTvLMzydpwUMsbJWAC3gcRO6yPDe3p8kIpxRUwU4/edit)
and [additional information](https://docs.google.com/document/d/1NUjtfe9_cPGDKsoZeUW3AVMnm5jehRZ6ivZnFXJ12Fw/edit)
in their PDF export formats. Rendered and reviewed the actual guide
pages 43–47 and supplement pages 9–11, as opposed to relying on
text extraction alone.

- Guide pages 43–47 show the wall assembly followed by the separate
  solar-option illustrations; the final rail instruction is shown
  on the solar-option model. No plain top-plate alternative
  assembly is illustrated on those pages.
- Supplement pages 9–11 list the Basic no-solar frame and optional
  items graphically. They identify two ordinary Plates in the
  no-solar package, but do not show the alternative final assembly
  procedure. The illustration confirms the quantity list, not a
  physically validated closure.
- The current vendor listing remains $128, preorder-only with a
  January 2027 planned start of shipping. No current delivered
  quotation or exact shipped hardware identification is available.

Document custody (source PDFs not redistributed):

| Export | Pages | Bytes | SHA-256 |
|---|---:|---:|---|
| Guide EN PDF | 61 | 63,864,271 | b341f515834d847d54a1ba32e86607fb80358dd9b89d7f3e6a1ccbfec11116ab |
| Additional information PDF | 15 | 4,599,202 | 82a0215e7340d6d080a9b93c713728865b28b0f505300e9b79dbab6a4ee16abb |

The pinned frame repository has no root redistribution license.
The manufacturer makes the originals available expressly for its
kit; a filename, quantity and hash manifest is not redistribution
of the meshes. No source STL, PDF, layout or screenshots are copied
into Degen-1. The manifest proves file identity, not that the
as-delivered electronics fit, and does not cure any rights or
safety gap.

## Remaining blocker and next useful work

The visual evidence narrows the gap; it does not resolve it. Obtain
the exact Basic-specific vendor enclosure finish instructions,
matched hardware revision, computer requirements and actual cost
before claiming a complete orderable assembly. Do not improvise
the missing mechanical step or include unverified electronics,
power or radio modifications. The existing ground photo-to-paper
workflow remains unchanged. No flight hardware, operation,
procurement, supplier contact, actual print or physical tests.
