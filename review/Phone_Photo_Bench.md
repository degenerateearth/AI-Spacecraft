# EC-034 — Use an existing phone instead of buying a webcam

2026-12-24 Central · ground-only tabletop exercise · documented hardware
route, TESTED synthetic input limits; physical capture / USB import / print
NOT RUN. This is not a standalone spacecraft or an internal camera
installation. No battery work, new electronics, radio link, autonomous
capture, or launch task is part of it.

## Pick the minimum build

If you already have a recent iPhone and a computer, you can build the
[cardboard target stand](Tabletop_Photo_Bench.md#assemble-and-capture)
without buying a separate camera or a monitor on which to hang it. Keep
the passive 1U mockup separate, fully supported on the desk; no phone or
electronics go in or on the frame.

| Qty | Required item | Incremental cost if owned |
|---|---|---:|
| 1 | Existing iPhone, e.g. iPhone 16e (JPEG still capability) | $0 |
| 1 | The phone's existing data-capable USB cable with compatible computer port | $0 |
| 1 | Existing Windows 11 computer, Apple Devices and Photos, Python 3, Pillow, browser, local storage | $0 |
| 1 set | 300 × 220 mm scrap corrugated base, 200 × 165 mm stiff card plus 70 × 70 mm scrap, 190 × 130 mm paper patch, about 400 mm tape | $0 |
| 1 each | Ruler, scissors, marker | $0 |
| Optional | Existing paper printer, paper and ink | not assumed |

Total **$0 incremental if all listed items are already owned**;
the existing phone/host are not free to purchase. If the cable is
charge-only, the computer lacks a compatible port, or storage/software
is unavailable, the cost is unknown; try the PC's existing camera
instead. Do not buy a phone for this exercise. If all other items are
owned except tape, use the existing $5.80 roll allowance from the
[parts guide](Hobbyist_Start_Here.md#one-bill-of-materials).
No stand is needed for the phone: hand-hold it with both hands
over the clear work surface, rest forearms if helpful, and put it flat
on the desk before attaching a cable. Do not prop it against fragile
cardboard or hang it from the passive frame.

## Layout and first use

```text
     phone held safely                 card stand on its own base
     above clear desk  ---> photo ---> [four marks + unique ID]
       (no cable while taking photo)
                                  
 after capture: phone on desk -- stock data USB cable --> trusted PC
         local JPEG -> existing sender -> checked local archive -> page
```

1. Assemble the target using steps 1–2 of the [existing guide](Tabletop_Photo_Bench.md#assemble-and-capture).
   Keep the target upright and stable, far from the desk edge; write a
   fresh non-personal ID. If the stand is not stable, redo it first.
2. Use the phone's standard Photo mode. Apple's
   [format guide](https://support.apple.com/en-us/120267) describes choosing
   the JPEG-compatible capture setting. Apple's
   [camera settings guide](https://support.apple.com/guide/iphone/iphb362b394e/ios)
   describes 12 MP Photo Mode where the device exposes it. Choose that
   resolution temporarily if available, turn Live Photo off if using it,
   and avoid 24/48 MP or RAW input. For iPhone 16e,
   [Apple's specifications](https://support.apple.com/en-us/122208)
   also document a 12 MP 2x photo option; the 12 MP Photo Mode control
   itself has not been confirmed on a physical 16e.
   Capture only the card, in good light, with all four marks and the ID
   clearly readable; no sensitive background. The capture distance is not
   a pass threshold. Restore your preferred camera settings afterward.
3. Follow Apple's official [Windows USB photo-import guide](https://support.apple.com/en-us/120267).
   If Apple Devices is not installed, use the official Microsoft Store
   route linked by Apple. Connect only to the builder's own trusted
   computer, unlock as needed, and approve device trust only if intended.
   In Windows Photos choose only the new card JPEG and import to a local
   folder. Do not select all photos, delete media from the phone, create a
   cloud account, or change existing syncing for this exercise. If import
   isn't available, stop; do not treat a screenshot as a captured photo.
4. Open the imported JPEG to confirm the ID. It must be an actual
   single-frame JPEG/PNG no greater than 20,000,000 bytes and 16,000,000
   pixels (width × height). A 4000 × 3000 example is 12 MP and eligible;
   6000 × 4000 is 24 MP and is rejected. If the device does not expose a
   suitable mode, use a local copy exported/resized to at most 12 MP,
   retaining the imported file and explicitly recording resizing as a
   separate preprocessing step, or use the existing PC camera instead.
   No automatic HEIC conversion or permission to access personal media
   is implied by this guide.
5. Follow [EC-023's existing commands](Cabled_Camera_Bench.md#capture-and-verify)
   starting at step 2 with the imported file's actual path. Use a fresh
   run name. The input should not be in the run folder. The sender and
   received copies are distinct. Check the source SHA, exact normalized
   byte count, SHA match, dimensions, all marks, ID, and the labeled
   local-bench page. Perform the existing wrong-digest negative check
   (exit 2 and no output). Do not publish photo originals: they may
   contain location or device metadata even if the derived JPEG does not.

Pass criteria for a **future physical** run: fixture stable; captured
not synthetic; marks and fresh ID readable before and after archive;
source and sender SHA recorded; archive matches sender; normalized
640 × 480 RGB no larger than 100,000 bytes; negative check fails closed.
Record source dimensions, capture device, any resize/import step and
actual cost in the [first-use record](Hobbyist_Start_Here.md#one-first-use-record).
If any check fails, label it accordingly. Physical print is optional
and does not count as The Print Test.

## Avoid expensive or unavailable alternatives

The previously documented C270 is still the preferred known external
webcam route: no separate computer or case needs to be bought.
Two alternative procurement screens (not selected flight parts):

- Seeed **402990004** enclosed mini webcam is $8.90 on the
  [manufacturer listing](https://www.seeedstudio.com/300K-Pixel-USB-2-0-Mini-Webcam-p-1499.html).
  DigiKey [402990004-ND](https://www.digikey.com/en/products/detail/seeed-technology-co-ltd/402990004/5488098)
  indexed 62 units at $8.90, with 4-week standard replenishment and
  possible tariff; the live detail page was unavailable in the lookup.
  [Mouser](https://www.mouser.com/en/ProductDetail/Seeed-Studio/402990004?qs=SElPoaY2y5Iqq8Oz8ZhUQQ%3D%3D)
  indexed 71 units/$8.90, potential 30% tariff; direct detail unavailable.
  Unit price, not delivered quote. Illustrative DigiKey standard shipping
  $8.49 from prior checkpoint makes $17.39 before tax/tariff.
  Manufacturer lists 640 × 480 and USB, but only older Windows versions;
  80 × 120 × 34.4 mm stated dimensions include uncertain cable/package
  extent, not a dimensioned mounting specification. No modern Windows
  compatibility or safe mounting geometry verified. Hold as an external
  spare candidate; do not select as an internal mount.
- Raspberry Pi's official [Zero case](https://www.raspberrypi.com/products/raspberry-pi-zero-case/)
  is a documented tool-light enclosure for the Zero family and Camera
  Modules 1/2 using its included short adapter cable; Camera Module 3
  does not fit the camera lid. This is a useful **commercial desktop
  camera assembly precedent**, not a spacecraft. Headerless Pi Zero 2 W
  [PiShop SKU 1799 / SC1146](https://www.pishop.us/product/raspberry-pi-zero-2-w/)
  lists $17.25, maximum one, stock not confirmed; [DigiKey SC1176](https://www.digikey.com/en/products/detail/raspberry-pi/SC1176/15298147)
  zero with ETA unknown. Official camera module 2
  [PiShop SKU 269 / SC0023](https://www.pishop.us/product/raspberry-pi-camera-module-v2/)
  $16.50 stock not confirmed; [RobotShop RB-Ras-13](https://www.robotshop.com/products/raspberry-pi-camera-module-2)
  current detail $27.80 restocking with no ETA, despite older indexed stock;
  [DigiKey SC0023](https://www.digikey.com/en/products/detail/raspberry-pi/SC0023/6152810)
  zero and discontinued at that distributor. Official case
  [PiShop SKU 803 / SC0049](https://www.pishop.us/product/official-raspberry-pi-zero-case-mini-camera-cable/)
  indexed $5.95 in stock. Those three PiShop price points total $39.70
  before power supply, storage, display/input accessories, shipping/tax.
  The $74.95 PiShop K2B-1388 starter kit includes a different case; stock
  not confirmed and it does not include a camera. Cost/availability
  and incremental complexity do not beat the existing phone or stock USB
  camera. Do not buy or assume another camera or case is compatible.
  [Official quick start](https://www.raspberrypi.com/quickstart/raspberry-pi-zero-2-w-quick-start-guide/)
  is the reference for this consumer assembly, not an integrated design.

Prices and stock signals checked December 24, 2026, Central. No supplier
contact, order, or purchase; actual delivered costs remain unknown.
Neither candidate alters the existing 1U frame or G1.

## Software evidence

On Linux Python 3.12.16 / Pillow 13.0.0, exercised current
normalizer with a generated 4000 × 3000 four-color image stored
sideways as 3000 × 4000 JPEG and EXIF orientation 6 plus comment.
This is not a phone or real test-card photo. Correct orientation restored,
source bytes unchanged, oriented RGB JPEG 640 × 480, EXIF absent, identical
sender/receiver bytes, labeled archive, and wrong-digest rejection.
A second synthetic JPEG 6000 × 4000 correctly failed before output.
The existing 20 offline tests also passed. Exact fixture/result:
[source recipe and assertions](Phone_Photo_Fixture.md).
No iPhone, Windows, actual camera, import, printer, passive fit,
integration or flight verification performed.
