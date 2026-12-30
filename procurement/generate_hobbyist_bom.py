#!/usr/bin/env python3
"""Generate the hobbyist $2,000 BOM and budget totals.

Prices are the values recorded on 2026-12-30 from the cited product pages.
This script does not fetch live prices. Re-check each source before purchase.
"""

from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOM_PATH = ROOT / "procurement" / "BOM.csv"
SUMMARY_PATH = ROOT / "procurement" / "budget_totals.json"

# verification: VERIFIED means the cited page showed this unit price on 2026-12-30.
# PRICE_PAGE_UNVERIFIED means the product identity was confirmed but the selling
# price was not successfully retrieved from the seller page.
ROWS = [
    # id, category, item, qty, unit, vendor, url, verification, notes
    ("H-STR-01", "structure", "Prusament PETG Jet Black 1 kg filament for the printed 1U-class frame, decks, and camera bracket", 1, 25.49, "Prusa Research", "https://www.prusa3d.com/product/prusament-petg-jet-black-1kg/?country=US&currency=usd", "VERIFIED", "In stock; ships from US warehouse. A 3D printer is assumed available and is not in this BOM."),
    ("H-STR-02", "structure", "OnlineMetals 0.04 in 6061-T6 aluminum sheet, 12 x 12 in, for side closeout panels", 1, 10.59, "OnlineMetals", "https://www.onlinemetals.com/en/buy/aluminum/0-04-aluminum-sheet-6061-t6/pid/1240", "VERIFIED", "12 x 12 in cut listed at $10.59 and in stock."),
    ("H-STR-03", "structure", "Adafruit M3 nylon screw and standoff set, 420 pieces, product 4685", 1, 16.95, "Adafruit", "https://www.adafruit.com/product/4685", "VERIFIED", "47 in stock at retrieval."),
    ("H-OBC-01", "computer", "Raspberry Pi Zero 2 W, SC1146", 1, 17.25, "PiShop.us", "https://www.pishop.us/product/raspberry-pi-zero-2-w/", "VERIFIED", "Official list price remains $15. PiShop retail price $17.25 is used. Maximum purchase 1. Stock was not explicitly stated on the fetched page."),
    ("H-OBC-02", "computer", "SanDisk Ultra microSDHC 32 GB, blank", 1, 13.95, "PiShop.us", "https://www.pishop.us/product/microsd-card-32-gb-class-10-blank/", "VERIFIED", "In stock."),
    ("H-CAM-01", "camera", "Raspberry Pi Camera Module 3 Standard, 12 MP, 75 degree diagonal field of view", 1, 29.25, "PiShop.us", "https://www.pishop.us/product/raspberry-pi-camera-module-3/", "VERIFIED", "In stock at PiShop. Adafruit listed the same camera at $29.25 and out of stock."),
    ("H-CAM-02", "camera", "Raspberry Pi Zero v1.3 camera cable, 150 mm", 1, 5.95, "PiShop.us", "https://www.pishop.us/product/raspberry-pi-zero-v1-3-camera-cable/", "VERIFIED", "In stock. Required because the Zero camera connector is smaller than the cable packed with Camera Module 3."),
    ("H-COM-01", "radio", "Adafruit RFM95W LoRa transceiver breakout, 868/915 MHz, product 3072, flight radio", 1, 19.95, "Adafruit", "https://www.adafruit.com/product/3072", "VERIFIED", "In stock. US operation planned on 915 MHz ISM under Part 15, not as an orbital amateur station."),
    ("H-COM-02", "radio", "Adafruit uFL SMT antenna connector, product 1661, flight radio", 1, 0.75, "Adafruit", "https://www.adafruit.com/product/1661", "VERIFIED", "In stock."),
    ("H-COM-03", "radio", "Adafruit SMA to uFL adapter cable, product 851, flight radio", 1, 3.95, "Adafruit", "https://www.adafruit.com/product/851", "VERIFIED", "In stock."),
    ("H-COM-04", "radio", "2J Antennas 2J0C15-915-C884G 915 MHz SMA whip, flight antenna", 1, 6.29, "DigiKey", "https://www.digikey.com/en/products/detail/2j-antennas/2J0C15-915-C884G/22108776", "VERIFIED", "12 in stock at retrieval."),
    ("H-EPS-01", "power", "Waveshare Solar Power Manager (D), 6-24 V solar input, 3.7 V Li-ion charger, 5 V output", 1, 12.99, "Waveshare", "https://www.waveshare.com/solar-power-manager-d.htm", "VERIFIED", "Product page lists $11.99-$12.99 depending on battery-holder option. The higher figure is budgeted. The optional holder is for 14500 cells and is not used."),
    ("H-EPS-02", "power", "KeepPower P1835J protected 18650, Sanyo/Panasonic NCR18650GA class, 3500 mAh", 2, 9.99, "Illumn", "https://illumn.com/batteries/18650.html", "VERIFIED", "Listed with Add to Cart at $9.99. Two cells are wired in parallel as a 1S2P pack. Match cells before paralleling."),
    ("H-EPS-03", "power", "Keystone 1049 two-cell 18650 holder", 1, 6.35, "DigiKey", "https://www.digikey.com/en/products/detail/keystone-electronics/1049/2745670", "VERIFIED", "In stock. The holder ships as a series holder and must be rewired for parallel use, or replaced by two single holders."),
    ("H-EPS-04", "power", "Adafruit JST PH 2-pin cable, female connector, 100 mm, product 261", 2, 0.75, "Adafruit", "https://www.adafruit.com/product/261", "VERIFIED", "In stock. Used for battery and service leads."),
    ("H-SOL-01", "solar", "ANYSOLAR SM141K08L monocrystalline cell, 246 mW, 5.53 V Voc", 24, 7.233, "DigiKey", "https://www.digikey.com/en/products/detail/anysolar-ltd/SM141K08L/9990463", "VERIFIED", "Quantity-10 price $7.233 used for a 24-piece order. Quantity-1 price is $8.84. 934 in stock. Lead time listed as 15 weeks."),
    ("H-SOL-02", "solar", "Diotec 1N5819 Schottky diode, 40 V, 1 A", 10, 0.185, "DigiKey", "https://www.digikey.com/en/products/detail/diotec-semiconductor/1N5819/13164178", "VERIFIED", "Quantity-10 price $0.185. Used as series blocking diodes on the six panel strings, with spares."),
    ("H-SEN-01", "sensors", "Adafruit BNO055 9-DOF IMU, STEMMA QT, product 4646", 1, 29.95, "Adafruit", "https://www.adafruit.com/product/4646", "VERIFIED", "In stock. Used for rotation and health telemetry. No active pointing is claimed."),
    ("H-SEN-02", "sensors", "Adafruit PA1010D Mini GPS, product 4415", 1, 29.95, "Adafruit", "https://www.adafruit.com/product/4415", "VERIFIED", "In stock. Datasheet lists 18,000 m maximum altitude. Balloon burst can exceed that. Treat GPS as recovery aid, not a guaranteed high-altitude tracker."),
    ("H-SEN-03", "sensors", "Adafruit BMP280 pressure and temperature sensor, STEMMA QT, product 2651", 1, 9.95, "PiShop.us", "https://www.pishop.us/product/adafruit-bmp280-i2c-or-spi-barometric-pressure-altitude-sensor/", "VERIFIED", "In stock at PiShop. Adafruit listed the same board at $9.95 and out of stock."),
    ("H-SEN-04", "sensors", "Adafruit INA219 current and voltage sensor, STEMMA QT, product 904", 1, 9.95, "Adafruit", "https://www.adafruit.com/product/904", "VERIFIED", "In stock. Measures the 5 V rail."),
    ("H-HAR-01", "wiring", "Plusivo 22 AWG silicone hookup wire kit, six colors, with heat-shrink", 1, 16.95, "Plusivo", "https://www.plusivo.com/awg22-silicone-wire-kit/67-22-awg-hook-up-wire-kit-600v-tinned-stranded-silicone-wire-of-6-different-colors-x-23-ft-each.html", "VERIFIED", "Price shown on the Plusivo product page. Sensor I2C wiring uses this kit because Adafruit STEMMA QT cables were out of stock at retrieval."),
    ("G-COM-01", "ground", "Raspberry Pi Pico W, ground LoRa controller", 1, 6.00, "PiShop.us", "https://www.pishop.us/product/raspberry-pi-pico-w/", "VERIFIED", "In stock. A laptop or desktop computer is assumed available and is not in this BOM."),
    ("G-COM-02", "ground", "Adafruit RFM95W LoRa transceiver breakout, product 3072, ground radio", 1, 19.95, "Adafruit", "https://www.adafruit.com/product/3072", "VERIFIED", "In stock. Must match the flight radio part number."),
    ("G-COM-03", "ground", "Adafruit uFL SMT antenna connector, product 1661, ground radio", 1, 0.75, "Adafruit", "https://www.adafruit.com/product/1661", "VERIFIED", "In stock."),
    ("G-COM-04", "ground", "Adafruit SMA to uFL adapter cable, product 851, ground radio", 1, 3.95, "Adafruit", "https://www.adafruit.com/product/851", "VERIFIED", "In stock."),
    ("G-COM-05", "ground", "2J Antennas 2J0C15-915-C884G 915 MHz SMA whip, ground antenna", 1, 6.29, "DigiKey", "https://www.digikey.com/en/products/detail/2j-antennas/2J0C15-915-C884G/22108776", "VERIFIED", "Same antenna as the flight unit. A higher-gain ground antenna is not required for the first bench and balloon tests."),
    ("G-TST-01", "test", "Adafruit half-size breadboard with mounting holes, product 4539", 1, 5.00, "Adafruit", "https://www.adafruit.com/product/4539", "VERIFIED", "90 in stock."),
    ("T-GEAR-01", "test", "Klein Tools MM325 digital multimeter", 1, 34.98, "Home Depot", "https://www.homedepot.com/p/Klein-Tools-600-Volt-Digital-Multi-Meter-Manual-Ranging-MM325/320822947", "PRICE_PAGE_UNVERIFIED", "Klein product page confirms the MM325 identity. The Home Depot page timed out. $34.98 was reported by a search snippet dated 2026-12-29 and is not a fetched checkout price."),
    ("T-GEAR-02", "test", "Adafruit Mini OLED USB-C power analyzer, product 6271", 1, 14.95, "Adafruit", "https://www.adafruit.com/product/6271", "VERIFIED", "In stock."),
    ("T-GEAR-03", "test", "PINECIL V2 smart soldering iron", 1, 25.99, "PINE64", "https://pine64.com/product/pinecil-smart-mini-portable-soldering-iron", "VERIFIED", "In stock at the community price of $25.99."),
    ("T-GEAR-04", "test", "Official Raspberry Pi 45W USB-C power supply, US plug", 1, 16.50, "Adafruit", "https://www.adafruit.com/product/6320", "VERIFIED", "51 in stock. Powers the Pinecil over USB-C PD and can bench-power USB loads."),
    ("T-GEAR-05", "test", "Adafruit lead-free rosin-core solder, 0.5 mm, 50 g, product 2473", 1, 12.50, "Adafruit", "https://www.adafruit.com/product/2473", "VERIFIED", "85 in stock."),
    ("B-FLT-01", "balloon_test", "Rocketman HAB complete package, 600 g Kaymont balloon option", 1, 425.00, "Rocketman", "https://www.the-rocketman.com/products/hab-kit-complete-package", "VERIFIED", "Listed at $425. Helium is not included. This is the near-space test article, not an orbital launch."),
]

