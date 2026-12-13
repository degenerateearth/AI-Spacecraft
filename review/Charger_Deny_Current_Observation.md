# EC-016: Charger deny and independent current observation

2026-12-13 · Paper review only. This narrows the next prototype design decision
for the civilian Degen-1 EPS. It extends [EC-014](Charge_Window_Timer_Screen.md)
and [EC-015](Charge_Ledger_Freshness.md) under CP-01–04 in
[D1-EPS-001](../Components/design_baseline/D1-EPS-001.md), R10 and EPS-004.
No setpoint, component, schematic or powered procedure is released.

## Separate three claims

1. **Permission** is the intent to allow energy into the pack. A timer output,
   charger status, or OBC report does not establish a physical interruption.
2. **Interruption** is a physical function. A second switch commanded from the
   same failed logic or bypassed by the same conductor is not redundant.
   Include reverse/feedthrough and stored energy in the circuit boundary.
3. **Observation** is a bounded, fresh, configured result at a known boundary.
   A read of zero, a clear alert, or a passing checksum does not establish that
   a result is current, traceable to the right shunt, or diagnostic of a fault.

Use signed net current at the battery boundary to assess net current into the
storage element, provided **all** current paths to it cross the measurement
boundary. This does not by itself prove the charger branch is off: for example,
in abstract units, charger +3 and simultaneous load −3 result in net zero at
the pack boundary. To verify physical deny, separately observe the charger
branch or otherwise bound the load and alternate paths. Unseen routing,
including service/umbilical paths or rail backfeed, defeats the inference.
Conversely, charger input current alone is not pack current.

## Eight discriminating paper review cases

| ID | Fault or observation | Required response / closure evidence |
| --- | --- | --- |
| D01 | Control rail absent or dipping, nominal charger source survives | The interruption path defaults to deny without depending on OBC, I²C, or an input that becomes undefined in brownout. Establish deny for every rail order; if current observation is unavailable, label it unknown rather than off. |
| D02 | Timer active while a fault or reset asserts, then clears | Drop the physical permit; show that neither a timer tail nor a recovered flag can reopen it without a new committed debit and local rearm. Verify bounded actual current tail separately from logic timing. |
| D03 | Primary interruption stuck conducting or bypassed through a body diode/alternate feed | Command and measured result are distinct. A second interruption or independently bounded charge exposure must withstand the named fault; logging or sampling alone does not limit this exposure. |
| D04 | One or both sense wires open, shorted together, or swapped; shunt bypassed | Plausible near-zero, wrong sign, or saturation cannot be accepted merely because a conversion completed. Trace connector/shunt fault coverage, including a reference external to the observer for proof; otherwise treat the relevant single fault as unobservable. |
| D05 | Observer brownout, I²C stuck, stale reading, or configuration cleared | Invalidate prior observations; only count a fresh result from a verified configuration. The physical deny path remains independent of reporting resolution, retries and availability. |
| D06 | Charger branch remains active under a concurrent discharge load | Do not accept cancellation at the pack shunt as proof of an open charge path. Trace the current balance and verify independent branch evidence, including reverse paths. |
| D07 | Positive pulse ends before digital update, or samples average it away | Define worst-case detector/filter/observation latency before claiming charge bounded; independently establish off-current limit and residual charge rather than use a typical alert number. |
| D08 | One shared rail, harness failure or ground/reference error affects both cutoff and observation, or the freshness anchor | Draw the common fault boundary. Acceptance requires proof one fault cannot both leave current on and suppress the evidence or unlock rearm; otherwise reject the topology or establish an independent bound. |

For a claimed off-current observation, the allowed off-current magnitude must
exceed worst-case measurement uncertainty by enough to discriminate it. A
paper criterion for valid measurements is to verify that
`|I_measured| + U_total <= I_off_limit`; each quantity needs a justified bound.
Include shunt tolerance and thermal drift, offset, noise, layout/return errors
and reference calibration. Treat saturation, stale, disconnected or untrusted
observations as **unknown**, not a pass. No threshold or delays are specified;
pack exposure and timing bounds remain prerequisites.

## Example observer: TI INA228AIDGSR, diagnostic study only

The [exact TI DGS 10-pin order code](https://www.ti.com/product/INA228/part-details/INA228AIDGSR)
and [TI SLYS021A, Rev A, May 2022](https://www.ti.com/lit/ds/symlink/ina228.pdf)
support bidirectional shunt sensing, programmable ±40.96 or ±163.84 mV
differential ranges, −0.3 to +85 V common-mode input, and a **2.7 to 5.5 V**
supply. The input common-mode rating does not make a 6 V rail a valid supply.
The conversion engine (§7.3.4) retains old results until a new completed
conversion and averages if configured; a usable sample must be correlated with
its conversion and known configuration, not just a successful I²C read.
The configuration register's reset commands (§7.6.1.1) reset defaults or
clear accumulation; triggered mode does not provide valid accumulated energy
or charge (§7.3.4). The chip's counter is not the durable ledger frontier.
The cited datasheet does not establish propagation, disconnect detection,
or measurement integrity for the proposed harness and shunt. The part could
inform telemetry/diagnostic work; it is not the sole physical cutoff and does
not demonstrate independence. A lower-cost readout or bench-only external
meter can be compared when the boundary and required uncertainty are known;
neither substitutes for the future onboard deny function.

- TI source fetched and parsed on 2026-12-13 (48 pages), SHA-256
  `6dd06c522c1ea8847ca6c7486b35fc59fc9571a7129f4f3b26e15bdd453abaf9`.
- [Mouser U.S.](https://www.mouser.com/en/ProductDetail/Texas-Instruments/INA228AIDGSR?qs=pUKx8fyJudB2qGvt%252BmXPAg%3D%3D)
  listed $5.35 USD in cut tape at 1 on 2026-12-13. Stock not confirmed.
  [DigiKey U.S.](https://www.digikey.com/en/products/detail/texas-instruments/INA228AIDGSR/13691042)
  lists a cut-tape number; unreliable cached arrival dates are not live stock.
  No supplier contacted. Price excludes shunt, circuitry, PCB or DGS adapter,
  assembly/inspection, shipping and tax. No cost line is rebased.

Next: draw only provisional current boundaries from the existing EPS net
inventory and identify each feed/return and its failure domain. Compare an
observer that's diagnostic only against one that participates in independent
inhibition; do not select a full topology without actual pack and switch
bounds. Keep RF, flight and physical verification out of this checkpoint.
