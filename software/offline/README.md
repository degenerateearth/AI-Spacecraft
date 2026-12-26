# Degen-1 offline imaging tools

## Start here: no-hardware demo

For a clean-host synthetic-only rehearsal, use the [dated exact wheel and
Windows/macOS/Linux setup recipe](../../review/Clean_Host_Rehearsal.md). It
records the verified fresh Linux install, platform limits and dependency
security advisory. The frozen historical kit predates that supplement.

For ordinary trusted local-image work, choose a current supported Pillow
version after reviewing its security advisories. From the repository root,
use Python 3 and install Pillow in a virtual environment. These commands work in a macOS or Linux shell; on Windows
PowerShell use `py -3 -m venv .venv` and substitute
`.venv\Scripts\python.exe` for `.venv/bin/python` on the next two lines.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install Pillow
.venv/bin/python software/offline/demo.py demo-output
```

Open `demo-output/print.html` in a browser or in its print preview. You
should see a labeled synthetic test pattern, image ID, and SHA-256. The
command reports the intentionally missing segment, resends it, and verifies
the recovered JPEG against the original. The folder also holds `image.jpg`
and `manifest.json`, with hashes for the JPEG and print file. For another run
choose a new folder name; existing folders are never overwritten. Installation
may need internet access; the demo itself does not. No camera, radio, printer
or private files are needed.

This starts at the simulated transfer, not the physical camera. It is not
The Print Test: that requires Degen-1 to capture and downlink a real Earth
image that is then physically printed.

## Next: cabled camera bench rehearsal

Build the [tabletop photo bench](../../review/Tabletop_Photo_Bench.md)
first: a simple cardboard target stand, a stock camera, exact parts and
assembly steps, and a copyable acceptance record. Neither a 3D printer
nor a paper printer is required. That guide links the
[camera-to-page recipe](../../review/Cabled_Camera_Bench.md#capture-and-verify)
for the actual local still and archive. Only the software file path was
exercised with fixtures, not the real physical assembly or camera.

## Offline piCAM capture reconstruction

**Tested on host with synthetic fixtures only.** This is a reference for the
flight-to-ground image workflow, not flight code, an RF protocol, or a camera
driver. It opens no ports and does not issue commands. It consumes one already
isolated binary UART capture: zero-based image sentences followed by exactly
one `FACE` trailer, with original CR/LF bytes. Strip boot/status sentences
upstream; this decoder does not recover from corruption or accept reordered
UART records. Keep the original capture separately for audit.

    python3 software/offline/picam_capture.py capture.bin image.jpg
    python3 -m unittest discover -s software/offline -v

The core transfer and decoder tests run using the standard library. Install
Pillow to run the full JPEG, archive and demo tests; otherwise those tests
are skipped.

Reference: [SkyFox piCAM Rev. A/2025](https://skyfoxlabs.com/pdf/piCAM_Datasheet_rev_A_2025.pdf),
pp. 7–8. Derivation: the documented example has 990 numbered 28-byte
records and 27,719 JPEG bytes. That fits 27,720 available bytes with one pad
byte. The repeated count excludes the trailer even though the prose describes
the trailer alongside that count. The parser trims to the reported JPEG byte
length and verifies JPEG start/end markers, not full JPEG structure, pixels
or authenticity. Health fields are not promoted to calibrated measurements.
The 100,000-byte default is the project's review allocation and can be
overridden for offline audit; it is not an asserted sensor maximum or a
flight RAM guarantee.

Before using this interface with hardware, reconcile the firmware identity and
capture several real transfers including an exact 28-byte multiple, which is
not demonstrated by the datasheet example. Confirm exact-length padding,
no-flash output, fixed trailer syntax and timeout/retry behavior. Future work
includes real-camera captures, bounded flight buffering
and persistent capture sessions, an application-layer loss/retransmission and
integrity profile. The offline print workflow is described below. Do not infer the selected radio's
payload size, framing, operation or regulation from the UART record format.

## Offline file transfer reference

[image_transfer.py](image_transfer.py) accepts the binary output of the
capture decoder. One local transfer takes an expected manifest (image ID,
size, chunk size, SHA-256); the receiver tracks missing indices, accepts
out-of-order data and identical repeats, and rejects bad lengths, mismatched
metadata/CRC and conflicting repeats. Whole-file digest verification is
mandatory before release. The receiver must be restarted after a final digest
mismatch. CRC-32 covers a canonical big-endian image ID, index and total plus
the payload, but these are in-memory records, not a released wire format.
The manifest and its digest must come from a trusted source. CRC and SHA-256
alone provide no sender authentication or replay protection.

The reference caps a transfer at 100,000 bytes and 4,096 segments. Test chunk
sizes are fixtures, not a radio MTU or data-budget input. The combined
test suite exercises capture through loss, out-of-order delivery, duplicates
and targeted resend, using only deterministic synthetic input. It does not
define radio framing, persistence, scheduling, retries per pass, avionics
RAM use, command security or ground printing.

## Ground archive and print handoff

With the existing Python environment and Pillow installed, pass a reconstructed
640 × 480 RGB JPEG and the expected SHA-256 from the trusted transfer manifest:

    python3 software/offline/ground_archive.py received.jpg new-archive \
      --image-id 57 --expected-sha256 <verified-transfer-digest>

Replace the bracketed value with the actual 64-digit digest. Do not substitute
a fresh hash of the received file without an independent expected value.
The destination must not exist. The command stores the byte-exact JPEG, a JSON
manifest with file hashes, and a self-contained `print.html` with only normalized
PNG pixels. JPEG metadata is not copied to the print file. The page needs no
network, has no scripts, and claims no capture time or ground location. Open
it locally and use the browser's print preview before choosing paper and a
printer. The tool does not issue printer commands.

The tests check matching printable pixels, stable archived JPEG bytes,
digest and shape rejection, and refusal to overwrite an archive. They drive
the synthetic UART-to-transfer-to-archive path through selective resend.
These unit tests do not prove pagination, printer output, color, paper, or a
real RF link. The folder should be treated as complete only if the command
succeeded and its manifest hashes verify. Power-loss persistence and trusted
provenance storage are still open. PNG encoding and image-decoder behavior
may vary by Pillow build; per-archive hashes identify outputs, not a promise
of identical cross-version rendering.

### Optional Chromium PDF verification

With Python, Pillow, Playwright, a working Chromium with host fonts, and
PyMuPDF installed:

    python3 software/offline/verify_browser_print.py new-print-evidence

Pass `--chromium /path/to/chromium` to test an existing compatible executable.
This is a synthetic offline check. It runs the archive CLI, renders Letter
and A4 without browser headers or footers, checks the full ID and JPEG digest
inside the page margins, and samples all four image quadrants on the rendered
PDF. See [the recorded run](../../review/Chromium_Print_Verification.md).
A valid PDF does not demonstrate physical printer margins or color accuracy.

### Optional tabletop print verification

The [tabletop target and bench check](../../review/Tabletop_Print_Verification.md)
uses the same optional tools and a rasterized drawing, not an actual capture:

    python3 software/offline/verify_tabletop_print.py new-tabletop-evidence

It checks separate landscape and portrait Letter PDFs, actual digital scale,
archive digest, rejected wrong digest and the rasterized output image. Pass
`--chromium /path/to/chromium` if an existing compatible browser is needed.
Actual paper scale, camera and Windows operation remain untested.

### Use a real public Earth photograph without a camera

[EC-033](../../review/Reference_Camera_and_Real_Image_Rehearsal.md#reproduction-from-this-branch)
reproduces the existing local file-to-page steps on NASA's Apollo 17
photograph AS17-148-22727, with source credit and exact recorded
hashes. It exercises actual photographic pixels rather than generated
test graphics, but neither a 1U capture nor a physical print. No
changes to the simulator, radio profile, camera hardware or The Print Test.