SHIPPING_USD = 165.00  # eleven vendor orders at a $15 planning allowance; not a carrier quote
TAX_RATE = 0.08  # planning allowance; actual tax depends on ship-to address
CONTINGENCY_RATE = 0.10
CAP_USD = 2000.00


def money(value: float) -> float:
    return round(value + 1e-9, 2)


def main() -> None:
    running = 0.0
    out_rows = []
    for row in ROWS:
        ident, category, item, qty, unit, vendor, url, verification, notes = row
        extended = money(qty * unit)
        running = money(running + extended)
        out_rows.append(
            {
                "id": ident,
                "category": category,
                "item": item,
                "quantity": qty,
                "unit_price_usd": f"{unit:.3f}" if abs(unit * 100 - round(unit * 100)) > 1e-9 else f"{unit:.2f}",
                "extended_usd": f"{extended:.2f}",
                "running_total_usd": f"{running:.2f}",
                "vendor": vendor,
                "source_url": url,
                "price_check_date": "2026-12-30",
                "verification": verification,
                "notes": notes,
            }
        )

    parts = running
    tax = money(parts * TAX_RATE)
    shipping = SHIPPING_USD
    before_contingency = money(parts + shipping + tax)
    contingency = money(before_contingency * CONTINGENCY_RATE)
    total = money(before_contingency + contingency)
    if total > CAP_USD:
        raise SystemExit(f"BOM total {total:.2f} exceeds cap {CAP_USD:.2f}")

    fieldnames = list(out_rows[0].keys())
    with BOM_PATH.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(out_rows)
        for ident, item, amount in (
            ("SUM-PARTS", "Parts subtotal", parts),
            ("SUM-SHIP", "Shipping estimate, eleven vendor orders at $15 each; not a carrier quote", shipping),
            ("SUM-TAX", "Sales-tax estimate at 8 percent of parts; actual tax depends on ship-to address", tax),
            ("SUM-CONT", "Contingency, 10 percent of parts plus shipping plus tax", contingency),
            ("SUM-TOTAL", "Hardware and parts total under the US$2,000 cap", total),
        ):
            writer.writerow(
                {
                    "id": ident,
                    "category": "summary",
                    "item": item,
                    "quantity": 1,
                    "unit_price_usd": f"{amount:.2f}",
                    "extended_usd": f"{amount:.2f}",
                    "running_total_usd": f"{amount:.2f}" if ident != "SUM-TOTAL" else f"{total:.2f}",
                    "vendor": "",
                    "source_url": "",
                    "price_check_date": "2026-12-30",
                    "verification": "ESTIMATE" if ident != "SUM-PARTS" and ident != "SUM-TOTAL" else "CALCULATED",
                    "notes": "Summary row. Not a purchased part.",
                }
            )

    SUMMARY_PATH.write_text(
        "{\n"
        f'  "price_check_date": "2026-12-30",\n'
        f'  "parts_usd": {parts:.2f},\n'
        f'  "shipping_estimate_usd": {shipping:.2f},\n'
        f'  "tax_estimate_usd": {tax:.2f},\n'
        f'  "contingency_usd": {contingency:.2f},\n'
        f'  "total_usd": {total:.2f},\n'
        f'  "cap_usd": {CAP_USD:.2f},\n'
        f'  "margin_usd": {money(CAP_USD - total):.2f},\n'
        f'  "line_count": {len(ROWS)}\n'
        "}\n"
    )
    print(f"parts={parts:.2f} shipping={shipping:.2f} tax={tax:.2f} contingency={contingency:.2f} total={total:.2f}")


if __name__ == "__main__":
    main()
