# EC-012: Hobbyist sourcing screen, charger and PA harness

2026-12-09. Per the project owner's direction, prefer the lower total
prototype cost and easier procurement when the alternatives meet the same
technical, interface and safety requirements. Log exact codes, quantity-one
or small-lot USD prices, availability, minimum orders and tooling. Prefer
domestic distribution with an alternate order route when practical.
Treat compatible bench-only alternatives separately from flight candidates.
No procurement, spending, BOM substitution or G1 release.

This is a dated screen of manufacturer and US distributor public listings,
some of which are cached. Price and stock were not confirmed in checkout.
Revalidate at ordering; figures exclude tax, freight, adapters, fixtures,
assembly, and consumables unless identified. Cached listings showing stock
are not ship-date promises.

| Exact candidate or tool | Public small-lot evidence (USD) | Engineering disposition |
| --- | --- | --- |
| TI TPS3700DDCR, detector | [DigiKey](https://www.digikey.com/en/products/detail/texas-instruments/TPS3700DDCR/3137548) indexed as backorder. [Mouser](https://www.mouser.com/en/c/?q=TPS3700DDC) lists exact TPS3700DDCR2 cut tape, min 1, $2.27 at 1, indexed in stock; [TI identifies DDCR2](https://www.ti.com/packaging/docs/carriermaterial/carrierlookup?OPN=TPS3700DDCR2&state=details) under DDC. | Practical second order code to verify against TI's exact material/addendum before use. The same package family does not close any power-off logic hazard. |
| TI TPS259470ARPWR, charger input eFuse | [DigiKey cut tape](https://www.digikey.com/en/products/detail/texas-instruments/TPS259470ARPWR/14123984), min 1, indexed examples around $1.62–$1.82 at 1; [Mouser](https://www.mouser.com/en/ProductDetail/Texas-Instruments/TPS259470ARPWR) is another exact route. Indexed availability differed across snapshots, so confirm a shipping date. | Cheap part does not make the assembly cheap: VQFN needs suitable PCB land pattern, assembly and inspection. No use as the sole independent cutoff. |
| Infineon FM24CL64B-GTR, journal media | [Mouser cut tape](https://www.mouser.com/en/c/semiconductors/integrated-circuits-ics/memory-ics/?series=FM24CL64B), min 1, $3.22 at 1 and indexed in stock; [DigiKey](https://www.digikey.com/en/products/detail/infineon-technologies/FM24CL64B-GTR/3788937) is a second exact route with indexed stock. | SOIC package is practical compared with leadless parts for early assembly. Still not proof of monotonic, atomic or brownout-safe record handling. |
| JST SPHD-001T-P0.5 / SPHD-002T-P0.5 loose contacts | [001](https://www.digikey.com/en/products/detail/jst-sales-america-inc/SPHD-001T-P0-5/608766) and [002](https://www.digikey.com/en/products/detail/jst-sales-america-inc/SPHD-002T-P0-5/608754) both show cut-tape routes and indexed stock; bulk/unit aliases have different minimum pack quantities. | Contact availability is not the constraint. The selected wire/contact/insulation and dies still need joint validation. |
| JST WC-610M and WC-620 hand tools | [WC-610 / listed WC-610M alternate](https://www.digikey.com/en/products/detail/jst-sales-america-inc/WC-610/608679) $536.51 at 1 for the listed alternate; [WC-620](https://www.digikey.com/en/products/detail/jst-sales-america-inc/WC-620/765526) $539.48 at 1. Indexed stock exists; link/variant should be confirmed before ordering. | JST's [tool guide](https://www.mouser.com/catalog/specsheets/JST_01022025_Hand_and_Crimping_Tools.pdf#page=3) associates WC-610 and WC-620 with the respective contacts. Do not presume the newer M tool or either tool's die covers the exact TE wire application based on distributor cross-reference alone. Tool-pair price screen: $1,075.99 before wire, contacts, and acceptance equipment. Consider borrowing or buying an inspected harness rather than buying both tools. |
| JST APAPA22K305 factory-crimped jumper | [DigiKey](https://www.digikey.com/en/products/detail/jst-sales-america-inc/APAPA22K305/6009462) min 1, $0.52 at 1, indexed in stock; [Mouser](https://www.mouser.com/en/ProductDetail/JST-Commercial/APAPA22K305) is another route. Manufacturer [assembly drawing](https://datasheet.datasheetarchive.com/originals/dk/DKDS-13/244868.pdf#page=1) lists black UL1061 22 AWG, 12 in nominal, SPHD-001 at both ends. | Screen first for depowered bench fit/continuity only, not flight wiring, charge current or flight inhibit acceptance. |

## Why the tooling decision matters

The flight PA cavity worksheet has 32 PA terminations (14 power, 18 signal).
The existing schedule gives 150 mm for each of six battery runs and 180 mm
for the remaining 26 runs. At 304.8 mm nominal, a two-ended APAPA22K305 could
supply at most one such cut lead per assembly: even the two shortest runs
need 300 mm before termination allowance, too little margin to credit two
pieces, and two 180 mm runs exceed the jumper outright.
For an illustrative parts subtotal for a **fixture-only** PA mock-up, price one jumper per
position at the unit tier: 32 × $0.52 = $16.64, without assuming two usable
pieces. This is not a priced 32-position build: exact housing fit, final
routing, labeling, physical setup/continuity, and caps or protection of
unused ends must be reviewed. Do not replace the red/white/black flight
identification with unmarked black wire or use the jumper to bypass inhibits.
Its 22 AWG UL1061 is materially different from the project's 24/26 AWG
Spec 55, so it carries no flight mass, bend, insulation, environmental or
load acceptance evidence. Camera, coax and ground-service are excluded.

Next: verify the exact PAP housing drawing and release a small, unpowered
connector/fit mock-up definition if supported; check actual-routed lengths,
factory termination and approved tooling evidence before release. In parallel,
look for a comparable verified preassembled prototype path for harder-to-assemble
charger parts, but keep independent cutoff and latch-state acceptance separate.
