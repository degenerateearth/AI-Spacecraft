# Cost and procurement — hobbyist US$2,000 baseline

Revision H | 2026-12-30 | USD | Hard cap US$2,000 for hardware and parts

The earlier no-ceiling estimate is preserved at [`history/revision_a/Cost_and_Procurement.md`](../history/revision_a/Cost_and_Procurement.md). That file remains the Revision A record. It is not the current purchasing baseline.

## Result

The current bill of materials totals **US$1,411.37** after shipping estimate, tax estimate, and contingency. The hard cap is US$2,000. No supplier order has been placed.

| Line | USD |
|---|---:|
| Parts | 1,035.24 |
| Shipping estimate | 165.00 |
| Tax estimate | 82.82 |
| Contingency | 128.31 |
| **Total** | **1,411.37** |

The line-item BOM is [`BOM.csv`](BOM.csv). The narrative summary is [`Budget_Summary.md`](Budget_Summary.md). Sources are in [`Price_Sources.md`](Price_Sources.md).

## Procurement rule

Buy only the listed hobbyist parts, and only after rechecking price and stock. Do not substitute a commercial CubeSat subsystem unless the new total, including shipping, tax, and contingency, stays at or under US$2,000 and the substitution is logged.

The US$2,000 cap is a hardware-and-parts cap. It is not a mission-to-orbit budget.

## What changed from Revision A

Revision A budgeted commercial flight hardware at EUR 29,350 low / EUR 46,500 base / EUR 70,100 high, with no arbitrary ceiling. That path cannot be built for US$2,000. This revision replaces it with purchasable hobbyist parts and a balloon/bench test path.

## Separate costs that remain outside this BOM

| Category | Current treatment |
|---|---|
| AI subscription | Still tracked separately in the project cost ledger |
| Helium | Local quote required before a balloon flight |
| Orbital launch, licensing, qualification | Out of scope for the US$2,000 cap; see `engineering/15_What_Orbit_Would_Add.md` |

## AI and software cost boundary

The project baseline remains ChatGPT Plus at US$20/month, with free/open-source engineering tools wherever practical. AI and software costs stay out of the hardware BOM.
