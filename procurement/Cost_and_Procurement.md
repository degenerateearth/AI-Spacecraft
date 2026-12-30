# Cost and procurement — 1U engineering-model US$2,000 baseline

Revision EM | 2026-12-30 | USD | Hard cap US$2,000 for hardware and parts

The earlier no-ceiling estimate is preserved at [`history/revision_a/Cost_and_Procurement.md`](../history/revision_a/Cost_and_Procurement.md). That file remains the Revision A record. It is not the current purchasing baseline.

## Result

The current bill of materials totals **US$1,691.13** after shipping estimate, tax estimate, and contingency. The hard cap is US$2,000. No supplier order has been placed.

| Line | USD |
|---|---:|
| Parts | 1,215.18 |
| Shipping estimate | 225.00 |
| Tax estimate | 97.21 |
| Contingency | 153.74 |
| **Total** | **1,691.13** |

The line-item BOM is [`BOM.csv`](BOM.csv). The narrative summary is [`Budget_Summary.md`](Budget_Summary.md). Sources are in [`Price_Sources.md`](Price_Sources.md).

## Procurement rule

Buy only the listed engineering-model parts, and only after rechecking price and stock. Do not substitute a commercial CubeSat subsystem unless the new total, including shipping, tax, and contingency, stays at or under US$2,000 and the substitution is logged.

The US$2,000 cap is a hardware-and-parts cap. It is not a mission-to-orbit budget.

## What changed from Revision A

Revision A budgeted commercial flight hardware at EUR 29,350 low / EUR 46,500 base / EUR 70,100 high, with no arbitrary ceiling. That path cannot be built for US$2,000. This revision replaces it with purchasable engineering-model parts, a 433 MHz ground station, and FlatSat / engineering-model / environmental-lite tests.

## Separate costs that remain outside this BOM

| Category | Current treatment |
|---|---|
| AI subscription | Still tracked separately in the project cost ledger |
| Hysteresis-rod material | Unpriced; no usable retail quote found |
| Optional balloon kit and helium | Future optional step; excluded from this BOM |
| Orbital launch, licensing, qualification | Out of scope for the US$2,000 cap; see `engineering/15_What_Orbit_Would_Add.md` and `engineering/17_Licensing.md` |

## AI and software cost boundary

The project baseline remains ChatGPT Plus at US$20/month, with free/open-source engineering tools wherever practical. AI and software costs stay out of the hardware BOM.
