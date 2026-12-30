# Budget change note — 30 December 2026

Status: **OWNER SCOPE DECISION / 1U ENGINEERING-MODEL BASELINE**

## Scope decision

On **2026-12-29**, Trace Stanley chose to change the US$2,000 build from a high-altitude-balloon payload to a **minimal orbit-representative 1U CubeSat engineering model**. The model is not launch-qualified. No orbit is claimed.

The balloon kit, helium, and balloon flight are dropped from the controlling BOM. A balloon flight can be mentioned only as an optional future step. It does not fit alongside the engineering-model test gear under the cap.

This note records that decision. It replaces the earlier hobbyist-balloon purchasing baseline issued on this branch.

## What changed

The owner had already directed that DEGENERATE-1 be reworked into a realistic build with a hard cap of **US$2,000 total for hardware and parts**.

Revision A and the later BIRDS-derived detailed design remain in the repository as history. They assumed commercial CubeSat subsystems, a one-year LEO imaging mission, and no arbitrary spacecraft budget ceiling. That earlier flight-hardware allowance was EUR 46,500 base, and the earlier program estimate was far above US$2,000 even before launch.

This note does not delete those records. Copies of the earlier controlling cost and status files are in [`history/revision_a/`](../history/revision_a/README.md).

## Current goal

Build a 1U engineering model for **US$1,691.13**, including parts, a shipping estimate, a tax estimate, and contingency. The cap is US$2,000. The margin under the cap is US$308.87.

The engineering model is intended to:

1. capture recognizable Earth-like images on the bench and outdoors;
2. store those images onboard;
3. send health telemetry, and image thumbnails when the link allows, over a 433 MHz local link;
4. demonstrate passive magnetic ADCS hardware, inhibit switches, solar charging, and battery-temperature charge inhibit;
5. survive FlatSat, integrated engineering-model, vacuum-lite, thermal-lite, and basic vibration checks.

It is not a flight spacecraft. Launch, CDS rails, facility qualification, and orbital operations remain later work.

## What the US$2,000 does not buy

The US$2,000 cap covers engineering-model hardware, a ground station, and environmental-lite test gear. It does **not** buy:

- a commercial CDS 1U frame (Aphelion US$950; Blackwing Sparrow US$1,000–1,500);
- hysteresis-rod material, which remains unpriced;
- a 3D printer or a laptop, which are assumed already available;
- an orbital launch, deployer slot, or integration campaign;
- FCC space-station authorization, NOAA remote-sensing licensing, or professional regulatory support;
- facility vibration, thermal-vacuum, or radiation qualification;
- a balloon kit and helium, which are an optional future step outside this BOM.

A later orbital attempt would be a separate program. See [what launch to orbit would add](../engineering/15_What_Orbit_Would_Add.md) and [licensing](../engineering/17_Licensing.md).

## Mission scope that fits the cap

Earth imaging is kept as an engineering-model demonstration. Orbital imaging is not claimed.

Ground sample distance figures for Camera Module 3 and the optional HQ camera are in [16_Imaging_GSD.md](../engineering/16_Imaging_GSD.md). A printed orbital photograph remains the constitution's later criterion and is not treated as achieved or funded.

## Cuts and restorations from the earlier designs

| Earlier item | Disposition | Why |
|---|---|---|
| ISISPACE / GomSpace / SkyFox commercial stack | Not purchased | Individual commercial units were quoted or estimated in the thousands of euros. |
| BIRDS-derived custom flight boards, AZUR space cells, Spec 55 harness | Deferred | Real engineering, but not a US$2,000 first build. Records stay in `Components/design_baseline/`. |
| One-year 450–500 km LEO operations | Deferred | Requires launch, licensing, radiation and thermal evidence the cap cannot buy. |
| Deployable UHF turnstile | Deferred | Needed for a later flight antenna. The engineering model uses 433 MHz spring antennas. |
| Three-inhibit flight access | Replaced by engineering-model inhibits | Two slide switches provide RBF and radio inhibit. They are not CDS deployment switches. |
| Passive magnetic ADCS | Restored in minimal form | Two D84 magnets are priced. Hysteresis rods stay unpriced until a retail source is found. |
| Six-face commercial solar panels | Replaced | Hobby cells on a printed frame are enough to demonstrate charging. |
| 915 MHz Part 15 balloon radio | Replaced | 433 MHz RFM96W is the orbit-representative local link. Bench TX stays Part 15 until Part 97 applies. |
| High-altitude balloon kit | Dropped from the BOM | Optional future step; does not fit with the test gear under the cap. |

## Relationship to `degen-1/engineering-completion`

Branch `degen-1/engineering-completion` holds 43 unmerged commits from 2026-12-02 to 2026-12-27. It has no pull request. That work moved toward desk and educational builds: starter kit, tabletop and phone photo benches, passive frame mockups, offline image-to-print software, and MySat Basic. It says it is not a spacecraft build release.

PR #1 does not merge that branch and does not treat it as superseded. The December desk-build and software work remains **pending**. Some of it can later inform FlatSat bring-up, especially camera capture and image archive scripts, after a separate review. It is not the current purchasing baseline.

## Evidence rule that still applies

A listed price is a purchasing lead, not a flight qualification. Nothing in this revision has been bought, built, or tested. Prices were checked on 2026-12-30 and can change. Out-of-stock, backordered, range, optional, and unpriced items are marked in the BOM and price-source register.
