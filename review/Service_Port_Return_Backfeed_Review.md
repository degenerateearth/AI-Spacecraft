# EC-019 — Service cable, return paths, and programming boundary

2026-12-16 · **Paper review only. Not a wiring diagram or permission to
connect, program, charge, or power hardware.** Continuation of [EC-017](EPS_Current_Boundary_Review.md)
for CP-01–04, R10, EPS-004 and D1-FAB-001. EGSE means external ground
support equipment, e.g. a programmer or service breakout.

## Return inventory

| Boundary | Documented allocation | Missing proof |
| --- | --- | --- |
| Physical battery | HAR-FLT-001: two positive conductors, two negative conductors, and a distinct NTC pair. | The exact NTC bias/reference and negative junction are unreleased. A low-side observer in one negative conductor can miss the other, or an alternate return through sense/reference wiring if one exists. Verify all crossings; a name ending in RET is not a bond. |
| Solar inputs | HAR-FLT-002…006 each have a PV pair and a temperature sensor pair; no parallel join in the cable. | EPS-side return joins, blocking element polarity, common references and off-state paths remain unknown at the physical net level. Loss of one return need not mean all sources are absent. |
| Backplane | D1-BPB-001 pins 13–14 and 47–48 both carry GND_SYS; J4 is the access board. | Exact fanout and physical return/star locations are not released. No evidence that the access-board or shield return is isolated by an RBF or deployer switch. |
| Service cable | D1-FAB-001 service pins 1–2 carry GND_SYS, and the positive-path switches are explicitly upstream of the protected bus. HAR-GSE-001 ends in an unreleased EGSE breakout. | Host ground, USB return/shield, chassis, test gear, connector make/break order and possible alternate references have no released end-to-end record. Inventory them separately; neither assume a bond nor claim isolation. |
| Chassis and RF shield | Separate physical chassis and coax exist in the paper design. | Create a bond table marking deliberate connection, isolation, or unresolved for each relevant interface. An RF shield is not an authorized DC service or battery return. |

Sources: [harness](../Components/design_baseline/D1-HAR-001.md),
[backplane](../Components/design_baseline/D1-BPB-001.md),
[front access](../Components/design_baseline/D1-FAB-001.md) and
[OBC](../Components/design_baseline/D1-OBC-001.md), as of parent
`a1fd001cfb6939840fcc6287d1f756922bb726d5`.

## Service pins can cross the off-state boundary

| Service pins | Nominal role | Backfeed or false-observation case to resolve on paper |
| --- | --- | --- |
| 1–2 | Ground reference | One open or late return can shift the signal reference; a second host, shield, or instrument ground can supply a parallel path. Check both intact and either missing. |
| 3–4 | UART out/in | Powered host drives target RX when target is unpowered. Also check erroneous host drive on target TX, or target TX feeding an unpowered breakout. Protection topology and guaranteed powered-off behavior are unknown. |
| 5–6 | Programming clock and bidirectional data | Host drive or pull-up into an off target, or contention during turnaround. Exact target, rail and device protection must be identified before assessing. |
| 7 | Programming/reset | The name MCLR/VPP is not an electrical specification; it does not authorize a high-voltage drive. Check incompatible programmer mode and whether a shared reset path could unintentionally energize another rail. |
| 8–9 | High-impedance RBF indication | External bias or an off supply could alter a reading. A reported off state is not evidence of interruption or zero current. |
| 10 | Buffered/scaled battery indication | No intended direct battery feed, but off-state buffer, input protection and external fault behavior are unspecified. Do not use it to prove isolation or charge current. |

One **conditional**, not yet physically demonstrated, path is an externally
driven data signal into a target-side protection structure, then onto a
dead logic rail, with return through GND_SYS (or an alternate bond). This
path bypasses a positive-path load inhibit if it feeds the rail downstream.
Series resistance could limit current but does not by itself establish no
backfeed, harmless voltage, or a valid observation. A disconnected cable
removes that source in the intended flight configuration; it does not
validate service operations or prove another path is absent.

## Exact programming-family discrepancy

The OBC proposes PIC18F67J94-I/MR as main controller and PIC16F1787-E/MV
as reset/start supervisor. Microchip's PIC18 family spec §3.1 specifies
a keyed MCLR sequence ending at logic-high; §6 lists VDD 2.20–3.60 V
for programming. The PIC16 specification §§1.1 and 4 distinguishes
high-voltage entry and low-voltage programming (LVP). If the PIC16
LVP configuration bit is cleared, re-entry requires the high-voltage
mode. These are different programming contracts; the present service
allocation does not identify which target the pin set reaches, how the
other target is protected, or how the tool distinguishes them. Do not
permit generic VPP or a shared unverified programming connection.

Primary PDFs sampled 2026-12-16; these hashes identify the reviewed files:

- [Microchip DS30000677C](https://ww1.microchip.com/downloads/en/DeviceDoc/30000677C.pdf):
  `6e0ccb94805f15711d755ed9e8a9f04dcda2be45f5e1ae236146a0eeeb2df162`.
- [Microchip DS41457C](https://ww1.microchip.com/downloads/en/DeviceDoc/41457C.pdf):
  `371714f99ca0207585fc6ae59d6f9e78dbee66b5dfc604788f37606a253e6db3`.

## Before release

1. Specify one exact target per programming path, tool power/drive defaults,
   target power sensing, behavior for incompatible settings and which paths
   exist during service versus with the removable cable absent.
2. Trace exact source and return nets through pack/NTC, solar/RTD, backplane,
   service breakout and chassis/shields. Leave unproven bonds explicitly open.
3. Check host-only, target-only, both off, brownout in either order, open return,
   incorrect drive on each signal group, and any passive pull-up or monitor
   path. Record the physical interrupt and observation path independently.
   A lack of exact off-state limits is unknown, not a pass.
4. Trade complete breakout options only after these boundaries are defined;
   include exact tools, parts, stock, landed costs and compatibility. No
   selected component, charge setting, revised BOM, allowance or release.

The evidence here is document-based. No board, current, operating
procedure, cutoff or G1 closure is demonstrated.
