# D1-EM-003 — What launch to orbit would add

Revision EM | 2026-12-30  
Status: **OUT OF SCOPE FOR THE US$2,000 CAP**

The US$2,000 cap covers engineering-model hardware. It does not buy a launch to orbit. This engineering model is not launch-qualified, and no orbit is claimed.

A later orbital attempt would be a different program. It would need a CDS-class structure, flight power and radio evidence, deployer inhibits, thermal and debris analysis, and licensing before anyone should buy a launch.

## Launch cost

SpaceX publishes a rideshare entry price of **US$350,000 for 50 kg to sun-synchronous orbit**, with additional mass at **US$7,000/kg**. Source: https://new.spacex.com/rideshare, as cited in current 2026 launch summaries. SpaceX does not sell a single 1U slot on that page.

A 1U therefore flies through an integrator that buys dispenser capacity and resells a slot. Public secondary summaries in 2026 quote 1U integrator slots in the tens of thousands of dollars. Those figures are **not verified quotes**. No integrator offer has been requested. The earlier project allowance of EUR 40,000–120,000 for launch and integration remains a historical estimate, not a current price.

Even the lowest public rideshare arithmetic is more than ten times the entire hardware cap.

## Licensing and authorization

Orbit adds legal work that a bench engineering model does not. The active licensing register is [17_Licensing.md](17_Licensing.md).

| Topic | Why it appears for orbit | Current status |
|---|---|---|
| FCC radio authorization | A space station needs a US authorization path. The planned amateur path is Part 97, with a licensed control operator, IARU coordination, and a pre-launch filing. Bench 433 MHz work is Part 15 only. | Not started |
| NOAA remote sensing | A US private spacecraft that images Earth generally needs a NOAA CRSRA determination or license. | Not started |
| ITU filing | Space stations are coordinated through the responsible administration. | Not started |
| Debris and disposal | The FCC five-year post-mission deorbit rule applies to the chosen orbit. | Not started |
| Launch-provider safety | Cal Poly CDS and the deployer ICD control mass, rails, switches, batteries, and test levels. | Not started |

## Hardware and test gaps

The engineering model uses a printed frame, hobby cells, a consumer camera, and a 433 MHz breakout. An orbital attempt would still need, at minimum:

- a CDS-compatible structure and inhibit scheme;
- a radio and antenna accepted for the chosen service;
- battery and solar design with launch-provider evidence;
- vibration and thermal-vacuum testing to the integrator's levels;
- flight software that can survive reset, low power, and lost contact.

None of that is funded by the US$2,000 cap. Revision A put external test campaigns at EUR 15,000–75,000, which remains a historical estimate.

## Honest boundary

The current project can build and test a 1U engineering model on the ground. It cannot honestly describe the US$2,000 build as a launch-ready satellite.
