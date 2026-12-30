# DEGEN-1
## Hobbyist 1U-class imaging build — US$2,000 hardware cap

Updated 30 December 2026. Status: **HOBBYIST BUILD BASELINE / NOT BUILT / NOT FLOWN**.

**Goal:** build the spacecraft hardware for **US$2,000 or less**.

**Current total:** **US$1,411.37**, including parts, shipping estimate, tax estimate, and contingency. Margin under the cap: **US$588.63**.

**Mission that fits this budget:** capture a recognizable photograph of Earth, store it onboard, and return health telemetry plus image data to a small ground receiver. The realistic flight test is a high-altitude balloon, not orbit. Bench tests come first.

**The US$2,000 covers flight-ready hobbyist hardware. It does not buy a launch to orbit.**

Read the [budget change note](review/Budget_Change_2026-12-30.md) for why the earlier no-ceiling commercial design was set aside, and what was cut.

## Where to start

1. [Budget summary](procurement/Budget_Summary.md) — cap, total, and what is excluded
2. [Bill of materials](procurement/BOM.csv) — per-item price, source link, running total
3. [Hobbyist baseline](engineering/13_Hobbyist_Baseline.md) — mission, parts, and honest limits
4. [Build and test plan](engineering/14_Build_and_Test_Plan.md) — bench, ground radio, balloon
5. [What orbit would add](engineering/15_What_Orbit_Would_Add.md) — rideshare, FCC, NOAA
6. [Price sources](procurement/Price_Sources.md) — what was verified on 30 December 2026

## What this build is

DEGEN-1 remains a consumer-AI-assisted spacecraft experiment. The current article is a 1U-class hobbyist payload:

- printed PETG frame with aluminum closeout panels;
- Raspberry Pi Zero 2 W and Camera Module 3;
- two protected 18650 cells, a Waveshare solar charger, and hobby solar cells;
- 915 MHz LoRa radio and a matching Pico W ground receiver;
- IMU, GPS, pressure, and power sensors;
- bench instruments and one high-altitude balloon kit.

No active attitude control is included. The camera looks where the payload happens to point. Images are stored on the microSD card. The radio sends health packets and small thumbnails; full images are recovered from the card after a balloon flight or read over USB on the bench.

This hardware is not a qualified CubeSat, not a dispenser-ready 1U, and not authorized for orbit.

## Budget snapshot

| Item | USD |
|---|---:|
| Parts, including balloon flight kit | 1,035.24 |
| Shipping estimate | 165.00 |
| Tax estimate, 8% of parts | 82.82 |
| Contingency, 10% | 128.31 |
| **Total** | **1,411.37** |
| Hard cap | 2,000.00 |
| Margin | 588.63 |

Helium, a 3D printer, and a computer are outside this total. Orbital launch and licensing are outside this total and far above US$2,000.

One line, the Klein MM325 multimeter, is marked `PRICE_PAGE_UNVERIFIED` because the seller page could not be retrieved. The budgeted figure is US$34.98 from a dated search listing.

## Earlier design, preserved

The September 2026 package is still here. It described a commercial or BIRDS-derived 1U CubeSat for one year of LEO imaging, with no arbitrary budget ceiling. That work is history and audit evidence. It is not the current purchasing baseline.

- [Revision A snapshot copies](history/revision_a/README.md)
- [Project overview](Project_Overview.md)
- [Project constitution](Project_Constitution.md)
- [Milestones](MILESTONES.md)
- [Configuration log](review/Configuration_Log.md)
- Earlier engineering reports remain in [`engineering/`](engineering/01_Mission_and_Architecture.md)
- Earlier component evidence remains in [`Components/`](Components/README.md)

`SHA256SUMS.txt` still hashes the earlier issued package. It was not regenerated for this revision.

## Project purpose

Read the [Project Overview](Project_Overview.md) for the AI-assisted engineering experiment and the owner's [Project Constitution](Project_Constitution.md). A dated constitution amendment records the US$2,000 hardware cap. The constitution's orbital photograph and printed-image criteria remain later success levels. This revision does not claim them.

The consumer-AI constraint is unchanged: a standard ChatGPT Plus class subscription and free/open tools where practical. AI authorship is not an engineering release. No hardware has been purchased or tested under this baseline.
