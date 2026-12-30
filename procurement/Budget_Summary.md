# Budget summary — 1U engineering-model hardware cap

Price check date: 2026-12-30  
Hard cap: **US$2,000** for hardware and parts  
Current total: **US$1,691.13**

The US$2,000 covers a minimal orbit-representative 1U CubeSat engineering model, a matching ground station, and bench/environmental-lite test gear. It does not cover a launch to orbit. No orbit is claimed. The article is not launch-qualified.

## Totals

| Line | USD | Basis |
|---|---:|---|
| Parts | 1,215.18 | Sum of controlling `procurement/BOM.csv` lines |
| Shipping estimate | 225.00 | Fifteen vendor orders at US$15; not a carrier quote |
| Tax estimate | 97.21 | 8% of parts; actual tax depends on ship-to address |
| Contingency | 153.74 | 10% of parts + shipping + tax |
| **Total** | **1,691.13** | Must remain at or under 2,000.00 |
| Margin under cap | 308.87 | Cap minus total |

Regenerate the arithmetic with `python3 procurement/generate_hobbyist_bom.py`.

Optional HQ camera plus 16 mm lens: parts US$126.25; landed total if added **US$1,857.61**. Still under the cap. Excluded from the controlling total because the HQ camera is optional.

## What is inside the cap

- printed 1U-class structure materials
- preferred Pi Zero 2 W, a Pi 4 FlatSat bring-up board, storage, and Camera Module 3
- battery, charger, battery-temperature sensor, inhibit switches, and solar cells
- 433 MHz RFM96W radios and spring antennas
- passive magnetic ADCS magnets
- IMU, GPS, pressure, and current sensors
- spare computer, camera, radio, and cells
- Pico W / RFM96W local link, RTL-SDR, and 146/437 MHz Yagi
- multimeter, USB power meter, soldering gear, Korad bench supply, and a 3 gallon vacuum chamber

## What is outside the cap

| Item | Why it is outside | Status |
|---|---|---|
| HyMu 80 hysteresis-rod material | No usable US retail price found | Unpriced; magnets are the priced ADCS hardware |
| Optional HQ camera and 16 mm lens | Optional imaging upgrade | Priced; excluded from the controlling total |
| High-altitude balloon kit and helium | Optional future step; does not fit with the test gear under the cap | Dropped from this BOM |
| 3D printer | Assumed already available | Not purchased in this BOM |
| Laptop or desktop | Assumed already available | Not purchased in this BOM |
| Commercial CDS 1U frames | Aphelion US$950; Blackwing Sparrow US$1,000–1,500 | Do not fit under the cap with this BOM |
| Orbital launch and deployer | Far above US$2,000 | See [what orbit would add](../engineering/15_What_Orbit_Would_Add.md) |
| FCC space authorization, NOAA CRSRA license, IARU coordination | Required before any orbital downlink or imaging | Not obtained; see [licensing](../engineering/17_Licensing.md) |
| Facility vibration, thermal-vacuum, radiation tests | Launch-provider qualification | Not booked |

## Category split of the parts subtotal

These category sums are calculated from the controlling BOM. They exclude shipping, tax, contingency, and optional camera lines.

| Category | USD |
|---|---:|
| Structure | 53.03 |
| Computer and storage | 98.70 |
| Camera and cable | 35.20 |
| Engineering-model radio and antenna | 25.60 |
| Power, battery, temperature, inhibits | 52.67 |
| Solar cells and diodes | 175.44 |
| Sensors | 79.80 |
| Passive ADCS magnets | 4.06 |
| Wiring | 16.95 |
| Spares | 86.43 |
| Ground station | 211.50 |
| Bench and environmental-lite gear | 375.80 |
| **Parts** | **1,215.18** |

## Top cost drivers

| Item | USD |
|---|---:|
| 24 ANYSOLAR solar cells at the quantity-10 price | 173.59 |
| Arrow 146/437-10BP Yagi | 139.95 |
| VEVOR 3 gallon vacuum chamber kit | 135.90 |
| Korad KA3005D bench supply | 129.99 |
| Pi 4 Model B 2 GB FlatSat board | 67.50 |
| Klein MM325 | 34.97 |

## Unverified or incomplete price evidence

- **H-OBC-01 / H-SPR-01 Pi Zero 2 W:** PiShop price US$17.25 verified. The board is out of stock at PiShop, Adafruit, and SparkFun. Pi Zero W is also out of stock at PiShop and Adafruit. Plan: wait for a Zero 2 W restock; use the in-stock Pi 4 2 GB at PiShop US$67.50 for FlatSat bring-up.
- **G-COM-06 RTL-SDR Blog V3 dongle:** store lists US$34.95–39.95. The budget uses the upper figure, US$39.95.
- **G-COM-07 Arrow Yagi:** price US$139.95 verified. GigaParts showed Accepting Backorders.
- **H-SOL-01 solar cells:** DigiKey quantity-10 price US$7.233 is used for 24 pieces. Quantity-1 price is US$8.84. A 15-week manufacturer lead time is listed.
- **H-EPS-01 Waveshare charger:** page shows US$11.99–12.99. The budget uses US$12.99.
- **Shipping and tax:** estimates only.
- **Hysteresis-rod material:** unpriced.
- **Optional HQ camera:** SparkFun US$63.75 in stock; PiShop and Adafruit US$55.00 out of stock.

No purchase has been made.
