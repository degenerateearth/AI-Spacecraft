# EC-035 — A more complete hobbyist learning route, without inventing a bus

2026-12-25 · **Source and orderability audit; no new hardware release.**

The first Degen-1 desk kit remains the no-new-parts phone/camera-to-page
exercise and unpowered independent frame. The next practical step would
be a manufacturer's complete **desktop educational model** with a
camera, enclosure and matching instructions, not a new custom
spacecraft PCB. This review tests whether a cheaper or better documented
integrated route exists. Keep the orbital Earth-photo mission separate.

## Decision at this checkpoint

| Candidate | Published single-unit cost / access | What is established | Disposition |
|---|---:|---|---|
| Degen-1 desk kit | $0 if owned; see exact staged costs in [starter guide](Hobbyist_Start_Here.md) | Files and offline demo tested; actual capture and shell fit NOT RUN | First exercise; retain |
| MySat Basic, post-Jan. 2026 kit | $128 listed, frame printing and tools extra, three-week seller estimate; stock/shipping unconfirmed | Public manufacturer guide and print inventory; camera and board assembly documented, physical/independent acceptance unverified | Best low-cost **integrated classroom** lead; HOLD, not a selected configuration |
| AMSAT CubeSatSim | Previously $550 shipped U.S.; recheck before buying | Ground education, no-solder assembly guide; price/stock from [EC-030](Passive_Inspection_and_Training_Kit.md) | More expensive established classroom reference; no procurement |
| Cal Poly Pomona PROVES | $3,000 historical complete V2 price; $100 deposit listing sold out; new version price not verified | Assembled student flight articles and source/assembly guides; no verified Degen-1-equivalent Earth image return | Serious academic precedent; not a $100 complete kit, no release |
| University of Hawaiʻi Artemis | Under-$5,000 development goal, inquiry-only route; actual quote unknown | As-built educational platform and curriculum; MIT hardware repository | Reference only; not a cheap readily orderable kit |

No option is assumed to supply launch-ready hardware or flight heritage
for a derivative. No hardware was purchased or operated.

## Why MySat Basic is a useful *conditional* classroom lead

