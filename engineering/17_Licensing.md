# D1-EM-005 — Licensing and authorization register

Revision EM | 2026-12-30  
Status: **PLANNING REGISTER / NO AUTHORIZATION OBTAINED**

This is not a legal opinion. The legal operator is still undefined (open issue O27).

The current article is a ground engineering model. No orbit is claimed.

## Bench radio — FCC Part 15 only

Indoor and bench 433 MHz work with the RFM96W is planned under FCC Part 15 unlicensed rules.

- Part 15 operation is unlicensed and must accept interference.
- Keep power, antenna, and duty cycle inside the current Part 15 limits for the as-built settings.
- Confirm those limits before transmitting.
- Part 15 does not authorize an orbital downlink.

## Amateur orbital downlink — Part 97 and IARU

If a later spacecraft uses an amateur 435–438 MHz downlink:

- a Part 97 amateur license and control operator are required;
- the station must identify as required by Part 97;
- IARU amateur-satellite frequency coordination is required before launch;
- IARU coordination is not a substitute for the national FCC filing.

The 433 MHz engineering-model radio is a hardware stand-in for that band. It is not an authorization.

Part 5 experimental or Part 25 commercial paths remain alternatives for a later mission, as recorded in the historical [Revision A compliance plan](08_US_Compliance.md). Do not choose Part 97 only because the hardware is inexpensive.

## Earth imaging — NOAA CRSRA

NOAA commercial remote sensing licensing covers private **space-based** remote sensing. A later orbital imager generally needs a NOAA CRSRA determination or license under 15 CFR Part 960. Bench imaging does not.

## Debris — FCC five-year deorbit rule

A later orbital mission must show disposal as soon as practicable and within the applicable five-year post-mission requirement. The current engineering model has no orbit and no decay analysis.

## Launch — Cal Poly CDS

A later 1U launch is controlled by the CubeSat Design Specification and the deployer ICD: rails, mass, inhibits, batteries, venting, and test levels. The printed engineering-model frame is not CDS hardware. Commercial CDS frames checked on 2026-12-30 were Aphelion at US$950 and Blackwing Sparrow at US$1,000–1,500, which do not fit this cap with the current BOM.

## Optional future balloon note

A balloon flight is not in the current BOM. If it is revived, 14 CFR 101.1 is the applicability rule. Part 101 applies to an unmanned free balloon that carries a single payload package weighing more than **4 lb** and having more than 3 oz per square inch on any surface, or any package over 6 lb. A 1U face is about 15.5 in², so a 4 lb 1U package is already above the density threshold. The safe planning line is a package of 4 lb (1.81 kg) or less, with the as-built mass recorded. This note is not an FAA determination.

## Current status

| Item | Status |
|---|---|
| Part 15 bench check | Not yet performed |
| Part 97 license | Not obtained |
| IARU coordination | Not started |
| NOAA CRSRA | Not started |
| FCC five-year deorbit showing | Not started; no orbit selected |
| CDS / deployer ICD | Not started; printed frame is not CDS hardware |
