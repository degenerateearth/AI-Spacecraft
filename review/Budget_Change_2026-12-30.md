# Budget change note — 30 December 2026

Status: **OWNER BUDGET CHANGE / HOBBYIST BUILD BASELINE**

## What changed

The owner directed that DEGENERATE-1 be reworked into a realistic hobbyist spacecraft build with a hard cap of **US$2,000 total for hardware and parts**.

Revision A and the later BIRDS-derived detailed design remain in the repository as history. They assumed commercial CubeSat subsystems, a one-year LEO imaging mission, and no arbitrary spacecraft budget ceiling. That earlier flight-hardware allowance was EUR 46,500 base, and the earlier program estimate was far above US$2,000 even before launch.

This note does not delete those records. Copies of the earlier controlling cost and status files are in [`history/revision_a/`](../history/revision_a/README.md).

## Current goal

Build a 1U-class hobbyist imaging payload for **US$1,411.37**, including parts, a shipping estimate, a tax estimate, and contingency. The cap is US$2,000. The margin under the cap is US$588.63.

The payload is intended to:

1. capture recognizable Earth images;
2. store those images onboard;
3. send health telemetry, and image thumbnails when the link allows, to a small ground receiver;
4. survive bench testing and a high-altitude balloon flight as the realistic stand-in for orbit.

## What the US$2,000 does not buy

The US$2,000 cap covers flight-ready hobbyist hardware, a matching ground radio, bench test gear, and one balloon flight kit. It does **not** buy:

- helium, which is a local consumable;
- a 3D printer or a laptop, which are assumed already available;
- an orbital launch, deployer slot, or integration campaign;
- FCC space-station authorization, NOAA remote-sensing licensing, or professional regulatory support;
- vibration, thermal-vacuum, or radiation qualification.

A later orbital attempt would be a separate program. See [what launch to orbit would add](../engineering/15_What_Orbit_Would_Add.md).

## Mission scope that fits the cap

Earth imaging is kept. Orbital imaging is not claimed.

From a balloon near 25–30 km, the horizon and Earth curvature are visible, and a downward or oblique camera can return a recognizable Earth image. That is the imaging finish line for this budget. A printed orbital photograph remains the constitution's later criterion and is not treated as achieved or funded.

## Cuts from the earlier design

| Earlier item | Disposition | Why |
|---|---|---|
| ISISPACE / GomSpace / SkyFox commercial stack | Not purchased | Individual commercial units were quoted or estimated in the thousands of euros. |
| BIRDS-derived custom flight boards, AZUR space cells, Spec 55 harness | Deferred | Real engineering, but not a US$2,000 first build. Records stay in `Components/design_baseline/`. |
| One-year 450–500 km LEO operations | Deferred | Requires launch, licensing, radiation and thermal evidence the cap cannot buy. |
| Deployable UHF turnstile and three-inhibit flight access | Deferred | Needed for a dispenser flight, not for a balloon or bench article. |
| Passive magnetic ADCS | Cut from this build | Balloon and bench tests do not need orbital attitude control. Pointing is uncontrolled. |
| Six-face commercial solar panels | Replaced | Hobby cells on a printed frame are enough to demonstrate charging. |
| Orbital 437 MHz link | Replaced for this build | 915 MHz LoRa is purchasable and usable for bench and balloon tests under US Part 15 limits. It is not an orbital license. |

## Evidence rule that still applies

A listed price is a purchasing lead, not a flight qualification. Nothing in this revision has been bought, built, or tested. Prices were checked on 2026-12-30 and can change. One multimeter price could not be confirmed on the seller page and is marked `PRICE_PAGE_UNVERIFIED`.
