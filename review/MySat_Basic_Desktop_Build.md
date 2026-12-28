# Degen-1 next hobbyist milestone — one integrated desktop camera kit

**EC-039 · December 26, 2026 · conditional reference, not a released
spacecraft BOM or verified purchase basket.**

Start here if you want one assembled, approximately 1U educational
model with its own camera and a photo displayed on your computer.
For this milestone select **MySat Basic, the post-January 1, 2026
package, without optional solar, battery or radio accessories** as
the single reference to complete and check. Its own manufacturer
provides the electronics, an enclosure source, assembly guide and
computer interface. Do not mix those parts with the Degen-1
BIRDS-derived engineering files. This is a desk model, not flight
hardware. The actual Earth-photo spacecraft and orbital Print Test
remain separate and unreleased.

**Current order gate: HOLD.** The vendor lists a preorder, not stock,
and the exact shipping PCB/firmware revision and Basic-specific top
closure instructions must be reconciled. No actual kit or physical
assembly has been tested by this project. [EC-042 completion gate](MySat_Basic_Completion_Gate.md) records the remaining order, assembly and original-image-export checks. This page deliberately
does not call it ready to purchase.

## 1. What to obtain

Check these primary sources before ordering anything; no order or
contact was made for this guide.

| Count | Required item | Route and Dec 26 observed price/status |
|---:|---|---|
| 1 | MySat Basic, current post-Jan. 2026 electronics/fastener package | [Manufacturer product page](https://www.mysatkit.com/product/mysat-basic-kit/) — **$128**; explicitly preorder only, shipment start stated January 2027; no confirmed unit stock or landed US price. Three-week delivery estimate is not a dispatch commitment. |
| 16 | Matching manufacturer PLA frame prints (table below) | [Vendor frame information and STL catalog](https://www.mysatkit.com/frame-advanced-information/) — print with existing suitable equipment, or obtain a print-only quote. No matching frame files are bundled in Degen-1. |
| 1 | PH1 screwdriver | Own one or [iFixit IF145-021-6](https://www.ifixit.com/products/phillips-1-screwdriver), displayed $5.49, ready-to-ship indication in indexed supplier page; actual availability/shipping unconfirmed. |
| 1 | Data-capable USB-C cable matched to kit and host | Own one or [Adafruit 4474](https://www.adafruit.com/product/4474), USB-A to C, $4.95 displayed; host USB-A assumed, in-stock quantity and shipping unconfirmed. Do not buy if existing cable meets vendor requirements. Confirm the delivered controller/programmer connector type; no alternative connector assumed. |
| 1 | Existing trusted PC, suitable local 2.4-GHz network, browser; matching manufacturer programming software/driver if required | Own equipment. [Vendor operating guide](https://www.mysatkit.com/operating/) and [reference guide](https://docs.google.com/document/d/146EPTvLMzydpwUMsbJWAC3gcRO6yPDe3p8kIpxRUwU4/edit); use the vendor's supported configuration. No public Internet device exposure. |
| 1 each | Paper target, marker, paper/ink and access to a paper printer for final desktop print | Existing supplies; if not available, add actual cost. Screen-only check does not establish printed output. |

The [vendor's Basic-specific package inventory](https://docs.google.com/document/d/1hl0vNMM4FHnVfvSTGvF9HXHiMLDP0pOSZzKDZ0LNslE/edit?tab=t.587qfvvwi48o)
is the packing checklist, not a separate list of components to buy.
It describes the board pair, programmer and cable, two controller
modules, camera, sensor/indicator modules, inhibit plug, one
preprinted shield, a main hardware pack of 34 screws and 26 nuts,
and three sets of four stand-offs. A PH1 driver, USB-C cable, the
16 enclosure prints and the 18650 cell are not included. The
manufacturer's dated Basic section excludes solar assemblies; its
introductory older wording still conflicts with that section. Rely
on the Basic-specific dated section and verify actual package
contents before using the guide. Do not purchase an auxiliary cell,
solar assembly or RF add-on for this desktop reference.

### Print inventory, only manufacturer's matching frame

The manufacturer publishes the following quantities and approximate
finished-part masses for the no-solar Basic frame. Get the STLs
directly from the linked [catalog](https://www.mysatkit.com/frame-advanced-information/);
do not use the separate Degen-1 passive teaching frame.

| Vendor part designation | Qty. | Nominal mass per part | Extended mass |
|---|---:|---:|---:|
| MySat Plate | 2 | 12 g | 24 g |
| MySat SideWall | 2 | 7 g | 14 g |
| MySat FrontWall | 1 | 9 g | 9 g |
| MySat ShieldWall | 1 | 11 g | 11 g |
| MySat InsertSideWall | 2 | 3 g | 6 g |
| MySat InsertShield | 1 | 4 g | 4 g |
| MySat InsertStar | 1 | 2 g | 2 g |
| MySat InsertCamera | 1 | 1 g | 1 g |
| MySat InsertLED | 1 | 0.5 g | 0.5 g |
| MySat Bar | 4 | 5 g | 20 g |
| **Total** | **16** | | **91.5 g** |

**Exact source-file shopping list (EC-040):** [download the CSV
inventory](MySat_Basic_Print_Inventory.csv). It identifies ten exact
vendor-hosted files, their pinned April 2026 revision, byte counts,
SHA-256 hashes and quantities. Retrieve each from the manufacturer
repository when the Basic fit/closure and procurement gates clear,
rather than a mixed-version file pack. It is a file/quantity handoff
for quoting, not an instruction to print now; no third-party meshes
are included. A physical print, fit and quote have not been verified.

The separate shield is listed as supplied in Basic, so don't print
another. Do not print optional solar hardware or substitute frame
parts from a different revision. The count is vendor-stated, not a
physical fit test or actual slicer estimate.

The [Buckham Memorial Library print page](https://www.faribaultmn.gov/513/3D-Printing)
states $0.10/g PLA for cardholders. At the nominal part mass, that
is $9.15, conditional on eligibility and the library accepting the
files and workload. Actual quote, print support/scrap cost and
turnaround unknown. Do not submit print requests on the owner's
behalf. Existing/borrowed printer with suitable PLA is a $0-new-cash
alternative only if consumables and tools are already owned.

### Price calculation

- Kit + nominal library printing: $128 + $9.15 = **$137.15**.
- If both example tools are missing: $137.15 + $5.49 + $4.95 =
  **$147.59**.
- If using owned printing gear, $128 plus only any missing tools
  and actual consumables.
- Illustrative 150 g paid print allowance, rather than finished mass:
  $128 + $15 = $143, or $153.44 with both example tools.

These are pre-tax, pre-shipping arithmetic scenarios, not quotes.
Missing PC/network/printing tools, print failures/support, any
extra programming cable/adapter and paper/ink are excluded and
must be priced if actually needed. Import/shipping/fees unverified.
Do not treat this subtotal as an approved budget.

## 2. Build order and documentation map

Keep this a vendor-supported ordinary desk model; use the supplier's
matching illustrated instructions rather than improvising a wiring
or power system. Do not use the original Degen-1 electrical drawings.
The vendor lists a normal USB supply option; the matched kit's
safe power configuration, exact cable/adapter and any required setup
must be verified with its documentation/qualified oversight before
operation. No battery, solar or external radio is part of this
milestone. Disconnect power for assembly. No hardware was operated in
this work session.

| Stage | Source to follow in order | Evidence required to proceed |
|---|---|---|
| 0. Receive and inventory | Current Basic purchase and package pages linked above | Actual package revision, complete parts, USB cable, accepted frame matches; record costs, missing parts and damaged items. |
| 1. Obtain matching printed shell | [Frame information](https://www.mysatkit.com/frame-advanced-information/) and its model catalog | Correct 16 parts, visible intact features, no forcing or custom modifications. |
| 2. Electronics assembly | [MySat Guide EN](https://docs.google.com/document/d/146EPTvLMzydpwUMsbJWAC3gcRO6yPDe3p8kIpxRUwU4/edit), electronics section | Delivered board and module revisions match illustrations and instructions; unpowered inspection. Stop at mismatch. |
| 3. Computer preparation | Same guide, code/setup section | [Computer readiness and delivered-version checklist (EC-041)](MySat_Basic_Host_Readiness.md): verify host/driver identity, actual board and firmware revisions; do not infer that the repository commit is the installed release. |
| 4. Enclosure | Same guide, frame assembly section | Camera-facing wall, remaining walls, inserts and matching fasteners assemble without force. **Stop before final closure until the vendor's post-Jan-2026 Basic second-plate/rail instructions and exact hardware match are documented.** |
| 5. Desktop-only photo rehearsal | [Vendor operating guide](https://www.mysatkit.com/operating/), onboard camera section | With vendor's ordinary safe setup and local private network, a new photo of a harmless labeled target appears on computer. No public access or optional RF add-on. |
| 6. Photo-to-paper | [Local camera archive and print workflow](Cabled_Camera_Bench.md#capture-and-verify) | Actual original JPEG file saved locally (not screen capture), image-ID/target verified and matching local output archive produced. Print on paper and check target. See acceptance record below. |

**Specific instructions gap:** the June 2026 guide's illustrated wall
assembly ends with four walls attached to a base, then its next
section uses the optional solar top mechanism before final rail
closure. The Basic-specific frame/contents lists instead require
two plain Plates without the solar option. Those parts/counts are
documented, but the precise no-solar final closure sequence is not
explicit in the retrieved text. Do not silently substitute the
optional solar instructions, derive untested dimensions or assume
the fasteners are interchangeable. This is the remaining specific
mechanical documentation task before claiming a complete guide.
EC-040 visually reviewed the full illustrated PDF's pages 43–47
(not just extracted text) and the supplementary Basic frame table,
pages 9–11. Neither provides the missing plain-Plate top closure
sequence. [File identity and visual-source check](MySat_Basic_Print_Inventory_Review.md)
records exact evidence and the source boundary.

## 3. Source-level image handoff evidence

The manufacturer operating guide documents a local-browser camera
interface after setup over USB and local 2.4-GHz Wi-Fi. Do not call
the image transfer USB-only. The explicitly pinned
[firmware source](https://github.com/MySatKit/MySatKit-Firmware/blob/f6707092133603af54dd423cd319f6b04fe7aa29/ino/MySat_main/server.h#L1161-L1204)
reads the stored photo file bytes and returns them encoded in a JSON
image field. The fresh capture path
[returns the captured frame's bytes after storage succeeds](https://github.com/MySatKit/MySatKit-Firmware/blob/f6707092133603af54dd423cd319f6b04fe7aa29/ino/MySat_main/server.h#L1248-L1268).
The [browser interface](https://github.com/MySatKit/MySatKit-Firmware/blob/f6707092133603af54dd423cd319f6b04fe7aa29/ino/MySat_main/server.h#L679-L703)
displays the payload as JPEG. Thus an original local image-file
handoff is supported by this source, rather than only a screenshot.
The installed firmware and exact delivered camera revision remain
unverified. No live connection or device command was run. Browser
saving on Windows and matching actual captured bytes are not
demonstrated.

For a trusted actual photo, use the current supported dependency
procedure in the [offline tools guide](../software/offline/README.md).
The pinned synthetic-only environment discussed in
[EC-037](Clean_Host_Rehearsal.md) is not general-purpose trusted decoder
security assurance. The existing local image path can normalize
an eligible JPEG to the archive's format, produce a checked local
archive and a printable page. The vendor's photo is not yet an
observed input. Local file hashes document bytes, not a claim of
satellite provenance.

## 4. Desktop acceptance record (all NOT RUN)

Copy into a local record; stop and document failures rather than
counting a plan as a pass.

- Date / actual kit and board revisions / vendor guide date:
- Actual cost and shipping / printed parts count / included hardware:
- Matching enclosure and complete Basic-specific assembly source:
- Unpowered inspection and vendor-supported safe normal setup:
- PC/OS and actual firmware revision:
- Fresh target ID and visible marks in onboard still:
- Original local JPEG file, dimensions, byte length and SHA-256:
- Local normalized archive image ID/digest and printable page verified:
- Actual paper output shows same fresh target:
- Problems, missing parts, corrective step:
- Status: NOT RUN until observed. This is a desktop camera-to-paper
  rehearsal, **not Degen-1's orbital Print Test**.

## 5. Evidence custody and remaining gate

Retrieved manufacturer public document text on Dec 26, 2026:

| Source | bytes | SHA-256 |
|---|---:|---|
| [Guide EN](https://docs.google.com/document/d/146EPTvLMzydpwUMsbJWAC3gcRO6yPDe3p8kIpxRUwU4/edit) | 46,916 | f07b082f1b670405be42da46ad0fc359b78f7a0eae677d6f297ce419d517fa85 |
| [Kit contents, dated Basic section](https://docs.google.com/document/d/1hl0vNMM4FHnVfvSTGvF9HXHiMLDP0pOSZzKDZ0LNslE/edit?tab=t.587qfvvwi48o) | 19,655 | a6e1687a42c9b60a76587beac4235b4bd454ae15c3a53295e1aaf632bd7d57e9 |
| [Additional information](https://docs.google.com/document/d/1NUjtfe9_cPGDKsoZeUW3AVMnm5jehRZ6ivZnFXJ12Fw/edit) | 17,570 | 76066aceb8aee250e5512c180e8535ac2bcd1fd8b25a956aa0b47011ef395b0c |

The guide/additional information match EC-035 byte hashes; the
contents file adds the Basic packing inventory. Source revision
links: [frame at 7ae0beb](https://github.com/MySatKit/MySatKit-Frame/tree/7ae0beb94beee0d7b51f4bf144fc30ca3b2aa78e),
[firmware at f670709](https://github.com/MySatKit/MySatKit-Firmware/tree/f6707092133603af54dd423cd319f6b04fe7aa29).
Prior review found GPLv3 firmware license and no root redistribution
license in the frame tree; link to supplier-hosted assets rather than
copying them. No firmware, meshes, photos or vendor guide included.

Remaining gates, in order: (1) actual Basic-specific assembly
closure and matching hardware/host prerequisites; (2) verified
shipped version and landed quotation/availability; (3) physical
unpowered inventory/fit and safe vendor-supported setup;
(4) fresh original onboard image-to-paper acceptance. Not an
order-release or independent safety approval. No purchase, contact,
operation, radio, launch or flight hardware changes.
