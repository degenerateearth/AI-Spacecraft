# Offline piCAM capture reconstruction

**Tested on host with synthetic fixtures only.** This is a reference for the
flight-to-ground image workflow, not flight code, an RF protocol, or a camera
driver. It opens no ports and does not issue commands. It consumes one already
isolated binary UART capture: zero-based image sentences followed by exactly
one `FACE` trailer, with original CR/LF bytes. Strip boot/status sentences
upstream; this decoder does not recover from corruption or accept reordered
UART records. Keep the original capture separately for audit.

    python3 software/offline/picam_capture.py capture.bin image.jpg
    python3 -m unittest discover -s software/offline -v

The unit suite is standard-library-only; if Pillow is installed, a separate
case also generates and decodes a full 640 × 480 JPEG.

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
integrity profile, and a ground print workflow. Do not infer the selected radio's
payload size, framing, operation or regulation from the UART record format.
