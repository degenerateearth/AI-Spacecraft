# D1-EM-002 — Build and test plan

Revision EM | 2026-12-30  
Status: **PLAN ONLY / NO TEST PERFORMED**

This plan builds a 1U engineering model. It does not qualify hardware for launch, and it does not claim orbit.

Sequence: **FlatSat → engineering model → environmental-test-lite**.

Rough parts cost by phase, from the generator tags in `procurement/budget_totals.json`:

| Phase | Parts USD | What the money buys |
|---|---:|---|
| FlatSat | 703.95 | Computers, camera, radios, power boards, sensors, spares, local ground radio, RTL-SDR, and most bench gear |
| Engineering model | 375.33 | Printed frame, aluminum, solar cells, magnets, inhibit switches, 433 MHz springs, and the Yagi |
| Environmental-test-lite | 135.90 | 3 gallon vacuum chamber and pump |
| Controlling parts | 1,215.18 | Sum of the three phases |
| Landed controlling total | 1,691.13 | Parts plus shipping estimate, tax estimate, and contingency |

These phase figures are parts only. Shipping, tax, and contingency sit on the landed total.

## Phase 1 — FlatSat

1. Recheck every BOM price and stock flag. Buy only if the landed total stays at or under US$2,000.
2. If the Pi Zero 2 W is still out of stock, buy the Pi 4 2 GB and use it for FlatSat bring-up. Keep the Zero 2 W as the preferred 1U computer when a checked seller restocks.
3. Build a breadboard version: computer, camera, radio, sensors, charger, DS18B20, and one cell. Confirm boot, image capture, and 433 MHz packets.
4. Use the Korad KA3005D to emulate battery input near 3.7 V and solar input inside 6–24 V, with a current limit. Confirm the USB-C Pi supply is used only for USB loads and the Pinecil.
5. Confirm the DS18B20 reading and that firmware refuses to charge at or below the cold-charge threshold.
6. Lock Camera Module 3 focus at infinity and capture a distant outdoor scene.

| ID | Test | Pass condition |
|---|---|---|
| F1 | Visual inspection and continuity | No reversed battery leads; no short from 5 V to ground |
| F2 | Bench-supply emulation | Korad holds a current-limited 3.7 V battery stand-in and a 6–24 V solar stand-in |
| F3 | Charger and 5 V rail | Battery charges from the emulated solar input; 5 V rail stays in range under camera and radio load |
| F4 | Cold-charge inhibit | Charging stops when the pack sensor is at or below the chosen threshold |
| F5 | Camera | Still image saved; infinity focus locked |
| F6 | Sensors | IMU, pressure, GPS, current, and battery temperature update and are logged |
| F7 | Radio | Ground receiver logs health packets; record packet loss. RTL-SDR can receive the local 433 MHz signal |
| F8 | Image path | A stored image is copied off the card and opened on the ground computer |

## Phase 2 — Engineering model

1. Print the frame, decks, and camera bracket in PETG. Cut aluminum closeout panels. Do not treat the printed frame as CDS rail hardware.
2. Install the D84 magnets. Leave hysteresis rods uninstalled until a priced source exists.
3. Wire the solar strings as 2S2P per face, with a blocking diode on each face. Measure open-circuit voltage before connecting the charger.
4. Install the parallel cell pack, DS18B20, RBF/battery inhibit, and radio inhibit.
5. Move the electronics into the frame. Strain-relieve the camera cable and antenna. Keep the camera aperture clear.
6. Weigh the as-built model and record the mass.

| ID | Test | Pass condition |
|---|---|---|
| E1 | Inhibit switches | Battery/RBF switch removes pack power; radio inhibit prevents TX |
| E2 | Solar faces | Each face produces voltage in sun; shaded faces do not drag the bus down through a missing diode |
| E3 | Integrated functions | F3–F8 still pass after integration |
| E4 | Magnetic hardware | Magnets are installed on the planned axis; dipole direction is recorded |
| E5 | Ground survey | RTL-SDR and Yagi receive a known local or satellite 70 cm signal if one is available; otherwise record a local RFM96W receive check |
| E6 | Mass | As-built mass is recorded |

## Phase 3 — Environmental-test-lite

These checks are hobby environmental screens. They are not launch-provider qualification.

| ID | Test | Approach | Pass condition |
|---|---|---|---|
| V1 | Vacuum-lite | Place the unpowered or instrumented model in the 3 gallon chamber. Pump toward the chamber's listed 5 Pa ultimate vacuum. Watch the chamber gauge, not the BMP280 | No visible damage; camera and radio still work after return to air |
| V2 | Thermal-lite | Use a household freezer and a warm indoor soak if those appliances are already available. They are not in the BOM. Log battery temperature. Do not charge below the cold-charge threshold | Model boots after each soak; no charge while cold |
| V3 | Basic vibration | Inspect fasteners, then apply a recorded tap and transport-like shake on a padded bench. No shaker table is purchased | No loose hardware; F3 and F7 still pass |

Record date, hardware revision, software revision, and raw logs. A pass without those records is not a closed test.

## Radio rules for this phase

Bench and indoor 433 MHz work is planned under FCC Part 15 only, with the module kept at or below its legal power and with a compliant antenna. Part 15 operation is unlicensed and must accept interference. Confirm the current Part 15 limits, including power and duty cycle, before transmitting.

Any later amateur orbital downlink needs a Part 97 license, station identification, and IARU coordination. That path is not authorized by this plan. See [17_Licensing.md](17_Licensing.md).

## Optional future balloon step

A high-altitude balloon flight is not part of this BOM. If it is revived later, keep the payload package at or under **4 lb (1.81 kg)** unless a Part 101 determination says otherwise. Under 14 CFR 101.1(a)(4), Part 101 applies to a single payload package that weighs more than 4 lb and has more than 3 oz per square inch on its smallest surface, or any package over 6 lb. A 1U face is about 15.5 in², so a 4 lb 1U package is already above 3 oz/in². Helium remains a local quote. This note is not an FAA determination.

## What this plan does not do

It does not qualify the model for a dispenser, facility TVAC, radiation, or a one-year orbital life. Those tests belong to a later orbital program.
