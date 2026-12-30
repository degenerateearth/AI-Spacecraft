# D1-HOB-002 — Build and test plan

Revision H | 2026-12-30  
Status: **PLAN ONLY / NO TEST PERFORMED**

This plan replaces orbital qualification as the next physical step. It does not claim that a balloon flight equals a launch.

## Build sequence

1. Recheck every BOM price and stock flag. Buy only if the landed total stays at or under US$2,000.
2. Print the frame, decks, and camera bracket in PETG. Cut aluminum closeout panels. Do not treat the printed frame as a flight structure for a dispenser.
3. Build a breadboard version first: Pi, camera, radio, sensors, charger, and one cell. Confirm boot, image capture, and LoRa packets.
4. Wire the solar strings as 2S2P per face, with a blocking diode on each face. Measure open-circuit voltage before connecting the charger. Stay inside the 6–24 V input.
5. Install the parallel cell pack. Confirm polarity, charger cutoff, and that the 5 V rail stays in range while the radio transmits.
6. Move the electronics into the frame. Strain-relieve the camera cable and antenna pigtail. Keep the camera aperture clear.
7. Build the ground receiver and confirm two-way packet exchange at short range before any outdoor test.

## Bench tests

| ID | Test | Pass condition |
|---|---|---|
| B1 | Visual inspection and continuity | No reversed battery leads; no short from 5 V to ground |
| B2 | Charger and 5 V rail | Battery charges from USB-C; 5 V rail stays within the Pi input range under camera and radio load |
| B3 | Solar input | Each face produces voltage in sun; charger reports charging; shaded faces do not drag the bus down through a missing diode |
| B4 | Camera | Still image saved to the card; infinity or distant focus checked outdoors |
| B5 | Sensors | IMU, pressure, GPS, and current readings update and are logged with timestamps |
| B6 | Radio | Ground receiver logs health packets at increasing distance; record packet loss |
| B7 | Endurance | Four-hour battery run with the planned camera and radio duty cycle; record start and end voltage |
| B8 | Image path | A stored image is copied off the card and opened on the ground computer |

Record date, hardware revision, software revision, and raw logs. A pass without those records is not a closed test.

## Ground radio test

After bench tests, repeat B6 outdoors with line of sight. Start at tens of metres, then extend only while packets remain reliable. This is a functional check, not an orbital link budget.

US 915 MHz LoRa operation for this hobbyist baseline is planned under FCC Part 15 unlicensed rules, with the module kept at or below its legal power and with a compliant antenna. Confirm the current Part 15 limits before transmitting. This plan is not a legal opinion.

## High-altitude balloon test

The balloon is the realistic stand-in for a spaceflight imaging attempt. It is not orbit.

1. Keep the recovered payload package at or under 6 lb if the flight is intended to stay inside the common Part 101 exemption. Confirm the as-built mass. 14 CFR 101.1 is the applicability rule; this plan is not an FAA determination.
2. Use the purchased balloon kit only with a helium source sized for the kit. The 600 g option lists 69 cubic feet of helium, which is not in the BOM.
3. Fly only in suitable weather, with a recovery plan, landowner permission, and any required notice. If the flight is not exempt, follow 14 CFR Part 101 Subpart D, including FAA notice.
4. Log pressure altitude, temperature, battery voltage, GPS where it remains valid, and camera frames through ascent, burst, and descent.
5. Recover the payload. Reconstruct at least one recognizable Earth or horizon image from the card. Compare it with the radio log.

A failed recovery is a test failure even if some packets were received.

## What this plan does not do

It does not qualify the payload for a dispenser, vacuum, radiation, or a one-year orbital life. Those tests belong to a later orbital program.
