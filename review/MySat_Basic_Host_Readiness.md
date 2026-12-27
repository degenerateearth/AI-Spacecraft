# MySat Basic: computer readiness and delivered-version gate

EC-041 · December 27, 2026 · **desktop education kit only; HOLD**.
Companion to the [single build guide](MySat_Basic_Desktop_Build.md).
This is a preparation checklist, not a new hardware configuration.
It avoids requiring a hobbyist to download the wrong driver or
assume the newest firmware is compatible with an undelivered kit.

## Before spending anything

| Item | What to establish | Source |
|---|---|---|
| Windows PC | Windows 10 or newer, 64-bit for Arduino IDE 2; use a currently supported OS and IDE. Actual owner PC OS/version/architecture not observed. | [Arduino official install guide](https://docs.arduino.cc/software/ide-v2/tutorials/getting-started/ide-v2-downloading-and-installing) |
| USB access | Data-capable USB-C cable matched to actual kit and host; Basic inventory does not supply it. Confirm actual programmer/host connectors; if necessary obtain a suitable adapter, not a different programmer. | [Basic contents](https://docs.google.com/document/d/1hl0vNMM4FHnVfvSTGvF9HXHiMLDP0pOSZzKDZ0LNslE/edit) |
| Local photo viewing | Private local 2.4-GHz Wi-Fi and a supported browser; no Internet-facing device, battery, solar or optional RF module. | [Vendor operating guide](https://www.mysatkit.com/operating/) |
| Local image archive and print | Current supported Python/Pillow environment and ordinary paper-printer access if physical acceptance is desired. | [Existing local workflow](Cabled_Camera_Bench.md#capture-and-verify), [offline tools](../software/offline/README.md) |

No new software purchases are specified; any adapter, actual
printing costs or personal computer/network deficiencies are additional.
Do not install anything onto an owner's computer from this record.
Do not use old unsupported OS versions solely to match an old guide.

## Vendor software identity, conditional on the delivered revision

The manufacturer's June 2026 guide, Module 2, permits proceeding
after the basic computer setup, but warns that some functions may
require an update. It is not evidence of which firmware is shipped.
The current manufacturer firmware repository HEAD was checked against
the already pinned revision on December 27:

- [f6707092133603af54dd423cd319f6b04fe7aa29 README](https://github.com/MySatKit/MySatKit-Firmware/blob/f6707092133603af54dd423cd319f6b04fe7aa29/README.md)
  (Aug. 19, 2026). Its release notes identify package V1.4.1,
  ESP32-CAM V1.4 and Nano V1.3.0. Full support is listed for MySat
  boards V1.5.6+, partial for V1.5.2+. No inference from
  "partial" to complete camera workflow is justified.
- The vendor guide's own display/version reference is ESP32-CAM
  V1.4, consistent with those release notes. The kit inventory
  identifies board A and B, but does not establish delivered board
  revision or installed firmware. Do not choose a flash procedure
  based solely on the date of purchase or on that README.
- Basic documentation specifically lists a CP2102-based converter;
  for the delivered unit matching that identity, use
  [Silicon Labs' official CP210x driver](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers).
  The guide describes an installer executable; the current supplier
  offers a universal Windows driver too. Follow the current
  driver publisher's instructions and OS compatibility; do not
  assume an .exe is supplied. Do not install an unidentified
  third-party driver.

If the matching delivered configuration does need the manufacturer's
software preparation, these are the source identities to reconcile
with the current instructions, **not a device-programming recipe**:

| Component | Vendor's documented selection | Independent publisher/source check |
|---|---|---|
| IDE | Arduino IDE 2.0+ | [Official supported versions](https://support.arduino.cc/hc/en-us/articles/22301294333084-Supported-versions-of-Arduino-IDE); use a supported current IDE compatible with the selected kit workflow. |
| ESP32 board support | Espressif 2.0.17 in Module 2 | [Official dated release](https://github.com/espressif/arduino-esp32/releases/tag/2.0.17), May 23, 2024. It exists, but no current OS/IDE compatibility or security validation of this old package was performed. |
| Local file-system extension | LittleFS uploader 1.6.3 | [Developer release](https://github.com/earlephilhower/arduino-littlefs-upload/releases/tag/1.6.3), Jan. 15, 2026; [its own package metadata](https://github.com/earlephilhower/arduino-littlefs-upload/blob/1.6.3/package.json) requires IDE 2.2.1 or higher, stricter than guide's generic 2.0+. |
| Vendor software package | Matched kit release, not arbitrary latest | [Pinned manufacturer source README](https://github.com/MySatKit/MySatKit-Firmware/blob/f6707092133603af54dd423cd319f6b04fe7aa29/README.md), V1.4.1 version/board support above. |

The extension's GitHub release API identifies asset
`arduino-littlefs-upload-1.6.3.vsix`, 23,473 bytes, reported SHA-256
`22c02d4f02cc094657c9db5cc8231d5e111829f8fd7d6e7be7633c6fdd1b7c3f`.
This is publisher metadata, not a locally tested installation.
No installer, driver, vendor firmware or extension was installed,
built, flashed or connected to hardware. Reconfirm support and
security at the time of actual use.

## Receive-and-record checklist (not yet run)

1. Record actual package label, board A/B revisions, delivered
   controller/programmer and supported kit document revision.
2. Record host Windows version/architecture and available USB
   connectors, appropriate cable, usable private network, browser
   and paper-printer availability. Note missing items and cost.
3. Once the enclosure/fit and safe manufacturer setup gates are
   cleared, record actual firmware versions using the manufacturer's
   supported identification procedure. If a version or support claim
   differs, stop and reconcile with the vendor documentation instead
   of mixing board/firmware revisions. Do not update an unknown kit
   simply because a newer repo exists.
4. For the first photo use the [existing desktop acceptance record](MySat_Basic_Desktop_Build.md#4-desktop-acceptance-record-all-not-run).
   Record original file identity and digest and visibly match the
   fresh target to printed output. A displayed JPEG alone is not
   proof of original-file export or paper output.

There is no delivered kit, no host inspection on Trace's PC and
no physical software test. Windows image-file saving is unverified.
The price/availability, Basic plain-Plate closure and actual
revision gates remain open. The $128 kit remains preorder-only
per the Dec 26–27 evidence; this does not authorize spending.
The orbital Print Test and flight release remain separate.

## Source custody

Retrieved the public Guide EN and Basic contents again Dec 27;
both matched EC-039 SHA-256 exactly (`f07b082f1b670405be42da46ad0fc359b78f7a0eae677d6f297ce419d517fa85`
and `a6e1687a42c9b60a76587beac4235b4bd454ae15c3a53295e1aaf632bd7d57e9`).
The pinned vendor README retrieved directly has SHA-256
`30622fd3f82ed77f09d3c948ad6b2a4d24350810708b5be7ad84592e4a6bf18f`.
Board support is the publisher's stated support, not verified
hardware compatibility. No third-party binaries or guide text
redistributed.
