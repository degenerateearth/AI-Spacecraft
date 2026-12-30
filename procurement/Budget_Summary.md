# Budget summary — hobbyist hardware cap

Price check date: 2026-12-30  
Hard cap: **US$2,000** for hardware and parts  
Current total: **US$1,411.37**

The US$2,000 covers flight-ready hobbyist hardware, a ground radio, bench test gear, and one balloon flight kit. It does not cover a launch to orbit.

## Totals

| Line | USD | Basis |
|---|---:|---|
| Parts | 1,035.24 | Sum of `procurement/BOM.csv` purchased lines |
| Shipping estimate | 165.00 | Eleven vendor orders at US$15; not a carrier quote |
| Tax estimate | 82.82 | 8% of parts; actual tax depends on ship-to address |
| Contingency | 128.31 | 10% of parts + shipping + tax |
| **Total** | **1,411.37** | Must remain at or under 2,000.00 |
| Margin under cap | 588.63 | Cap minus total |

Regenerate the arithmetic with `python3 procurement/generate_hobbyist_bom.py`.

## What is inside the cap

- 1U-class structure materials
- onboard computer, storage, and camera
- battery, charger, and solar cells
- flight and ground LoRa radios and antennas
- IMU, GPS, pressure, and current sensors
- wire, fasteners, and diodes
- multimeter, USB power meter, soldering iron, solder, and bench supply
- one 600 g high-altitude balloon kit

## What is outside the cap

| Item | Why it is outside | Status |
|---|---|---|
| Helium for the balloon | Local consumable; about 69 cubic feet for the 600 g kit | Price not verified; get a local quote |
| 3D printer | Assumed already available | Not purchased in this BOM |
| Laptop or desktop | Assumed already available | Not purchased in this BOM |
| Orbital launch and deployer | Far above US$2,000 | See [what orbit would add](../engineering/15_What_Orbit_Would_Add.md) |
| FCC space authorization, NOAA remote-sensing license, ITU/IARU coordination | Required for orbit, not for this hobbyist baseline | Not obtained |
| Vibration, thermal-vacuum, radiation facilities | Not required to start the hobbyist build | Not booked |

## Category split of the parts subtotal

These category sums are calculated from the BOM. They exclude shipping, tax, and contingency.

| Category | USD |
|---|---:|
| Structure | 53.03 |
| Computer and storage | 31.20 |
| Camera and cable | 35.20 |
| Flight radio and antenna | 30.94 |
| Power and battery | 40.82 |
| Solar cells and diodes | 175.44 |
| Sensors | 79.80 |
| Wiring | 16.95 |
| Ground radio, antenna, breadboard | 41.94 |
| Bench test gear | 104.92 |
| Balloon flight kit | 425.00 |
| **Parts** | **1,035.24** |

## Unverified or incomplete price evidence

- **T-GEAR-01 Klein MM325:** product identity confirmed on the Klein site. The Home Depot page timed out. US$34.98 is a search-listing figure from 2026-12-29, marked `PRICE_PAGE_UNVERIFIED`.
- **H-OBC-01 Pi Zero 2 W:** PiShop price US$17.25 verified. The fetched page did not explicitly say in stock. Official list price remains US$15.
- **H-EPS-01 Waveshare charger:** page shows US$11.99–12.99. The budget uses US$12.99.
- **Shipping and tax:** estimates only.
- **Helium:** not priced.
- **H-SOL-01 solar cells:** DigiKey listed a 15-week manufacturer lead time. Stock was 934 at retrieval, so the lead time may not apply to a small order. Recheck before relying on it.

No purchase has been made.
