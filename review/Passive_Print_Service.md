# EC-031 — Passive frame: affordable staffed printing route (Rev A)

2026-12-23 Central. **Ground-only nominal PLA teaching model, not a
spacecraft chassis. No physical printing or fitting performed.** A builder
without a printer can now use the same staged dry-placement sequence
without buying a printer or translating the bill of materials into ten
separate requests by hand. Nothing has been submitted, quoted by a
service, purchased or scheduled.

## Download the service handoff

[Download the print-service ZIP](../starter-kit/print-service/passive-print-handoff-rA.zip)
and extract it. Read README.txt, then use quantities.csv for each
incremental batch. Ten STL files are byte-for-byte copies of the
EC-027 and EC-028 nominal meshes. The archive retains the MIT copyright
notice, original BIRDS-4 source revision, per-file checksums, dimensions
in millimetres and exact quantities. It contains no machine code,
electronics, metal fasteners or released fabrication design.

Do not submit the whole ZIP as a single automatic print job. A service
can inspect the relevant loose STL files and quote the incremental
quantity on each line. Request standard PLA at 100% millimetre scale;
the provider selects an appropriate printer/material profile. Ask about
any visual defects or fine features, and record the quote. No artwork
or geometry changes without recording what changed. Never modify holes
to make a failed fit pass. The model is used lying supported on a table.

| Stage | Incremental files and copies | Pieces | Solid CAD estimate* | Illustrative allowance** |
|---|---|---:|---:|---:|
| 1 trial | rail1 ×1, bracket ×2 | 3 | 11.59 g | 20 g |
| 2 remaining rails | rail2/3/4 ×1 each, bracket ×6 | 9 | 33.60 g | 80 g |
| 3 trial bar | baseplate2 ×1 | 1 | 3.49 g | 10 g |
| 4 rest of bars | baseplate1/2/5 ×1 each, baseplate3/4 ×2 each | 7 | 20.86 g | 40 g |
| Total | 10 distinct files | 20 | 69.55 g | 150 g |

*Nominal source solid volumes (56,086.081 mm³ total) multiplied by an
illustrative PLA density 1.24 g/cm³; not weighed or sliced. Values
independently rounded. **The 150 g prior planning allowance has been
split illustratively for staged budgeting, not predicted consumption,
an upper bound, or a quote. Infill, support/purge, failures and service
rules change actual material. The provider must quote its own job.

Only after stage 1 passes the [rail practice guide](Passive_Rail_Mockup.md#layout-and-assembly)
should the other rails be requested. The first bar is a separate step
before the remaining seven, per the [frame dry-layout guide](Passive_Frame_Mockup.md#supported-dry-layout-no-fasteners).
Use the [inspection sheet](Passive_Inspection_and_Training_Kit.md) and
save real evidence; PAUSE after any failure, no forced joint, standing
or structural connection.

## Publicly documented example routes (USD, checked Dec 23)

These are illustrative local examples; any equivalent staffed education
print service may use the package, subject to its own rules.

| Service | Evidence | Budget and limitations |
|---|---|---|
| Owatonna Public Library | [Official request form](https://www.owatonna.gov/FormCenter/Library-5/Owatonna-Public-Library-3D-Print-Request-225) accepts Steele County residents' PLA STL requests; staff screen and contact applicant. [Feb 2024 board minutes](https://www.owatonna.gov/AgendaCenter/ViewFile/Minutes/_02152024-931#page=4) described free service at that time. | **Current fee, eligibility, capacity, dimensions and completion date not confirmed.** Do not budget $0 from the historical minutes. Verify policy and request current estimate before any order. |
| Buckham Memorial Library, Faribault | [Official policy PDF](https://www.faribaultmn.gov/DocumentCenter/View/2550/3D-PRINTING-POLICY-42017) includes valid Buckham card, staff-only operation, pre-queue cost approval, and $0.10/g of filament used. [Fall 2026 bulletin](https://www.faribaultmn.gov/DocumentCenter/View/2952/26-Fall-Buckham-Bulletin?bidId=) corroborates $0.10/g. [Request page](https://www.faribaultmn.gov/FormCenter/Library-3/3D-Printing-Request-Form-81) indexed as accepting STL and copy count. | At the published rate, illustrative 20 g pilot = $2; 150 g total = $15. **Not actual quotes.** Live request/service pages returned access denied during review; policy PDF and bulletin indexed evidence remain available. Valid local card not assumed; service may refuse, limit quantities or change procedures. No actual job availability/turnaround confirmed. |

For example, if the 150 g allowance were quoted at $0.10/g, incoming
part cost would be $15, or $20.80 with the previously priced $5.80 tape
roll. The 20 g pilot would cost $2 if quoted at exactly that material
usage (tape already owned assumed). Add any taxes, travel, failed prints,
ruler/marker and paper/ink not on hand. With owned camera/host and
printer-free route, the hypothetical tape-inclusive subtotal is $20.80;
with a $19.99–29.99 C270 it becomes $40.79–50.79. Compare only an actual
service quotation with the $25.79 home-printer spool/tape route, which
assumes printer ownership. No requirement to purchase a printer. When
service access is unavailable, skip C; A/B work independently with
owned tools. The frame can be built in stages over separate visits.

Record estimated grams, approved cost, actual cost, lead time, delivered
count/condition and physical test status locally, not as a flight BOM.
No personal details, service request, cost acceptance or contact sent.

## Verification

From the full branch root:
- python3 starter-kit/print-service/build_handoff.py
- python3 starter-kit/print-service/verify_handoff.py

Two deterministic builds yielded 923,508 bytes, SHA256
30399a021d7fdd6a403b6041e503ac2979c0872b7fd74395e472b8c3b27f88dd.
Separate verifier checks ZIP integrity, exactly 10 meshes and four
stage counts (3/9/1/7), individual source SHA256, original nominal
mesh dimensions, solid volumes, binary STL length, original license
and 13 file hashes; no alteration of the nominal geometry. Existing
rail/bar topology verifiers passed, 20 offline tests passed, and the
digital inspection sheet verification passed. The original desk ZIP
remains unchanged. None of this proves actual slicing, printable fine
features, physical dimensions, fit, structural strength or electronics.
This is the final convenience step for the passive model unless
new physical evidence changes the design; next prioritize remaining
civilian build evidence and cold-start audit rather than round after
round of passive cosmetic work. G1, all electrical and flight
interfaces, integrated fit and orbital Print Test remain open.
