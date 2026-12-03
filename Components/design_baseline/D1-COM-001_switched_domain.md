# D1-COM-PWR-003 — Switched-domain load and back-power inventory

2026-12-03 · **Design evidence screening. Not a released circuit or a rail-decay result.**

## What is on the rail today

The [logical carrier netlist](D1-COM-001_isolation_netlist.json) identifies
direct `+3V3_RF` parts/pins: U1.15 and U2.15 (translator supplies), C2.1 and
C4.1 (bypass); it also connects R6.2 (chip-select pull-up) and R11.1
(bleeder). The [pin map](D1-COM-001_pinmap.json) and
[radio switch definition](D1-COM-001_isolation.md) cover the module
and upstream supply switch separately. This netlist is a proposed subcircuit,
not the entire assembled rail.

| Element/path | Evidence or present design | What is not established |
| --- | --- | --- |
| C2, C4 | Exact KEMET C0603C104K5RACTU: 100 nF each, ±10% at stated 1 kHz/1 Vrms conditions; 200 nF nominal together, 180–220 nF from initial tolerance alone | In-circuit upper bound across bias, temperature, aging and other rail capacitance; the source's temperature coefficient is referenced to zero DC bias |
| U1, U2 | TI SN74AXC4T774PWR, VCCB on the switched rail, eight signal paths to the radio domain; SCES898C documents Ioff at zero on the relevant supply and high-impedance outputs below 100 mV on either supply | No guaranteed total positive injection for ramp/decay at intermediate supply and mixed digital states; supply current and line leakage at their stated conditions are not additive worst-case rail bounds |
| Ebyte module | Exact product E22-400M22S, not E220-400M22S. Vendor page identifies the module, not a bounded switched-rail load model | Effective internal rail capacitance, rail injection and dynamic start-up demand are not supplied by the sources examined here; archived Chinese manual URL returned HTML rather than a PDF in this pass |
| TPS2553DRVR-1 | Selected latch-off/non-QOD switch. TI Rev G's fall time uses CL = 1 µF and RL = 100 Ω. Reverse leakage is measured with OUT above IN, not with the live source injecting into a disabled output | No applicable upper bound on positive disabled-output injection from the live bus in the specified circuit; no on-rail bulk output capacitor may be inferred from the timing fixture |
| R6, R11 | R6 pulls radio chip select toward the switched rail; R11 is the proposed permanent 470 Ω bleeder, documented separately | R6-connected I/O states can source or sink depending on power sequence; the bleeder does not make an upstream short safe |
| RF/test/interconnect and bulk | Review the RF network, any rails across measurement/debug fixtures, assembled PCB behavior, and the switch output capacitor selection separately | No verified final injection/capacitance or board parasitic capacitance budget; inspect the integrated schematic, including return-path assumptions |

TI Rev G §9.2.1.2.4 recommends **input** bypass and application-specific
output capacitance, with added output capacitance for substantial transient
current. The recommendation does not size the radio carrier. Model the
chosen load and establish regulator/switch turn-on and current-limit
compatibility before choosing it.

## New candidate, not a substitution

The October 2026 TI revision adds quick-output-discharge variants. The exact
**TPS25530DRVR-1** is listed as active/production in its package table. Rev G
§8.3.7 documents the conditions for the output discharge path; §6.5 gives
33 Ω **typical** at VIN = 3.3 V (see also Figure 6-19), not a worst-case
maximum across voltage/temperature and source loss. Do not transfer QOD
to TPS2553DRVR-1 or use nominal QOD resistance for a guaranteed timeout.
The alternate is worth evaluating for recirculating current and fault/isolation
behavior. It does not by itself close the total-capacitance or injection inputs,
does not override the preceding fixed-part selection, and is not a claim
of compatibility, qualified use or availability from stock.

## Close or bound next

1. Release a full domain netlist and account for every energy storage and
   cross-domain injection path. Specify any output bulk part and tolerance.
2. Set controlled safe output states at both ends of the translators and
   separately verify independent hardware inhibition. Do not treat high
   impedance as proof the downstream rail is discharged.
3. Use documented worst-case envelopes over the full decay window, or label
   a characterization need if no suitable bounds or architecture alternative
   exists. If a bound cannot be justified, leave the numeric input null
   in [the screening inputs](D1-COM-001_discharge_inputs.json).
4. Verify power-off/reset/enable sequences and budget boot/inrush and the
   bleeder's steady current separately. No such hardware verification has occurred.

## Source custody

Manufacturer URLs retrieved 2026-12-03. PDFs are not redistributed. These
revisions/hashes are supplemental and do not replace earlier archive hashes.

- [KEMET exact part sheet](https://search.kemet.com/component-documentation/download/specsheet/C0603C104K5RACTU),
  generated 2026-12-03, p. 1, SHA-256
  `771274eb99a8cb6855bd0d6ae14e008cff1c781a7c8ee2364eccca503e79f03c`.
- [TI SCES898C](https://www.ti.com/lit/ds/symlink/sn74axc4t774.pdf),
  May 2022 technical revision as retrieved, feature table, electrical characteristics
  and §8.4.1, SHA-256 `d2dffb7067c38d8602b5f66acd639269564b1abae4e9e4794f022cef620cb430`.
- [TI SLVS841G](https://www.ti.com/lit/ds/symlink/tps2553-1.pdf),
  October 2026, electrical characteristics, §8.3.7, §9.2.1.2.4 and
  package addendum, SHA-256 `b6a2d18ce02fb21eafcc7e1f1d8c4d69074cac38fad44d496682f3393f26445e`.
- [Ebyte exact product](https://www.cdebyte.com/products/E22-400M22S/1).
  No radio-module electrical property is inferred from the related E220 family.
