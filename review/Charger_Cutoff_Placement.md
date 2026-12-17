# EC-020 — Compare charger cutoff locations with their observation boundaries

2026-12-17 · Documented engineering screen only. No new wiring, setpoint,
candidate admission or powered procedure. Extends [EC-017](EPS_Current_Boundary_Review.md)
and [EC-019](Service_Port_Return_Backfeed_Review.md) for CP-01–04, R10 and EPS-004.

## What the exact charger actually reports

[TI BQ25172DSGR, SLUSDY5, June 2022](https://www.ti.com/lit/ds/symlink/bq25172.pdf)
§7.3.2.2 distinguishes faults that suspend the internal timer from a
stop/restart that resets it. §7.3.2.3 says an intentionally pulled-down TS
disables the charger, but once released TS is duty-cycle dependent and
reenablement acts like an input-supply toggle. Do not count any of these
events as a new durable debit or the TS input as an independent series
interruption. Preserve the thermistor function.

Table 7-3 gives the same STAT indication for charge complete, Sleep and
disabled. The open-drain pin is not a quantitative current sensor, and
an unpowered device/pull-up state must not be interpreted as a valid
measurement. §6.5's OUT quiescent current at OUT=4.2 V is measured
with charge disabled and IN floating or 0–5 V, not across all pack states
on the nominal 6 V bus. Its alternate 8.4 V test does not transfer to
the 3S allocation; neither test defines off current for the assembled path.

TI source retrieved 2026-12-17, SHA-256
`ea7d5588dad411ebc8cbc360f57884e348ab88811b0ceb7845002234d9af4d9b`.
This records the retrieved PDF identity, not a new archive admission.

## Placement trade

| Paper concept | What it can remove under its stated assumptions | Remaining evidence before a selection |
| --- | --- | --- |
| TS command only | A healthy charger responds to a valid disable. No additional series power element. | Does not physically cut around a failed charger or short; release can restart the local timer. Not a standalone independent barrier. |
| Separate series interruption at charger IN and retained TS control | Breaks the intended solar feed if the interrupt actually opens, no alternate feed exists, and local storage decays. Keeps OUT connected to the regulated system/pack node through the documented existing topology. | Confirm worst-case residual from downstream storage, reverse/backfeed paths, dropout, and shorted-actuator cases. Existing TPS259470ARPWR candidate stays input study only; internal retries must not override external deny. An input sense alone cannot measure net current delivered at OUT. |
| Separate series interruption in the charger output branch before it meets the system node | Can cut the ordinary charger-to-system path without cutting the pack-to-load path if topology and polarity actually support it. | An open interrupt separates the charger's OUT node from the pack; §7.3.4.2 senses at the charger OUT pin, so the remaining local capacitance can change what the charger sees. Check restart/OVP behavior, local COUT partition, switch direction and leakage, voltage drop and alternate paths before this is a viable option. No output device nominated. |
| Use existing QSERV or QRBF as charger deny | QSERV can interrupt the intended pack path when healthy; QRBF isolates downstream loads, not charger OUT. | QSERV also affects normal battery supply, and one short can leave a directional path per EC-017. QRBF is in the wrong branch. Neither is credited as an autonomous charge-only barrier. |

The lower-parts-count next study is the input interruption with retained
TS, not a selected design. It is only preferable if residual and alternate
paths can be bounded without an extra output barrier. Compare the cheapest
complete path, including supplies, control, sensing, layout and tools, after
the fault cases close. No new purchase recommendation or price claim.

## Keep separate observation and safety claims

- Observe current in the charger output branch **before** its junction with
  the system node if the objective is delivery by the charger. Mark which
  side of every local capacitor and switch is observed. A shunt upstream
  of a capacitor can observe refill rather than the capacitor's subsequent
  delivery; the wiring and sample time determine what can be inferred.
- A pack-boundary observer answers a separate question about net pack
  current. It must cover both parallel connections and exclude or bound
  alternate paths through the NTC, service and other interfaces. Neither
  observer alone demonstrates both claims.
- Allocate a future conservative uncommanded-charge bound from charge
  during delay, released downstream storage and sustained leakage or
  bypass over the deny interval. Assign each physical path exactly once
  and bound positive charge, without subtracting concurrent discharge.
  Required inputs include maximum detection/actuation delay, effective
  capacitance and voltage excursion, off-state currents, pack limits and
  measurement error. If any term is unbounded, there is no quantitative
  pass; no numerical envelope is inferred from a typical TI condition.
- Continue by drawing exact rail, capacitor and return joins for each
  retained concept, then fault-map shorted interrupter, source collapse,
  reverse/EGSE bias and stale observation before a sourcing comparison.
  No hardware, BOM, budget, interface or gate release changes.
