# EC-033 — camera identity evidence and real photograph replay

2026-12-24 · engineering working branch · **Ground-only, not a camera
or spacecraft release.** This checkpoint investigates the specific
educational imaging precedent and runs the existing camera-file-to-page
steps with a real, publicly identified Earth photograph. No hardware or
radio was used. No acquisition, purchase, or additional flight claim.

## What the successful reference actually used

- The BIRDS-4 mission team's [2023 dataset, version 2](https://data.mendeley.com/datasets/5kygfmfdmr/2)
  documents a commercial 5 MP ArduCam OV camera and a modified
  Lensation M12 lens. It describes 81 images from one BIRDS-4
  satellite, alongside 156 from BIRDS-3. Source is credited to
  Pooja Lepcha, Mark Angelo Cabrera Purio, BIRDS-3 Project Members
  and BIRDS-4 Project Members. DOI 10.17632/5kygfmfdmr.2,
  publication 2023-02-27; CC BY 4.0. The separate 2023 paper's
  89/81 counts and older team's 90/80 remain separate evidence.
- Mark Angelo Purio's project newsletter [issue 40, p. 79](https://birds1.birds-project.com/files/BIRDS_Newsletter_Issue_No_40.pdf#page=79)
  names the OV5642 sensor. A [Kyutech repository thesis, p. 15](https://kyutech.repo.nii.ac.jp/record/6827/files/kou_k_510.pdf#page=15)
  independently describes an OV5642 ArduCam module in the completed
  BIRDS-4 flight model. These establish a family/sensor, **not** an
  exact original module order code or lens order code. The dataset
  description's quoted quarter-inch focal length terminology needs
  clarification; do not treat optical format and focal length as
  interchangeable. No original lens drawing or exact order route found.
- [Manufacturer legacy B0068 listing](https://www.arducam.com/arducam-5mp-plus-spi-cam-arduino-ov5642.html)
  directs readers to a newer B006801 model. Neither listing identifies
  the exact flown hardware. The standard catalog lens is not the
  modified BIRDS lens. The [legacy product guide](https://docs.arducam.com/spi-cameras-for-arduino/hardware/arducam-shield-mini-5mp-plus/)
  supplies general component documentation, not the flown lens,
  hardware revision or manufacturing configuration.

Order-route screen (observed 2026-12-24 via public supplier listings;
prices and stock can change; no purchasing or contact):

| Candidate | U.S. quantity-one evidence | Disposition |
|---|---|---|
| Legacy ArduCam B0068 | [SparkFun DEV-18440](https://www.sparkfun.com/arducam-5mp-plus-ov5642-mini-camera-module.html): $72.95 out of stock; [DigiKey 1568-18440-ND](https://www.digikey.com/en/products/detail/sparkfun-electronics/18440/15203664): $72.95, zero available, 12-week standard lead-time listing; [RobotShop B0068](https://www.robotshop.com/products/arducam-mini-camera-module-shield-5-mp-ov5642-arduino) unavailable. | Not a reliably stocked or confirmed exact BIRDS-4 module. DigiKey ground $8.49 published general option gives illustrative $81.44 before tax/extras, but not a deliverable stock quote. |
| New B006801 | [ArduCam new module](https://www.arducam.com/arducam-new-5mp-mini-spi-camera-module-for-arduino-uno-raspberry-pi-pico-and-other-mcu.html); [RobotShop RB-Adu-344](https://www.robotshop.com/products/arducam-5mp-mini-spi-camera-module-for-arduino-uno-raspberry-pi-pico-and-other-mcus): $51.24, on demand, no retrievable ETA, shipping extra. | Not established as exact same sensor/board/lens/revision, no proven immediate source. Default lens substantially differs from reported modified reference. Requires separately documented host/cabling/fit and acceptance; no compatibility or cost claim. |
| Existing local webcam path | [EC-023](Cabled_Camera_Bench.md): existing webcam $0 or C270 documented separately. | Lowest out-of-pocket bench route unchanged. Ordinary consumer USB camera stays external to the passive model. |

**Decision:** do not buy either ArduCam item or replace the existing
camera candidate based on heritage. The BIRDS-4 family is credible mission
evidence, not a released bill of materials. The newer model is a possible
future educational component to investigate, not a drop-in substitute.
No changes to active BOM, budget, integrations or safety gates.
Manufacturer and distributor page details were observed via indexing and
public listings; no exact manufacturer PDF byte hash is asserted.

## Dataset access and fallback

The official dataset page exposed an archive named
`BIRDS-4_Images.zip` (1.81 MB) with
[its file link](https://data.mendeley.com/public-files/datasets/5kygfmfdmr/files/7e36f63d-0162-4c26-9ded-4e05cc185ef4/file_downloaded).
A direct request returned HTTP 403; the ordinary public download
control did not yield completed bytes within the browser's 15-second
wait. No archive or image hash obtained; no raw BIRDS images were
inspected, copied into this repository, or used as test input.
No access bypass was attempted. The team's [January 2022 project post](https://birds4.birds-project.com/document/taking-a-photo-of-the-south-american-landmass)
shows a published outreach image (presentation composite), not a
verified raw frame from that downloadable dataset.

For a **separate real-image file rehearsal**, use the broad full-disk
Apollo 17 photograph AS17-148-22727. This is NASA astronaut photography,
not from BIRDS, Degen-1, or a 1U satellite. It is a deliberately easy,
readily obtainable Earth image for exercising the existing local
normalizer, digest check, and printable page, not an optical performance
reference. A real image input differs from a synthetic test pattern;
it does not exercise a camera, flight system or actual radio transfer.

## Reproduction from this branch

No hardware required; Python 3 with Pillow installed. The input is
from the official [NASA image catalog](https://images.nasa.gov/details/as17-148-22727)
and [asset listing](https://images-api.nasa.gov/asset/as17-148-22727).
Source credit: Apollo 17 crew, NASA Johnson Space Center Gateway to
Astronaut Photography of Earth, 1972-12-07. [NASA image policy](https://gpm.nasa.gov/image-use-policy)
permits educational use of NASA material with attribution; no logo or
endorsement is implied. Original and derived photo are not committed
here (download from NASA). The output is for local rehearsal only and
should be accompanied by the source credit if printed.

1. Download [medium JPEG](https://images-assets.nasa.gov/image/as17-148-22727/as17-148-22727~medium.jpg)
   and save as `nasa-blue-marble.jpg` outside the repo. The observed
   input was 181,294 bytes, 1280 × 1280 RGB. Verify the file using
   SHA-256 `a68408d781f529434e210cf261c43fb529754659e300bbc9385a71441ecc0a83`.
   If it differs, verify the attribution and treat it as a new fixture;
   do not claim exact reproduction.
2. From the branch root run the existing steps. Example for a Unix shell;
   the equivalent PowerShell commands are in the [bench guide](Cabled_Camera_Bench.md#capture-and-verify).
   Choose new empty run name and replace the source path if needed.

   ```sh
   mkdir reference-run-001 || exit 1
   digest=$(python3 software/offline/prepare_bench_image.py ../nasa-blue-marble.jpg reference-run-001/sender) || exit 1
   cp reference-run-001/sender/normalized.jpg reference-run-001/received.jpg || exit 1
   python3 software/offline/ground_archive.py reference-run-001/received.jpg reference-run-001/archive --image-id 57 --local-bench --expected-sha256 "$digest"
   ```

3. Compare `sender/sender.json` with `archive/manifest.json`, not a
   fresh digest of the received image used as its own expected value.
   View `archive/print.html` locally; the page carries a **local bench
   rehearsal** notice, not a Degen-1 capture. Recognizable globe and
   aspect-preserving black padding are expected. For source attribution,
   keep this guide alongside the output. Do not claim a physical print.
4. Run the wrong-digest check in a separate nonexistent directory; ensure
   the command exits 2 and no rejected directory was created.

   ```sh
   python3 software/offline/ground_archive.py reference-run-001/received.jpg reference-run-001/rejected --image-id 57 --local-bench --expected-sha256 "$(printf '%064d' 0)"
   # Expected: JPEG SHA-256 mismatch; exit 2; no rejected directory.
   ```

## Executed evidence

Linux, Python 3.12.16, Pillow 13.0.0. Actual NASA JPEG decoded and
normalized to 640 × 480 RGB JPEG, quality 90, 49,075 bytes (below
100,000-byte local policy limit). Sender digest, copied receiver,
archive image digest and manifest agreed. Parsed the generated
self-contained PNG and checked decoded RGB pixels with Pillow
ImageChops against the archived image: exact match. Wrong digest
rejected (exit 2, no output directory). All 20 existing offline tests
passed. [Evidence record](Reference_Image_Rehearsal.json) preserves exact
observed source/derived/print hashes and outcomes; codec-dependent
output hashes are not a cross-version guarantee. No actual browser
pagination, printer, camera capture, radio, or assembly was tested.

The real photograph advances only the **software-file-to-page** part of
the hobbyist end goal. It does not make the BIRDS archive retrievable,
establish hardware completeness or satisfy The Print Test. No change to
G1, power hold, integrated layout, flight cost or readiness. No main merge.
