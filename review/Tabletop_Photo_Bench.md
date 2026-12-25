# Build the tabletop photo bench (Rev C)

**Ground-only assembly guide · EC-024 / EC-025 / EC-026 · documented, not physically tested · 2026-12-21.**
This builds a reusable stand for a test target and a stock camera setup, not a
CubeSat chassis. It rehearses one part of the Earth-photo mission: acquire a
fresh photo, hand it to the ground tools, and open a printable page.

## Parts, tools and complete cost assumptions

| Qty | Part or tool | Keep it cheap |
|---|---|---|
| 1 | Existing Windows 11 computer with working built-in camera, keyboard and browser | Preferred. No separate mount or cable. |
| 1 optional | Logitech C270, P/N 960-000694, with factory clip and attached USB-A cable | Substitute only for the built-in camera; use a host with USB-A and a stable monitor the stock clip fits. No custom bracket or adapter in this build. |
| 1 | Flat corrugated cardboard base, at least 300 × 220 mm | Reuse a shipping box panel, without staples or protrusions. |
| 1 | Flat stiff cereal-box card, 200 × 165 mm, plus a 70 × 70 mm scrap from the same box | Target and brace. Do not put the camera or computer on the cardboard. |
| 1 | Plain paper patch, roughly 190 × 130 mm; about 400 mm of ordinary tape | On-hand supplies. White paper is for contrast. |
| 1 each | Ruler marked in mm, scissors and dark marker | Ordinary on-hand tools. No drilling, soldering, printer or fasteners. |

