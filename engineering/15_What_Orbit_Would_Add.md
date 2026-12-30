# D1-HOB-003 — What launch to orbit would add

Revision H | 2026-12-30  
Status: **OUT OF SCOPE FOR THE US$2,000 CAP**

The US$2,000 cap covers flight-ready hobbyist hardware. It does not buy a launch to orbit.

A later orbital attempt would be a different program. The hobbyist payload in this revision is not ready for that program. It would need a new structure, power, radio, inhibit, thermal, and licensing baseline before anyone should buy a launch.

## Launch cost

SpaceX publishes a rideshare entry price of **US$350,000 for 50 kg to sun-synchronous orbit**, with additional mass at **US$7,000/kg**. Source: https://new.spacex.com/rideshare, as cited in current 2026 launch summaries. SpaceX does not sell a single 1U slot on that page.

A 1U therefore flies through an integrator that buys dispenser capacity and resells a slot. Public secondary summaries in 2026 quote 1U integrator slots in the tens of thousands of dollars. Those figures are **not verified quotes**. No integrator offer has been requested. The earlier project allowance of EUR 40,000–120,000 for launch and integration remains a historical estimate, not a current price.

Even the lowest public rideshare arithmetic is more than ten times the entire hobbyist hardware cap.

## Licensing and authorization

Orbit adds legal work that a bench or balloon test does not.

| Topic | Why it appears for orbit | Current status |
|---|---|---|
| FCC radio authorization | A space station needs a US authorization path. Common CubeSat paths are Part 97 amateur, Part 5 experimental, or Part 25. Part 97 requires a licensed control operator, amateur eligibility, IARU coordination, and a pre-launch FCC filing. 915 MHz LoRa as used on the bench is not an orbital amateur allocation. | Not started |
| NOAA remote sensing | A US private spacecraft that images Earth generally needs a NOAA CRSRA determination or license under 15 CFR Part 960. | Not started |
| ITU filing | Space stations are coordinated through the responsible administration. | Not started |
| Debris and disposal | Orbital lifetime, trackability, and end-of-life disposal have to be shown for the chosen orbit. | Not started |
| Launch-provider safety | The deployer ICD controls mass, switches, batteries, and test levels. | Not started |

FAA Part 101 balloon rules are a separate, nearer question for the hobbyist test flight. They are not a substitute for orbital licensing.

## Hardware and test gaps

The hobbyist build uses a printed frame, hobby cells, a consumer camera, and an unlicensed-band LoRa module. An orbital attempt would still need, at minimum:

- a dispenser-compatible structure and inhibit scheme;
- a radio and antenna legal for the chosen service;
- battery and solar design with launch-provider evidence;
- vibration and thermal-vacuum testing to the integrator's levels;
- flight software that can survive reset, low power, and lost contact.

None of that is funded by the US$2,000 cap.

## Honest boundary

The current project can try to photograph Earth from a balloon and bring the images home. It cannot honestly describe the US$2,000 build as a launch-ready satellite.
