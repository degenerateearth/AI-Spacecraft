# EC-013 — Two-position PA fit and continuity coupon

2026-12-10 · **Fixture-only proposal, no hardware tested.** This is a small
standalone way to determine whether two of the factory-crimped leads from
[EC-012](Hobbyist_Sourcing_Screen.md) seat, latch and map as expected in JST
standard PA housings. It is not a spacecraft harness or a simulation of one.
Use the identifiers A/B and 1/2 only; never connect the coupon to a charger,
battery, solar panel, flight or ground-service connector, board, or supply.
Keep the coupon marked **FIXTURE ONLY — DO NOT POWER**.

## Exact parts and price screen

| Qty | Manufacturer order code and role | Public U.S. source, checked Dec 10 |
| ---: | --- | --- |
| 2 | JST APAPA22K305, double-ended SPHD-001T-P0.5 lead, black UL1061 22 AWG | [DigiKey 455-3086-ND](https://www.digikey.com/en/products/detail/jst-sales-america-inc/APAPA22K305/6009462), $0.52 at 1, indexed in stock; [Mouser 306-APAPA22K305](https://www.mouser.com/en/ProductDetail/JST-Commercial/APAPA22K305?qs=QpmGXVUTftGsjce5tEqL7A%3D%3D) also lists $0.52 at 1. |
| 2 | JST PAP-02V-S, natural two-way standard housing | [DigiKey 455-1486-ND](https://www.digikey.com/en/products/detail/jst-sales-america-inc/PAP-02V-S/759974), $0.11 in its indexed [cross-reference](https://www.digikey.com/en/products/detail/jst-sales-america-inc/PAP-02V-K/26434764), with indexed stock; confirm actual quantity-one price/minimum. [Newark 90R9075](https://www.newark.com/jst-japan-solderless-terminals/pap-02v-s/connector-housing-rcpt-2pos-2mm/dp/90R9075) is another exact listing; its current price/minimum were not verified. |
| 2 | JST B02B-PASK-1(LF)(SN), two-way top-entry through-hole header with boss | [Mouser U.S.](https://www.mouser.com/en/ProductDetail/JST-Commercial/B02B-PASK-1LFSN?qs=QpmGXVUTftFLF4Ykb4Haog%3D%3D), $0.20 at 1 and indexed in stock; [DigiKey 455-B02B-PASK-1-ND](https://www.digikey.com/en/products/detail/jst-sales-america-inc/B02B-PASK-1/926738) also lists the exact suffix as an alias. |

**Indicative parts subtotal: $1.66**, not a landed or checkout price. Indexed
stock is not a ship date. Freight, sales tax, labels, nonconductive holding
fixture and a basic multimeter with insulated fine probes are not included.
No crimper, soldering or PCB is required for this isolated coupon. Use a
nonconductive holder with room for the header boss and both tails; rely on
neither friction on the tails nor hand-holding a connector while probing.
If the verified minimum or shipping dominates the bill, combine with a later
parts order instead of buying different-series housings. No parts ordered.

## Why this is a matching set on paper

JST's [PA family catalog](https://www.jst-mfg.com/product/pdf/eng/ePA-F.pdf?5d80b7662b42f=#page=6)
distinguishes the **standard crimp PA** line from the IDC and wire-to-wire
types. PAP-02V-S has two circuits, 2.0 mm pitch and nominal A/B of 2.0/6.0 mm.
The standard top-entry table lists B02B-PASK-1 as the boss version, not the
suffix-free B02B-PASK. Use the manufacturer circuit-1 markings/drawing views,
not left/right assumed from a product photo. No as-installed latch or wire
clearance in the 1U assembly is inferred. This addresses the two-position
form factor first; the 4- and 6-position mating and fixture work are separate.

The JST Sales America [GAM-063 drawing, Rev 2](https://datasheet.datasheetarchive.com/originals/dk/DKDS-13/244868.pdf#page=1)
explicitly lists PAP-02V-S, PAP-04V-S and PAP-06V-S as applicable housings for
APAPA22K305. It calls out 304.8 ±5.0 mm **inside** length and shows
317.8 ±5.0 mm overall in parentheses. The low end of the inside dimension is
299.8 mm, already short of two 150 mm cuts before any routing allowance.
Use the two jumpers intact for this coupon. For EC-012's separate estimate,
DigiKey's indexed 25-piece tier was $0.4144 each: 32 leads would be about
$13.26 before other items, versus $16.64 at the unit-tier price. Neither
figure prices a complete 32-position assembly.

### Document custody (retrieved 2026-12-10)

- GAM-063 Rev 2: one-page manufacturer drawing, revision history dated
  2017-11-30, via the linked mirror. SHA-256:
  `463f14623d1e665523bb0994f3091a67a13f822e9df6b916d6eb9cf0e2654a81`.
- PA family: [manufacturer-authored 12-page mirror](https://s3.amazonaws.com/snapeda/datasheet/PAP-02V-S_JST_Sales.pdf),
  PDF metadata modified 2019-04-02 UTC (not an asserted drawing revision).
  Standard housing/contact and top-entry tables, PDF pp. 5–6. SHA-256:
  `7ee73695bc004ff23a652c4a17bf6b0ca648ed1119be81ef5ed3a52985262f9f`.
  Separately corroborated the model and A/B dimensions in indexed manufacturer
  catalog; the direct vendor PDF did not yield usable bytes in the shell.
  Do not treat the older mirror hash as that of the current catalog or an exact
  toleranced individual housing or header drawing. Vendor PDFs not committed.

## Proposed fit and continuity acceptance

1. Identify housing A and B and mark the two leads 1 and 2 at **both** ends,
   away from the insertion area. Photograph the parts and circuit-1
   reference. Install wires straight-through, A1–B1 and A2–B2, without
   bending the contact, modifying the housing, or trimming the factory lead.
2. Inspect the seating from the mating face with nothing inserted into a
   socket. Confirm all four contacts are fully seated and fit both plugs
   into the held headers. Both locks must engage without forcing, bending,
   or interference from the holder. Stop and record a
   failure on uneven seating, back-out, incomplete latching, damage or an
   ambiguous pin ID. No pull-force or crimp strength is inferred.
3. With the two loose headers mated, check meter short/open references and
   record the meter, readings, photos and part labels. Use only the exposed
   header tails for access, with fine probes kept from bridging adjacent tails.
   A1–B1 and A2–B2 must each read at most **2 Ω above the shorted-lead
   reading**; A1–A2, B1–B2, A1–B2 and A2–B1 must each indicate **OL** on the
   same resistance range. Unmate normally, confirm all contacts stayed
   seated, then remate and repeat all six measurements. These are
   project go/no-go checks for gross opens, shorts or miswiring only, not
   vendor contact resistance, insulation resistance, withstand, intermittency
   qualification, load or pin release.
4. Record actual latch access and lead-exit clearance conditions separately
   from the nominal dimensions. If either end cannot be identified or a
   measurement cannot be made without bridging or touching a socket, mark it
   not tested and correct the holder or access before considering a larger
   coupon. Segregate the coupon from all spacecraft wiring afterward.

This only advances the connector-fit/workmanship evidence path for
[D1-HAR-001](../Components/design_baseline/D1-HAR-001.md). The 32-position
routing, bend and strain relief, exact flight wire/contact tooling, retention
criteria and the independent EPS cutoff remain open. No controlled BOM,
interface, mass/power budget, safety acceptance or G1 status changed.