The [current catalog](https://www.mysatkit.com/product/mysat-basic-kit/)
describes the $128 model as electronics and a downloadable frame. It
lists camera, boards, sensors and programming tools, with a PH1
screwdriver, USB-C cable and separately printed frame required; the
18650 is described as recommended rather than mandatory. Do not
purchase cells or add radio/solar accessories for this project.

The public [frame source](https://github.com/MySatKit/MySatKit-Frame/tree/7ae0beb94beee0d7b51f4bf144fc30ca3b2aa78e)
links to assembly and printing guidance. Retrieved the linked
[Reference Guide](https://docs.google.com/document/d/146EPTvLMzydpwUMsbJWAC3gcRO6yPDe3p8kIpxRUwU4/edit?tab=t.ezartnjedew9)
and [Additional Information](https://docs.google.com/document/d/1NUjtfe9_cPGDKsoZeUW3AVMnm5jehRZ6ivZnFXJ12Fw/edit?tab=t.qwdrg9l5hezt)
as public plain-text exports on December 25:

- Reference Guide, last update June 2026: 46916 bytes, SHA-256
  `f07b082f1b670405be42da46ad0fc359b78f7a0eae677d6f297ce419d517fa85`.
  The guide covers staged electronics, programming and frame assembly.
  It describes ordinary USB input as a supply option and explicitly
  notes that its inhibit arrangement does not cover every possible
  power input. No safety or battery-cutoff equivalence to Degen-1.
  Camera storage/browsing is documented; actual local JPEG export into
  our archive is unverified.
- Additional Information: 17570 bytes, SHA-256
  `76066aceb8aee250e5512c180e8535ac2bcd1fd8b25a956aa0b47011ef395b0c`.
  The kit-specific 2026 section confirms that the Basic package
  after Jan. 1, 2026 no longer includes the optional solar assembly;
  the self-print list calls for 16 printed pieces when omitting it.
  Summing the published per-piece masses gives 91.5 g, consistent
  with the storefront's rounded 90 g. There is no actual slicer run
  or lab quote. Do not print files marked not for self-fabrication.

The storefront has older differently worded indexed package snapshots;
the dated guide and current-page description are not a confirmation of
the contents of a future shipment. Vendor says it ships to the U.S.,
but [January 2026 delay notice](https://www.mysatkit.com/2026/01/14/about-your-mysat-order-our-apologies-and-next-steps/)
and [October 2026 update](https://www.mysatkit.com/2026/10/08/%F0%9F%9A%80-mysat-is-back-on-track/)
report logistics interruptions. The later update describes planned
shipments, not verified receipt of this kit. No stock count, delivered
Minnesota price, tariff, current dispatch date, or exact shipped PCB
revision verified.

Illustrative **separate parts budget**: $128 plus 91.5 g of finished
PLA at the [previously documented library rate](Passive_Print_Service.md)
of $0.10/g = $137.15 before tax, shipping, failed prints or missing
tools, if that service accepts the job. The earlier $15 illustrative
150 g print allowance would make $143.00 before extras. Assume an
owned screwdriver, data-capable cable and supported PC; otherwise
those are additional costs. Neither calculation is an orderable cart,
supplier quote or permission to send files to the library.

License boundary: the exact frame repository tree has no root LICENSE
or copying file; publicly downloadable models and intended basic-kit
printing are not blanket redistribution permission. The
[firmware tree](https://github.com/MySatKit/MySatKit-Firmware/tree/f6707092133603af54dd423cd319f6b04fe7aa29)
contains GPLv3 text, not a license for all frame assets. Do not import
or distribute the meshes, code, guide, or screenshots in Degen-1.
Neither the kit's 100 mm cube dimensions nor its camera package
demonstrates compatibility with our BIRDS-derived teaching frame.

### Stop/go checklist for this separate classroom option

All of these are **not yet demonstrated**:

1. Exact revision, contents and actual delivered quotation confirmed;
   no requirement to buy an auxiliary battery or radio add-on.
2. The manufacturer provides matching documentation for that revision;
   all tools and non-licensed-to-redistribute pieces can be obtained
   directly by the builder. No plans copied into the Degen-1 ZIP.
3. Physical assembly performed in a suitable classroom/work area
   with supplier guidance and qualified oversight. Photograph and label
   parts, confirm inventory before assembly; do not force parts.
4. Qualified review establishes safe normal operation, including all
   available power inputs, before an energized trial. No inference
   from the existence of a removable inhibit or from an older guide.
5. A real, non-sensitive still file saved locally using the matching
   manufacturer workflow, then fed into our already verified
   [local image-to-page path](Cabled_Camera_Bench.md#capture-and-verify).
   This is **not** a Degen-1 flight image, remote operation or launch test.

Items 1–5 deliberately remain unverified. There is no authorization to
purchase/contact suppliers, operate a kit or change a power design.

## PROVES — actual reuse by separate student teams

[PROVES documentation](https://docs.proveskit.com/en/latest/) has
separate v1.5 and V3 assembly guide indexes, as well as an
[interactive illustrated build guide](https://docs.proveskit.com/en/latest/kit-viewer/).
The latter is a simplified Electra representation with an explicitly
placeholder controller and unresolved details; not a manufacturing
model. A useful model for how to document an assembly is the combination
of staged part lists, preintegration records and explicit unresolved
details. Do not treat the visualization as precise CAD.

The [official reservation page](https://095240-c9.myshopify.com/products/proves-kit-reservation)
is sold out in the observed result. Its $100 price is only a deposit
towards an old $3,000 V2 kit, with a historical estimated lead time of
about 1.5 months. No V3 full kit price/availability or landed cost
verified. The maintainer's [$1k historical design goal](https://github.com/proveskit)
is not a current beginner's basket; the maintainer cautions against
scratch manufacture without relevant PCB/mechanical experience.
The public shop and documentation disagree on near-term ordering.

[NASA's October 13, 2026 mission report](https://www.nasa.gov/blogs/smallsatellites/2026/10/13/nasa-launches-cubesats-to-test-communications-build-experience/)
independently confirms cross-university reuse, assembly of Maia and
a planned camera experiment on Taygeta. [CPP's Dec. 2 press listing](https://www.cpp.edu/news/in-the-news/2026/12/cpp-cubesat-successfully-deploys-from-iss/index.shtml)
describes a student PROVES satellite deployment; the
[NASA mission grouping table](https://www.nasa.gov/kennedy/launch-services-program/cubesat-launch-initiative/past-elana-cubesat-launches/)
still lists the Maia/Taygeta deployments as scheduled, not completed.
Do not silently reconcile these sources or attribute a successful
downloaded image to either. Deployment and planned camera use are
not verified camera return. Retain BIRDS-4 as the demonstrated Earth
image precedent in [EC-032](Reference_Mission_Evidence.md).

Pinned source screens: [controller hardware](https://github.com/proveskit/flight_controller_board/tree/2a7c1ec562a3f502427072772250f1d7ea1a3e3c)
has CERN-OHL-W v2 license; [PySquared](https://github.com/proveskit/pysquared/tree/1ff96f00ca38bee5d9f11203276982faf0281a92)
has MIT. Licenses are project/file-specific. Neither proves as-flown
revision equality. No operational changes, files, schematics, firmware,
mounts or drawings imported.

## Artemis — independently documented educational reference

[HSFL](https://www.hsfl.hawaii.edu/101cubesats/artemiscubesatkit/)
states the development target was under $5,000 and names Mahina
Aerospace as the distributor, with inquiries required. Its
[hardware tree](https://github.com/hsfl/artemis-hardware/tree/bcc649cf7932dcc410f8a594213383fb84e68d47)
includes source CAD and MIT license, with course and lab material linked
by the [project lead](https://www.franceszhu.space/artemis-cubesat-kit/).
[HSFL C3M](https://www.hsfl.hawaii.edu/c3m/) uses an adapted platform,
not proof the original educational kit is equivalent to the mission
derivative or returned an Earth image. No current quote or single-unit
stock, no new configuration selected.

## What changes in Degen-1

- Keep the phone-to-page and existing staged unpowered model as the
  first build. Add this decision record to the reader's entry point.
- Consider a supplier-supported integrated classroom option only
  if it clears the above checks. Avoid inventing a custom powered
  assembly to compete with a kit that already exists.
- Retain current unresolved original design gates and budget, do not
  count another project's demonstrations as ours.
- Stop repeated kit/camera shopping absent a materially new source
  or a concrete failure from the physical first build; next focus on
  auditable completion and the reader's ability to distinguish what
  is safe to assemble today from the unfinished original spacecraft.

All external sources examined December 25, 2026 Central. Third-party
documents are referenced, not redistributed. No procurement, contact,
hardware, RF, certification, launch or Print Test activity.