Incremental cost: **$0 if everything in the preferred setup is already on hand**.
If the only missing item is an external camera, the exact C270 was listed
on Dec. 20 at [$19.99, Best Buy](https://www.bestbuy.com/product/p/9928354),
[$27.99, B&H](https://www.bhphotovideo.com/c/product/825671-REG/Logitech_960_000694_C270_HD_Webcam_Black.html/specs)
and [$29.99, Logitech](https://www.logitech.com/en-us/shop/p/c270-hd-webcam.960-000694),
before tax or any shipping; check order-route details in [EC-023](Cabled_Camera_Bench.md).
Prices and local stock are not guaranteed. If you lack tape, tools, a suitable
host or a compatible monitor, those are additional costs, not covered by the
camera estimate. Do not buy a new computer, monitor, or satellite hardware
for this rehearsal. The [Logitech manual](https://www.logitech.com/assets/46735/2/hd-webcam-c270.pdf)
shows the stock clip and cable.

If you already own a JPEG-capable phone and data cable, [EC-034](Phone_Photo_Bench.md) substitutes those for the webcam; assemble steps 1–2 below, then use its separate documented import workflow.

## Layout

```text
SIDE VIEW (not to scale; dimensions in mm)

 built-in lens or C270 on stock clip             H = lens height above tabletop
          o -----------------------------------> center of drawn target
          |<-------- start around 600 --------->| ^
  stable PC/monitor                              | | 140 upright
  on the same table                       brace /| v
  _____________________________________________/_|____ work surface
                                         cardboard base, 300 × 220
                                           25 mm foot taped to base

EXTERNAL CAMERA ONLY: C270 ---- factory USB-A cable ---- PC
BUILT-IN CAMERA:      no external cable
EITHER PATH:          original image → normalized copy → checked archive → print.html
```

The 600 mm distance is a starting setup choice, not a fixed-focus specification
or a pass threshold. The base and target are not load-bearing. Do not raise the
computer or monitor on loose objects. If the target is too low for the lens,
tilt the built-in camera with its normal hinge or use the C270's stock pivot and
move the target. Keep the screen and camera stable.

## Optional full-size target template

[Download the one-page US Letter PDF](Tabletop_Photo_Target_Letter.pdf)
for the easiest print option, or [download the printable HTML](https://raw.githubusercontent.com/degenerateearth/AI-Spacecraft/refs/heads/degen-1/engineering-completion/review/Tabletop_Photo_Target.html) (save as `Tabletop_Photo_Target.html`), or open
[`Tabletop_Photo_Target.html`](Tabletop_Photo_Target.html) from the downloaded
repo in a browser. Print US Letter, landscape, at **100% / Actual size**; disable
headers/footers and any fit setting. Measure both 50 mm bars with your ruler.
If either is outside 49–51 mm, or if any lines or marks are clipped, use the
hand-cut method below instead. Do not size the cardboard from an on-screen view.
The template is optional; it adds one sheet and ink if you already have a
printer. The [EC-026 digital verification](Tabletop_Print_Verification.md)
confirms both the PDF drawing dimensions and a separate synthetic bench output.
It does not prove the physical printer scale or a real camera capture.

## Assemble and capture

1. Cut the target card to 200 × 165 mm. Draw a fold line 25 mm from a long
   edge; fold that foot backward. The visible face is 200 × 140 mm. Tape the
   paper patch to the face. Draw four distinct marks about 15 mm inside the
   corners, for example circle, X, square and triangle, and write a fresh short
   ID in the middle. Use no personal or identifying material. With the optional
   template, cut the print on the solid rectangle, align it with the cardboard
   edges and secure it flat before folding; the printed marks replace the paper
   patch and drawn symbols. Write a fresh ID in marker in the blank center.
2. Center the face across the 300 mm width of the base, approximately 100 mm
   from its front edge. Tape the foot flat. Cut the 70 × 70 mm scrap diagonally.
   Tape one right triangle behind the face with one short edge on the base and
   one against the upright. Slide the base gently; the face should stay up and
   the marks should remain visible. If the cardboard buckles or tape lifts,
   remake that piece before capture. Keep the jig away from the table edge.
3. Set the PC on a stable desk. Built-in route: leave the camera in the display.
   C270 route: seat the factory clip on a stable compatible monitor; check it
   does not rock or clamp against a fragile screen surface. If it cannot seat
   safely or the USB-A cable cannot reach with slack, use the built-in route
   instead. Connect only via the manufacturer's cable; keep it out of footpaths.
4. Open Windows Camera, choose the intended camera and point it at the ID.
   Start around 600 mm away, then adjust distance and lighting until all four
   marks plus the ID are sharp in one image. Save the original JPEG or PNG,
   not a screenshot of the preview. No RF or independent power supply is used.
5. Follow [EC-023, Capture and verify](Cabled_Camera_Bench.md#capture-and-verify),
   starting with its PowerShell commands in step 2. Use the original's actual
   path and fresh output folders. The source and received copies remain
   distinct; the handoff is local, not radio.

## Call it a pass only if

- The assembly stands without being held, the camera mounting is stable,
  and the original photo shows the fresh ID and all four distinct marks.
- Sender and checked archive agree on the normalized image digest, and the
  archive image is 640 × 480 RGB JPEG and no larger than 100,000 bytes.
- The generated page opens and shows the correct ID, the four marks and
  **Local bench rehearsal**. A run with an intentionally wrong expected digest
  reports mismatch and creates no completed archive (EC-023 step 4).
- Record host/camera model, actual standoff, on-hand versus purchased cost,
  original filename, digest, image size and each pass/fail result. If there
  was no real capture, the physical bench remains unverified. Printing is
  optional here; this is not The Print Test.

No flight hardware, battery, soldering, custom power, antenna or radio is used
or admitted by this package. Flight interfaces, power safety and G1 stay open.


### Copyable first-run record

```text
Date / builder:
PC, Windows version, camera model:
On-hand parts / purchases / actual incremental cost:
Lens-to-target distance and target ID:
Fixture stable / clip secure or built-in camera:
Original file / four sharp marks and fresh ID:
Normalized dimensions / mode / bytes:
Sender digest / matching archive digest:
Page opens / four marks and ID / Local bench rehearsal label:
Wrong digest rejected / no completed archive:
Overall PASS / FAIL / NOT RUN:
Notes:
```
