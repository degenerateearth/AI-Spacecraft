# D1-COM-PWR-002 — switched radio supply discharge

Revision A · 2026-09-20 · PROPOSED CIRCUIT / COMPONENT SCREENING

The current TPS2553DRVR-1 switch and eight-channel translator circuit leave
radio-rail discharge unresolved. Add exact Yageo RC0603FR-07470RL, R11,
between +3V3_RF and GND_SYS on the carrier. This is a permanent resistor,
not a switched discharge IC; it adds current whenever RF power is enabled.
No assumption about the unpowered radio's internal resistance is required
for this added path. It cannot defeat a failed-short upstream switch.

## Evidence and correction of possible inference

TI SLVS841F p7 specifies output fall time with CL=1 uF and RL=100 ohm.
Those conditions are not the spacecraft circuit. The table's reverse leakage
is tested with OUT=6.5 V, IN=0 V at 25 C; that is not disabled forward leakage
into a radio powered from a live 3.3 V source. The input off-current test at
IN=6.5 V is also not a characterized forward output-leakage envelope over
our full voltage/temperature range. Do not assign 1 uA to that missing property.
The manufacturer's reverse-voltage protection has finite detection delay;
it is not instantaneous isolation from every back-power path.

TI SCES898C specifies translator isolation below 100 mV. Its Ioff limits are
conditioned at zero on the relevant supply; extending those limits across
the entire decay curve would be an assumption, not a documented guarantee.

## Resistor definition

Yageo exact part sheet: 470 ohm, 1%, +/-100 ppm/C, 0.1 W at 70 C,
-55 to +155 C rating; 1.6 +/-0.1 by 0.8 +/-0.1 by 0.45 +/-0.1 mm.
No exact resistor mass, current price or flight qualification is claimed.
Manufacturer evidence and hashes reside in the isolation source manifest.

The screening interval -40 to +125 C is a project choice for checking the
resistor alongside the translator. It is not a predicted spacecraft temperature
or authorization to run the Ebyte module above its operating range. Account
for both initial tolerance and TCR multiplicatively; reference is 25 C.
This screen excludes long-term/radiation drift and does not establish thermal
acceptance. Obtain the resistor derating/board conditions before release.

## Reproducible calculation

Run `python Components/design_baseline/screen_radio_discharge.py` from the
repository root. Inputs and results are adjacent JSON files. At the required
3.6 V rail ceiling, the screen computes Rmin=460.647 ohm and
Rmax=479.447 ohm, maximum on-current approximately 7.82 mA and dissipation
28.13 mW. At nominal 3.3 V/470 ohm the added load is 7.02 mA / 23.17 mW.
These are resistor-only arithmetic, not spacecraft power-budget closure.

For a guaranteed DC rail below 0.1 V, total positive injection into the
unpowered rail must be strictly below 0.1/Rmax, approximately 208.57 uA,
before adding any margin or aging allowance. This is an acceptance requirement,
not an asserted leakage result. Do not substitute a generic injection current.

Under an established constant worst-case injection I and capacitance C,
V(t)=I*R+(V0-I*R)*exp(-t/(R*C)); this equation is usable only after its
input envelope is justified. If I*R reaches the threshold, no finite discharge
time is guaranteed. No time is calculated here because total capacitance and
the current envelope are unknown. A source may also inject more current in
the intermediate-voltage region than at zero, which must be covered.

## Release checks

Inventory capacitance and every path to the switched rail: EPS switch, eight
translator B ports and VCCB pins, radio/module, RF structures and any test or
monitor circuits. Derive/bound injection over the full rail decay, both supply
orders and failures. Check R11 body temperature and derating on the actual PCB,
and account for its load in current-limit/inrush and operating budgets. Define
OE sequencing and timeouts only after those bounds exist. Bench verification
later must measure rail decay and residual voltage with worst-case digital
states; no such test has occurred. Phase 1 and circuit release remain open.

Follow-up: [switched-domain inventory and supplier revision review](D1-COM-001_switched_domain.md)
identifies the directly connected parts, remaining envelope gaps, and an
unselected QOD switch variant. The decay screen remains open.
