# DEGEN-1
## 1U CubeSat engineering model — US$2,000 hardware cap

Updated 30 December 2026. Status: **ENGINEERING-MODEL BASELINE / NOT BUILT / NOT LAUNCH-QUALIFIED**.

**Goal:** build a minimal orbit-representative 1U engineering model for **US$2,000 or less**. No orbit is claimed.

**Current total:** **US$1,691.13**, including parts, shipping estimate, tax estimate, and contingency. Margin under the cap: **US$308.87**.

**What this budget builds:** a ground engineering model that can capture images, store them, return 433 MHz health telemetry, demonstrate solar charging and inhibits, and undergo FlatSat, integration, vacuum-lite, thermal-lite, and basic vibration checks. Bench tests come first.

**The US$2,000 does not buy a launch to orbit.**

Read the [budget change note](review/Budget_Change_2026-12-30.md) for the 2026-12-29 scope decision and why the earlier no-ceiling commercial design was set aside.

## Where to start

1. [Budget summary](procurement/Budget_Summary.md) — cap, total, and what is excluded
2. [Bill of materials](procurement/BOM.csv) — per-item price, source link, running total
3. [Engineering-model baseline](engineering/13_Hobbyist_Baseline.md) — mission, parts, mass estimate, and honest limits
4. [Build and test plan](engineering/14_Build_and_Test_Plan.md) — FlatSat, engineering model, environmental-test-lite
5. [Imaging GSD](engineering/16_Imaging_GSD.md) — Camera Module 3 and optional HQ figures
6. [Licensing](engineering/17_Licensing.md) — Part 15, Part 97, IARU, NOAA CRSRA, five-year deorbit, CDS
7. [What orbit would add](engineering/15_What_Orbit_Would_Add.md) — rideshare, FCC, NOAA
8. [Price sources](procurement/Price_Sources.md) — what was verified on 30 December 2026

## What this build is

DEGEN-1 remains a consumer-AI-assisted spacecraft experiment. The current article is a 1U engineering model:

- printed PETG frame with aluminum closeout panels, not CDS rails;
- Raspberry Pi Zero 2 W preferred, with a Pi 4 FlatSat board while the Zero 2 W is out of stock;
- Camera Module 3, with an optional HQ camera and 16 mm lens;
- two protected 18650 cells, a Waveshare solar charger, battery-temperature sensing, and hobby solar cells;
- 433 MHz RFM96W radio, RTL-SDR, and a 146/437 MHz Yagi;
- D84 magnets for minimal passive magnetic ADCS;
- RBF and radio inhibit switches;
- Korad bench supply and a 3 gallon vacuum chamber.

Images are stored on the microSD card. The radio sends health packets and small thumbnails. Full images are read from the card on the bench.

This hardware is not a qualified CubeSat, not a dispenser-ready 1U, and not authorized for orbit.

## Budget snapshot

| Item | USD |
|---|---:|
| Parts | 1,215.18 |
| Shipping estimate | 225.00 |
| Tax estimate, 8% of parts | 97.21 |
| Contingency, 10% | 153.74 |
| **Total** | **1,691.13** |
| Hard cap | 2,000.00 |
| Margin | 308.87 |

A 3D printer and a computer are outside this total. Hysteresis-rod material is unpriced. An optional HQ camera and 16 mm lens would raise the landed total to US$1,857.61. Orbital launch and licensing are outside this total and far above US$2,000. A balloon kit is an optional future step and is not in this BOM.

The Pi Zero 2 W is out of stock at the checked sellers. The Pi 4 2 GB at PiShop is the in-stock FlatSat bring-up board.

## Earlier design, preserved

The September 2026 package is still here. It described a commercial or BIRDS-derived 1U CubeSat for one year of LEO imaging, with no arbitrary budget ceiling. That work is history and audit evidence. It is not the current purchasing baseline.

- [Revision A snapshot copies](history/revision_a/README.md)
- [Project overview](Project_Overview.md)
- [Project constitution](Project_Constitution.md)
- [Milestones](MILESTONES.md)
- [Configuration log](review/Configuration_Log.md)
- Earlier engineering reports remain in [`engineering/`](engineering/01_Mission_and_Architecture.md)
- Earlier component evidence remains in [`Components/`](Components/README.md)

`SHA256SUMS.txt` was regenerated for this revision. Git remains the primary configuration record.

## Project purpose

Read the [Project Overview](Project_Overview.md) for the AI-assisted engineering experiment and the owner's [Project Constitution](Project_Constitution.md). A dated constitution amendment records the US$2,000 hardware cap and the engineering-model scope. The constitution's orbital photograph and printed-image criteria remain later success levels. This revision does not claim them.

The consumer-AI constraint is unchanged: a standard ChatGPT Plus class subscription and free/open tools where practical. AI authorship is not an engineering release. No hardware has been purchased or tested under this baseline.
