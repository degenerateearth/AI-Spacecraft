# EC-017 — EPS current boundaries and a body-diode exception

2026-12-14 · Paper review, not a schematic, wiring instruction, or power-up
release. Scope: CP-01–04, R10, EPS-004 and the existing provisional
service/load inhibit claims. Builds on [EC-016](Charger_Deny_Current_Observation.md).

## Trace the topology that is actually described

[D1-EPS-001](../Components/design_baseline/D1-EPS-001.md) gives a
functional overview; [D1-FAB-001](../Components/design_baseline/D1-FAB-001.md)
places the charger output at the **system battery/charger node** between the
two RBF pairs. Do not collapse that node into the protected load bus or
assume the functional overview establishes a physical return.

| Boundary | Current path in the paper baseline | What is not established |
| --- | --- | --- |
| Solar to charger input | Five panel branches with blocking/protection → common raw bus → LTC3119 → nominal 6 V bus → BQ25172 IN. | Exact blocking path per panel, returns, stored-energy tail, and whether another source can drive the input. Loss of the low-voltage control rail does not prove this bus is off. |
| Charger output | BQ25172 OUT → system battery/charger node, **upstream** of QRBF and QINH stages. A reading must be on the charger branch before it joins the node to distinguish that contribution. | Exact node-to-capacitor/shunt placement, reverse current, dropout, and separate charge cutoff. Opening the load inhibit is not a charger shutoff. |
| Pack interface | The system node reaches the physical pack through QSERV_A/B. [D1-HAR-001](../Components/design_baseline/D1-HAR-001.md) allocates two positive and two return contacts for the pack. | Net pack current is only established at a boundary covering both parallel paths and any alternate returns. The temperature and any sense wiring must not furnish a bypass or damage return. One cavity alone cannot establish total pack current. |
| Protected loads | System node → QRBF_A/B → QINH_1..3 → PROTECTED_BAT_BUS → converter/switched branches. | Downstream returns and alternate paths require the released net/PCB/EGSE maps. Treat a source downstream of the barriers as a violation, not as another normal source. |
| Removable service/programming cable | D1-FAB-001 specifies two GND_SYS returns, no external supply pin, signal pins including UART and programming/reset, and a buffered battery monitor. | No external supply pin does not prove no injection through driven data, protection or monitor faults. Control the external tool state, isolation and return bonds; no safe external-charge route is released. |

Leave neither a hidden assumed common ground nor a fictional isolated ground
on a definitive drawing. Inventory every source, energy-storage node, paired
return, cable shield, chassis bond and debugger return. Those without a
released net are explicitly unknown. A pack-only observer cannot prove a
branch cutoff; a branch observer alone cannot prove all pack energy paths
are bounded.

## Correct a directional mistake before any release

D1-FAB-001 describes opposing intrinsic diodes in each back-to-back pair.
The [exact Vishay SiA4265EDJ-T1-GE3 datasheet](https://www.vishay.com/docs/63162/sia4265edj.pdf)
(63162, S21-1124 Rev A, 22 Nov 2021, pp. 1–2) shows and characterizes the
single transistor's body diode. Two healthy off MOSFETs oppose conduction
in both directions (subject to leakage and device limits). If one MOSFET
fails **drain-to-source short** or is held on, the other device's body diode
can still carry current in one direction if forward biased:

| Idealized state of the pair | Endpoint A → endpoint B | Endpoint B → endpoint A |
| --- | --- | --- |
| Both channels off, opposed diodes | Blocked by one diode | Blocked by the other diode |
| Device providing the A → B block is shorted | Possible through the surviving diode | Still blocked by the surviving device |
| Device providing the B → A block is shorted | Still blocked by the surviving device | Possible through the surviving diode |

A/B are abstract endpoints, not harness assignments. The table gives
logical possibilities, not actual voltage, current, cutoff time, or proof
that a path conducts under a particular condition. It invalidates a
bidirectional single-short claim for the **pair by itself**. Which physical
fault can pass pack-to-node vs node-to-pack must be traced against an exact
schematic and credible bias conditions. Any additional barrier must be shown
to cut that direction and the alternate returns independently. Do not apply
this counterexample unchanged to the separate three-stage QINH function:
those stages have a specified blocking direction, and their actual launch
fault coverage is still open. The existing Boolean inhibit test does not
model diode current.

For BQ25172, [TI SLUSDY5 §6.5](https://www.ti.com/lit/ds/symlink/bq25172.pdf)
lists output quiescent current with OUT at 4.2 V under specified disabled
conditions. That is a component-condition datum, not a blanket isolation
bound at all pack/input voltages, during restarts, or across an external
service connection. Likewise the Vishay forward-drop values are test-point
data, not a low-current no-conduction threshold.

## Scope and next closure

Vishay local PDF sampled 2026-12-14, seven pages including package
information, SHA-256
`4fc95155375fb7a043cd117497ae31149f77a99dad8f9e0e4c5a66457ab2282a`.
TI citation uses the existing SLUSDY5 evidence; no new TI hash is claimed.
No new part, source allowance, branch cost, wiring allocation or physical
verification was added. The next review needs an explicit complete
source-to-pack blocking map with a separate charger-branch observation
boundary, then a bidirectional fault-containment trade with exact parts,
costs and pack limits. No powered build or launch-inhibit acceptance credit.
