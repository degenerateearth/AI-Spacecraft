# EC-023 — Cabled camera to printable page

2026-12-20 · **Bench recipe documented; file path tested with synthetic inputs only**

## Parts and setup

Use an existing Windows 11 PC and its built-in camera first if they can make a
sharp JPEG still. New parts then cost $0; the external camera only exercises
the separate USB camera and its cable. A supported, working Windows 11 host
with Python 3, Pillow, browser, some free disk space, and a staffed local
capture session is assumed. No printer is required.

| Item | Reference or US single-unit order route (observed Dec. 20) |
| --- | --- |
| Example external camera | Logitech C270, **960-000694**, 720p/30 fps fixed focus, attached USB-A cable and stand. [Logitech](https://www.logitech.com/en-us/shop/p/c270-hd-webcam.960-000694) showed $29.99 in stock with free standard shipping; [manual](https://www.logitech.com/assets/46735/2/hd-webcam-c270.pdf) shows the connector and mounting clip. |
| Alternate source, same model | [Best Buy SKU 9928354](https://www.bestbuy.com/product/p/9928354) listed $19.99 with add-to-cart; [B&H LOWCBC270](https://www.bhphotovideo.com/c/product/825671-REG/Logitech_960_000694_C270_HD_Webcam_Black.html/specs) listed $27.99 in stock. Local inventory, tax and delivered price not verified. |
| Cable and card | Use the attached cable directly in a working host USB-A port, no separate cable, soldering tools, supply or adapter. Use scrap paper and a dark marker for a test card. A USB-C-only PC is outside the cost estimate; use an existing data-capable adapter or a built-in camera rather than assuming a charge-only adapter works. |

Estimated incremental parts: **$0 using existing compatible gear** or
**$19.99–$29.99 before tax and any shipping**, with an existing PC with USB-A.
The host and tools already on hand are prerequisites, not an all-new PC quote.
No purchase, serial-number match, driver enumeration or physical test occurred.

    Test card --visible light--> camera --attached USB-A cable--> Windows PC
    PC storage: original file -> normalized sender copy -> checked archive -> print.html

USB carries normal camera power and data from/to the same PC. No flight
battery, radio, spacecraft wiring, RF, or custom power connection. Put the
camera on a stable shelf or monitor, keep the cable slack, and do not plug a
damaged cable into the PC. This is an open-table, stock-device workflow.

## Capture and verify

1. Write a unique test-card label with four distinct corner marks. Keep the
   full card in frame with good lighting; avoid personal material. Plug in
   the camera and use Microsoft's [Camera app instructions](https://support.microsoft.com/en-us/windows/hardware/camera/how-to-use-the-windows-camera-app)
   to select the correct camera and take a photo. Find the new file in
   [Pictures → Camera Roll](https://support.microsoft.com/en-us/windows/hardware/camera/fix-a-missing-camera-roll-in-windows)
   or the configured save location. Keep the original unchanged. Prefer a
   local non-sync folder and a JPEG or PNG, not a screenshot of the camera app.
   If the camera does not enumerate or the card is not sharp, stop and mark
   capture unverified; do not replace it with the synthetic demo.
2. In PowerShell, at this repository's root, use Python 3 with the Windows
   launcher. Replace the input path with the original photo's actual path.
   Choose a fresh run name on retries. Install may need internet;
   normalization and archive creation do not.

   ```powershell
   py -3 -m venv .venv
   .\.venv\Scripts\python.exe -m pip install Pillow
   $src = 'C:\path\to\original.jpg'
   $run = 'bench-run-001'
   if (Test-Path $run) { throw 'Choose a fresh run name' }
   New-Item -ItemType Directory -Path $run -ErrorAction Stop | Out-Null
   $digest = .\.venv\Scripts\python.exe software/offline/prepare_bench_image.py $src "$run/sender"
   if ($LASTEXITCODE -ne 0) { throw 'Sender preparation failed' }
   Copy-Item "$run/sender/normalized.jpg" "$run/received.jpg" -ErrorAction Stop
   .\.venv\Scripts\python.exe software/offline/ground_archive.py "$run/received.jpg" "$run/archive" --image-id 57 --local-bench --expected-sha256 $digest
   if ($LASTEXITCODE -ne 0) { throw 'Archive verification failed' }
   ```

   The sender records source and normalized hashes in `bench-run-001/sender/sender.json`.
   The receiver uses the sender's expected digest, not a digest regenerated
   from received bytes. Each fresh run directory keeps its sender, receiver
   and archive together; the pre-existing-directory check prevents an ordinary repeat
   from replacing the receiver. The original remains outside the run. Copying
   a file locally rehearses handoff, not radio transfer. This is an integrity check, not authentication.
3. Verify the archived SHA-256 matches the sender JSON. Open
   `bench-run-001/archive/print.html` and confirm the correct card, all four marks, and
   the **Local bench rehearsal** notice. The recorded JPEG must be 640 × 480
   RGB and at most 100,000 bytes. The bounded normalizer preserves aspect ratio
   with black padding, does not promise identical output across codec versions,
   and does not intentionally carry metadata into the derived JPEG.
4. Negative check using a fresh destination. This must exit 2, report
   SHA-256 mismatch, and leave no `bench-run-001/rejected` directory.

   ```powershell
   .\.venv\Scripts\python.exe software/offline/ground_archive.py "$run/received.jpg" "$run/rejected" --image-id 57 --local-bench --expected-sha256 ('0' * 64)
   if ($LASTEXITCODE -ne 2 -or (Test-Path "$run/rejected")) { throw 'Negative check failed' }
   ```

Record PC/OS and camera identity, test-card label, input filename, digest,
bytes, verification outcomes and any visual failure. The fixture test ran
on Linux (Python 3.12 and Pillow 13.0.0). Windows commands are documented,
not executed; real capture, visual card inspection, hardware and physical
printing were not tested. No G1, spacecraft BOM, power, cost-budget or
flight status change. The Print Test still requires an actual downlinked
Earth image from Degen-1 printed on paper.
