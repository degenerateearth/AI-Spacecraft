# EC-021 — Partition charger storage and account for positive charge after deny

2026-12-18 · Paper screen and unit-tested arithmetic only. Scope: CP-01–04,
R10 and EPS-004. Uses the retained concepts in
[EC-020](Charger_Cutoff_Placement.md), the
[EPS boundary review](EPS_Current_Boundary_Review.md) and the
[service return map](Service_Port_Return_Backfeed_Review.md). It does not
release a schematic, power-up procedure, parts or a charge setting.

## Pin-local connections versus unreleased board joins

[TI SLUSDY5, June 2022](https://www.ti.com/lit/ds/symlink/bq25172.pdf),
Table 5-1 and §10.1, ties the close-in bypass on IN (pin 1) and OUT (pin 8)
to charger GND (pin 4); the exposed pad is connected to the GND plane.
The table calls for at least 1 µF at each pin, and §6.3 lists 1 µF for the
recommended conditions. These statements do **not** bound maximum fitted
or effective capacitance, nor establish a trace from charger GND to the
physical pack return, host, test gear, or chassis. Directly retrieved
2026-12-18 SHA-256:
`ea7d5588dad411ebc8cbc360f57884e348ab88811b0ceb7845002234d9af4d9b`
(same PDF as EC-020). References below name roles, not new PCB nets.

| Reservoir / return | Input-side interrupt | Output-side interrupt | Evidence still missing |
| --- | --- | --- | --- |
| LTC3119 regulated solar bus bulk and its paired converter return | Intended source-side if the switch is between the bulk and BQ25172 IN; not a disconnected reservoir if the chosen placement leaves any of it downstream | It remains a potentially energized source to IN after OUT is interrupted | Exact front-end network, storage, voltage trajectories, and physically traced ground/run/feedback loops. An ADI application drawing is not a Degen-1 BOM or a maximum. |
| BQ25172 local IN → charger GND | Necessarily on the IC side of an input interrupter if the close-in bypass is retained; can briefly feed a healthy conducting charger | On the charger side and may be replenished indefinitely; charge must be stopped at the isolation boundary, not assumed zero from a capacitor calculation | Fitted part and effective C/V/T envelope, reverse paths, and timing. |
| BQ25172 local OUT → charger GND | Remains connected to the charger/system junction if there is no output interrupter; budget its possible downhill release, not its nameplate capacitance as charge | Close-in capacitor and pin-local OVP sense are on the charger side. Any additional system-side bulk is a different reservoir and may still reach the pack | Exact switch/sense-node ordering; OUT excursions and behavior on reconnect; through-switch reverse/leakage limits; whether capacitance is refilled during denial. |
| System charger/battery node, QSERV_A/B, protected-bus bulk and pack | Junction is upstream of QRBF and three QINH stages. QSERV connects it toward the pack, whose harness carries two positive and two return contacts. Do not credit any of these stages as an independent charger-only cutoff | Same pack/load junction; invent neither a switched ground nor a bond. Storage on the pack/system side of the output interrupt is not isolated by it | Exact location and orientation of all fitted capacitors, diode conduction under a single short, both pack paths, and whether stored energy returns across a downstream branch. Pack itself is not a separate charge source into its own terminal boundary. |
| Service and other returns | Neither placement cuts every plausible signal path or return | Same; an OUT branch shunt can remain quiet while an alternate path energizes the pack side | EC-019 holds remain: EGSE/debug outputs, open/late reference, shield/chassis/coax bonds, NTC or monitor/protection faults, and host/test-equipment reference. |

ADI source checked via the
[manufacturer LTC3119 data sheet](https://www.analog.com/media/en/technical-documentation/data-sheets/3119fb.pdf)
and its public excerpts; direct PDF transfer returned HTTP 503 in this run,
so no new ADI PDF hash or exact fitted value is asserted. Device example
values are deliberately not propagated.

## Objective accounting boundary

Evaluate each concept and every fault separately at **both** boundaries:
(1) positive delivered charge across the charger branch at its system-side
join, and (2) positive charge entering the **entire physical pack**
including all parallel contacts and known or bounded bypasses. Do not
add these two answers: they are measurements at different cuts. Do not
subtract net discharge from positive charge, and do not infer pack terminal
charge or per-cell safety from branch current alone. Allocate any separate
per-cell acceptance and sharing checks in D1-BAT-001.

For each boundary require the supported upper bound:

```text
Q_bound = I_delay,max * t_delay,max + Q_direct,max
          + ceil(E_indirect,max / V_boundary,min)
          + I_sustained,max * T_deny,max + U_charge
Q_bound <= Q_allocation
```

- Start the delay at the earliest invalid condition, including detection and
  interrupt latency. Treat an actuator that never opens as an unbounded
  delay unless a separately proven interruption actually limits it.
- For a directly reachable and **not replenished** reservoir, integrate
  C(V,T,age) dV over its possible falling excursion (or conservatively
  multiply an independently bounded effective maximum by the maximum
  excursion). Do not assign the same store again under indirect energy.
  For an indirect path use a maximum deliverable stored-energy bound divided
  by a strictly positive lower voltage at the **observation** boundary. Do
  not equate charge on unlike rails. No assumed conversion efficiency credit.
- Bound replenished/persistent paths in the sustained term, including reverse
  injection, restart activity, and any alternate host supply; apply it over
  the full denied interval rather than subtracting a worst-case delay from
  that interval. If the denial duration is not bounded independently and any
  persistent positive current is possible, there is no finite bound from
  this method. Give each physical storage release and source contribution a
  unique term; apply a conservative envelope when partition is not observable.
- U_charge includes measurement coverage, signed-current offset and finite
  sampling error only where those terms can actually be bounded. Saturated,
  stale or blind measurements are unknown, and STAT alone is not current data.
  No credit is awarded for missing limits or “typical” specifications.

## Fault disposition before sourcing

| Fault | Input concept | Output concept |
| --- | --- | --- |
| Series element stuck on or diode forward under fault | Continuing solar or backfeed may reach IN; retain no residual-only claim | Continuing OUT delivery possible; no reliance on the opposite healthy orientation without tracing it |
| Eclipse / regulator loss and recovery | Local IN storage can bridge the fall; no new allowance on recovery | Local OUT sensing may change across disconnect/reconnect; no new allowance |
| Reverse feed or EGSE reference fault | Neither breaks an assumed path that lands downstream or returns elsewhere | Same; pack boundary and charger branch require distinct observations |
| Observer stale, absent, saturated or averaged through a pulse | Unknown, not zero | Unknown, not zero |
| Stored energy refilled during denial | Persistent source, not a single finite reservoir release | Persistent source, not a single finite reservoir release |

Both placements remain **UNBOUNDED FROM RECORD** at both boundaries. No
pack charge allocation, timing, fitted storage, fault-current bounds or
measurement uncertainty have been accepted. Mechanical, battery, EGSE and
G1 holds are unchanged. Do not source a second switch just because it
appears to improve one row; compare total small-lot costs only after the
retained complete paths can meet the same requirements.

[Host helper](../software/safety_review/charge_tail_bound.py) uses integer
nC; µA × ms, µF × mV and pJ/mV give nC. It rounds upward and fails closed on
missing terms. Its unit tests use synthetic numbers only. A result within a
stated allocation is an arithmetic comparison, not proof a component or
architecture passes. Next obtain evidence for converter residual/reverse
behavior, make an explicit capacitor and return inventory per schematic
option, and reconcile the allowable pack exposure before setting numeric
inputs. No energizing or integration is authorized.
