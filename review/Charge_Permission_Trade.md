# EC-010: Charge permission architecture trade (review only)

Scope: CP-01–04 in [D1-EPS-001](../Components/design_baseline/D1-EPS-001.md),
R10 and EPS-004 for the civilian Degen-1 EPS. The pinned BQ25172 data and
EC-005 findings stand: its internal timer is a separate preventive layer,
not a lifetime or cumulative counter. The timer can restart after input
cycles; charger status does not by itself explain why the battery is not
charging. See [TI BQ25172](https://www.ti.com/product/BQ25172), datasheet
sections 7.3.2.2, 7.3.2.3 and 7.3.3.1. No pack envelope, component, or setpoint is selected here.

| Option | Reset behavior | Failure/trade | Disposition |
| --- | --- | --- | --- |
| Charger timer and OBC-only accounting | OBC software/power restart can cut continuity or reissue a window | Local limits depend on OBC; the internal timer cannot enforce the remaining allowance | Reject as sole authority |
| Always-on independent counter and hardware inhibit | Can span ordinary input resets if its rail is maintained | Complete rail loss can erase volatile state; quiescent load, brownout and rearm behavior unbounded | Retain only if entire loss is proven fail-closed and cumulative state is not silently restored |
| Independent hardware window plus debit-before-enable durable accounting | A reset invalidates a granted window; allowance has already been reduced | Write recovery, replay/rollback, repeated brownout, stuck-on switch and independent timing remain open | Preferred for further evidence, not a design release |

## Interface obligations for the preferred candidate

- **Physical allow chain:** charger permission is deenergized at boot, on
  supervisor reset or on lost supply; a separate local input/pack-voltage/
  temperature window and a non-retriggerable local duration bound can
  remove permission without OBC action. BQ25172 TS stays in place. Verify
  sensor, supply and reference independence; a shared harness short,
  stuck comparator, or stuck-on power switch is not made safe by a journal.
  OBC may request charging and observe the result but cannot override deny.
- **Durable allowance:** reserve conservatively and confirm a uniquely
  committed reduction before issuing one volatile, non-reusable grant.
  Do not refund after interrupts, including a lost grant before enable.
  Stale, ambiguous or unverifiable ledger state locks out. A valid CRC
  detects some corruption, not an intact old record or rollback. No
  positive allowance may be reconstructed solely from erased defaults,
  OBC boot, charger status, elapsed time, or a missing journal copy.
  No automatic replenishment or recovery policy is authorized by this draft.
- **Exposure bound:** the abstract debit must eventually cover the
  maximum actual delivered charge per grant, including limit/clock
  tolerances, sensing and cutoff latency, switching tail, and off-state/
  parasitic paths between grants. Use a pack-specific safety review to
  define cumulative and thermal limits, charge sharing, necessary off-state
  monitoring and any validated new epoch. An allowance measured in modeled
  tokens is not a battery rating, timeout or bill-of-materials input.
- **Observable states:** distinguish denied invalid input/sensors,
  denied exhausted/unknown state, granted by the supervisor, and charger
  status from separate evidence. Never infer zero current or charge
  complete simply because a permission signal is low. Set independent
  pass/fail evidence for power-order transitions and single faults.

## Software review evidence

Run `python3 software/safety_review/charge_allowance_model.py` and
`python3 -m unittest discover -s software/safety_review -v`.
The abstract graph enumerates ten events at every reachable state for
initial allowances 0–8: 570 states and 5,700 transitions across nine
graphs. Tests cover debit-before-enable, interruption before/after grant,
ambiguity lockout, exhausted allowance and no increase after reset. A lost
grant consumes one reservation; the verification observer only counts
completed deliveries, so it deliberately does not measure partial or
residual physical exposure. The model assumes exactly one bounded grant
per confirmed debit and correct classification of uncertain persistence;
it does not establish either property of real parts or verify brownout
electronics. Undetected rollback is outside its assumptions, not a pass.

For candidate state-media evaluation, [ST AN4894](https://www.st.com/content/st_com/en/technical-documents/an4894-how-to-use-eeprom-emulation-on-stm32-mcus-stmicroelectronics.html)
is an example of flash emulation with power-failure handling, not evidence
of a chosen device, monotonicity, or suitability for this mission.
Next: screen candidate supervisors, inhibit elements, sensing references
and durable trust anchors with exact sources; evaluate their common-cause
faults, retention and endurance at duty and environment limits. R10,
EPS-004 and G1 remain open. No hardware operation, budget or release.
