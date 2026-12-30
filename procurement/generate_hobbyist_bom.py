#!/usr/bin/env python3
"""Generate the US$2,000 engineering-model BOM and budget totals.

Prices are the values recorded on 2026-12-30 from the cited product pages.
This script does not fetch live prices. Re-check each source before purchase.

Optional lines are written to the BOM but excluded from the controlling total.
Unpriced items are listed in budget_totals.json and are not given invented prices.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOM_PATH = ROOT / "procurement" / "BOM.csv"
SUMMARY_PATH = ROOT / "procurement" / "budget_totals.json"

PRICE_CHECK_DATE = "2026-12-30"
TAX_RATE = 0.08  # planning allowance; actual tax depends on ship-to address
CONTINGENCY_RATE = 0.10
SHIPPING_PER_VENDOR_USD = 15.00  # planning allowance; not a carrier quote
CAP_USD = 2000.00

# verification:
# VERIFIED: cited page showed this unit price on PRICE_CHECK_DATE.
# VERIFIED_RANGE_UPPER: cited page showed a range; the upper figure is budgeted.
# OUT_OF_STOCK: price verified, but the cited seller was out of stock.
# ACCEPTING_BACKORDERS: price verified; seller was accepting backorders.
# Optional rows are excluded from the controlling total.
ROWS = [
    # id, category, item, qty, unit, vendor, url, verification, notes, optional, phase
    ("H-STR-01", "structure", "Prusament PETG Jet Black 1 kg filament for the printed 1U-class frame, decks, and camera bracket", 1, 25.49, "Prusa Research", "https://www.prusa3d.com/product/prusament-petg-jet-black-1kg/?country=US&currency=usd", "VERIFIED", "In stock; ships from US warehouse. A 3D printer is assumed available and is not in this BOM. Printed frame is not CDS rail hardware.", False, "engineering_model"),
    ("H-STR-02", "structure", "OnlineMetals 0.04 in 6061-T6 aluminum sheet, 12 x 12 in, for side closeout panels", 1, 10.59, "OnlineMetals", "https://www.onlinemetals.com/en/buy/aluminum/0-04-aluminum-sheet-6061-t6/pid/1240", "VERIFIED", "12 x 12 in cut listed at $10.59 and in stock. Sheet mass listed as 0.57 lb.", False, "engineering_model"),
    ("H-STR-03", "structure", "Adafruit M3 nylon screw and standoff set, 420 pieces, product 4685", 1, 16.95, "Adafruit", "https://www.adafruit.com/product/4685", "VERIFIED", "47 in stock at retrieval.", False, "engineering_model"),
    ("H-OBC-01", "computer", "Raspberry Pi Zero 2 W, SC1146, preferred engineering-model computer", 1, 17.25, "PiShop.us", "https://www.pishop.us/product/raspberry-pi-zero-2-w/", "OUT_OF_STOCK", "Price $17.25 verified. PiShop schema and page show OutOfStock; maximum purchase 1. Adafruit 5291 at $19.05 and SparkFun at $19.00 were also out of stock. Official list price remains $15. Buy the Zero 2 W when a checked seller restocks.", False, "flatsat"),
    ("H-OBC-02", "computer", "SanDisk Ultra microSDHC 32 GB, blank", 1, 13.95, "PiShop.us", "https://www.pishop.us/product/microsd-card-32-gb-class-10-blank/", "VERIFIED", "In stock.", False, "flatsat"),
    ("H-OBC-03", "computer", "Raspberry Pi 4 Model B 2 GB, SC0193, FlatSat bring-up computer while the Zero 2 W is out of stock", 1, 67.50, "PiShop.us", "https://www.pishop.us/product/raspberry-pi-4-model-b-2gb/", "VERIFIED", "In stock at $67.50. Use for FlatSat software and camera bring-up. Do not install in the 1U frame unless a recorded fit and power check passes. Pi 4 uses USB-C power and the 15-pin camera connector.", False, "flatsat"),
    ("H-CAM-01", "camera", "Raspberry Pi Camera Module 3 Standard, 12 MP", 1, 29.25, "PiShop.us", "https://www.pishop.us/product/raspberry-pi-camera-module-3/", "VERIFIED", "In stock. Official horizontal FOV 66 degrees, focal length 4.74 mm, IMX708 image area 6.45 x 3.63 mm. Lock focus at infinity for distant scenes; the module autofocuses.", False, "flatsat"),
    ("H-CAM-02", "camera", "Raspberry Pi Zero v1.3 camera cable, 150 mm", 1, 5.95, "PiShop.us", "https://www.pishop.us/product/raspberry-pi-zero-v1-3-camera-cable/", "VERIFIED", "In stock. Required for Pi Zero camera use. Pi 4 can use the cable packed with Camera Module 3.", False, "flatsat"),
    ("H-COM-01", "radio", "Adafruit RFM96W LoRa transceiver breakout, 433 MHz, product 3073, engineering-model radio", 1, 19.95, "Adafruit", "https://www.adafruit.com/product/3073", "VERIFIED", "42 in stock. 433 MHz is in the amateur 70 cm allocation used by many amateur satellites. Bench TX is Part 15 only until a Part 97 license and station control exist. Not an orbital authorization.", False, "flatsat"),
    ("H-COM-02", "radio", "Adafruit uFL SMT antenna connector, product 1661, engineering-model radio", 1, 0.75, "Adafruit", "https://www.adafruit.com/product/1661", "VERIFIED", "In stock. Kept so a later SMA or tape antenna can be fitted.", False, "flatsat"),
    ("H-COM-03", "radio", "Adafruit SMA to uFL adapter cable, product 851, engineering-model radio", 1, 3.95, "Adafruit", "https://www.adafruit.com/product/851", "VERIFIED", "In stock.", False, "flatsat"),
    ("H-COM-04", "radio", "Adafruit simple spring antenna, 433 MHz, product 4394, engineering-model antenna", 1, 0.95, "Adafruit", "https://www.adafruit.com/product/4394", "VERIFIED", "In stock. Compact 433 MHz spring. A later flight antenna would be a custom tape dipole or turnstile, which is not in this BOM.", False, "engineering_model"),
    ("H-EPS-01", "power", "Waveshare Solar Power Manager (D), 6-24 V solar input, 3.7 V Li-ion charger, 5 V output", 1, 12.99, "Waveshare", "https://www.waveshare.com/solar-power-manager-d.htm", "VERIFIED", "Product page lists $11.99-$12.99 depending on battery-holder option. The higher figure is budgeted. Page lists overheat protection and no low-temperature charge cutoff.", False, "flatsat"),
    ("H-EPS-02", "power", "KeepPower P1835J protected 18650, Sanyo/Panasonic NCR18650GA class, 3500 mAh", 2, 9.99, "Illumn", "https://illumn.com/batteries/18650.html", "VERIFIED", "Listed with Add to Cart at $9.99. Two cells are wired in parallel as a 1S2P pack. Match cells before paralleling.", False, "flatsat"),
    ("H-EPS-03", "power", "Keystone 1049 two-cell 18650 holder", 1, 6.35, "DigiKey", "https://www.digikey.com/en/products/detail/keystone-electronics/1049/2745670", "VERIFIED", "In stock. The holder ships as a series holder and must be rewired for parallel use, or replaced by two single holders.", False, "flatsat"),
    ("H-EPS-04", "power", "Adafruit JST PH 2-pin cable, female connector, 100 mm, product 261", 2, 0.75, "Adafruit", "https://www.adafruit.com/product/261", "VERIFIED", "In stock. Used for battery and service leads.", False, "flatsat"),
    ("H-EPS-05", "power", "Adafruit waterproof DS18B20 temperature sensor, product 381, battery temperature", 1, 9.95, "Adafruit", "https://www.adafruit.com/product/381", "VERIFIED", "In stock. Mount on the cell pack. Firmware must inhibit charging at or below 0 C, with margin, because Li-ion charging below freezing can plate lithium. Waveshare (D) does not document a cold-charge cutoff.", False, "flatsat"),
    ("H-EPS-06", "power", "Adafruit breadboard-friendly SPDT slide switch, product 805, remove-before-flight and radio inhibit", 2, 0.95, "Adafruit", "https://www.adafruit.com/product/805", "VERIFIED", "In stock. One switch is the battery/RBF inhibit; one switch is the radio inhibit. These are engineering-model inhibits, not CDS deployment switches.", False, "engineering_model"),
    ("H-SOL-01", "solar", "ANYSOLAR SM141K08L monocrystalline cell, 246 mW, 5.53 V Voc", 24, 7.233, "DigiKey", "https://www.digikey.com/en/products/detail/anysolar-ltd/SM141K08L/9990463", "VERIFIED", "Quantity-10 price $7.233 used for a 24-piece order. Quantity-1 price is $8.84, which would make this line $212.16 instead of $173.59. Manufacturer lead time listed as 15 weeks.", False, "engineering_model"),
    ("H-SOL-02", "solar", "Diotec 1N5819 Schottky diode, 40 V, 1 A", 10, 0.185, "DigiKey", "https://www.digikey.com/en/products/detail/diotec-semiconductor/1N5819/13164178", "VERIFIED", "Quantity-10 price $0.185. Quantity-1 price is $0.30. Used as series blocking diodes on the six panel strings, with spares.", False, "engineering_model"),
    ("H-SEN-01", "sensors", "Adafruit BNO055 9-DOF IMU, STEMMA QT, product 4646", 1, 29.95, "Adafruit", "https://www.adafruit.com/product/4646", "VERIFIED", "In stock. Used for rotation and health telemetry. Passive magnetic ADCS is the pointing method; this IMU does not close a pointing loop.", False, "flatsat"),
    ("H-SEN-02", "sensors", "Adafruit PA1010D Mini GPS, product 4415", 1, 29.95, "Adafruit", "https://www.adafruit.com/product/4415", "VERIFIED", "In stock. Used for time and ground-test position. Most consumer GPS modules inhibit above about 18 km or 515 m/s; treat GPS as a ground and low-altitude aid.", False, "flatsat"),
    ("H-SEN-03", "sensors", "Adafruit BMP280 pressure and temperature sensor, STEMMA QT, product 2651", 1, 9.95, "PiShop.us", "https://www.pishop.us/product/adafruit-bmp280-i2c-or-spi-barometric-pressure-altitude-sensor/", "VERIFIED", "In stock at PiShop. BMP280 is a barometric sensor, not a vacuum gauge. Use the chamber gauge for vacuum tests.", False, "flatsat"),
    ("H-SEN-04", "sensors", "Adafruit INA219 current and voltage sensor, STEMMA QT, product 904", 1, 9.95, "Adafruit", "https://www.adafruit.com/product/904", "VERIFIED", "In stock. Measures the 5 V rail.", False, "flatsat"),
    ("H-ADC-01", "adcs", "K&J Magnetics D84 neodymium disc magnet, 1/2 x 1/4 in, N42, passive magnetic ADCS", 2, 2.03, "K&J Magnetics", "https://www.kjmagnetics.com/d84-neodymium-disc-magnet", "VERIFIED", "In stock at $2.03 each for qty 1-9. One installed magnet plus one spare. Hysteresis-rod material is unpriced; see UNPRICED items.", False, "engineering_model"),
    ("H-HAR-01", "wiring", "Plusivo 22 AWG silicone hookup wire kit, six colors, with heat-shrink", 1, 16.95, "Plusivo", "https://www.plusivo.com/awg22-silicone-wire-kit/67-22-awg-hook-up-wire-kit-600v-tinned-stranded-silicone-wire-of-6-different-colors-x-23-ft-each.html", "VERIFIED", "Price shown on the Plusivo product page.", False, "flatsat"),
    ("H-SPR-01", "spares", "Spare Raspberry Pi Zero 2 W, SC1146", 1, 17.25, "PiShop.us", "https://www.pishop.us/product/raspberry-pi-zero-2-w/", "OUT_OF_STOCK", "Same out-of-stock preferred board as H-OBC-01. Margin buys one spare computer. If Zero 2 W remains unavailable, buy a second in-stock fallback only after logging the substitution.", False, "flatsat"),
    ("H-SPR-02", "spares", "Spare Raspberry Pi Camera Module 3 Standard", 1, 29.25, "PiShop.us", "https://www.pishop.us/product/raspberry-pi-camera-module-3/", "VERIFIED", "In stock. Margin buys one spare camera.", False, "flatsat"),
    ("H-SPR-03", "spares", "Spare Adafruit RFM96W LoRa transceiver breakout, 433 MHz, product 3073", 1, 19.95, "Adafruit", "https://www.adafruit.com/product/3073", "VERIFIED", "In stock. Margin buys one spare radio.", False, "flatsat"),
    ("H-SPR-04", "spares", "Spare KeepPower P1835J protected 18650 cells", 2, 9.99, "Illumn", "https://illumn.com/batteries/18650.html", "VERIFIED", "Add to Cart at $9.99. Two spare cells so a matched pair remains available.", False, "flatsat"),
    ("G-COM-01", "ground", "Raspberry Pi Pico W, ground LoRa controller", 1, 6.00, "PiShop.us", "https://www.pishop.us/product/raspberry-pi-pico-w/", "VERIFIED", "In stock. A laptop or desktop computer is assumed available and is not in this BOM.", False, "flatsat"),
    ("G-COM-02", "ground", "Adafruit RFM96W LoRa transceiver breakout, 433 MHz, product 3073, ground radio", 1, 19.95, "Adafruit", "https://www.adafruit.com/product/3073", "VERIFIED", "In stock. Must match the engineering-model radio part number.", False, "flatsat"),
    ("G-COM-03", "ground", "Adafruit uFL SMT antenna connector, product 1661, ground radio", 1, 0.75, "Adafruit", "https://www.adafruit.com/product/1661", "VERIFIED", "In stock.", False, "flatsat"),
    ("G-COM-04", "ground", "Adafruit SMA to uFL adapter cable, product 851, ground radio", 1, 3.95, "Adafruit", "https://www.adafruit.com/product/851", "VERIFIED", "In stock.", False, "flatsat"),
    ("G-COM-05", "ground", "Adafruit simple spring antenna, 433 MHz, product 4394, ground LoRa antenna", 1, 0.95, "Adafruit", "https://www.adafruit.com/product/4394", "VERIFIED", "In stock. Short-range matching antenna for the Pico/RFM96W pair.", False, "flatsat"),
    ("G-COM-06", "ground", "RTL-SDR Blog V3 R860 RTL2832U 1PPM TCXO SMA software-defined radio, dongle only", 1, 39.95, "RTL-SDR Blog", "https://www.rtl-sdr.com/store", "VERIFIED_RANGE_UPPER", "Store lists the V3 dongle only at $34.95-$39.95. Amazon USA warehouse in stock; Chinese worldwide warehouse in stock. Upper figure is budgeted. Used for receive and satellite survey, not as a transmitter.", False, "flatsat"),
    ("G-COM-07", "ground", "Arrow Antenna II split-boom satellite Yagi, 146/437-10BP", 1, 139.95, "GigaParts", "https://www.gigaparts.com/arrow-ii-dual-handheld-yagi.html", "ACCEPTING_BACKORDERS", "Listed at $139.95 with free shipping. Availability shown as Accepting Backorders. Dual-band handheld Yagi for 2 m and 70 cm survey and receive tests.", False, "engineering_model"),
    ("G-TST-01", "test", "Adafruit half-size breadboard with mounting holes, product 4539", 1, 5.00, "Adafruit", "https://www.adafruit.com/product/4539", "VERIFIED", "90 in stock.", False, "flatsat"),
    ("T-GEAR-01", "test", "Klein Tools MM325 digital multimeter", 1, 34.97, "Northern Tool", "https://www.northerntool.com/products/klein-tools-digital-multimeter-manual-600v-model-mm325-5900841", "VERIFIED", "Northern Tool lists the MM325 at $34.97. Store pickup shown at one location; shipping listed separately by the seller.", False, "flatsat"),
    ("T-GEAR-02", "test", "Adafruit Mini OLED USB-C power analyzer, product 6271", 1, 14.95, "Adafruit", "https://www.adafruit.com/product/6271", "VERIFIED", "In stock.", False, "flatsat"),
    ("T-GEAR-03", "test", "PINECIL V2 smart soldering iron", 1, 25.99, "PINE64", "https://pine64.com/product/pinecil-smart-mini-portable-soldering-iron", "VERIFIED", "In stock at the community price of $25.99.", False, "flatsat"),
    ("T-GEAR-04", "test", "Official Raspberry Pi 45W USB-C power supply, US plug", 1, 16.50, "Adafruit", "https://www.adafruit.com/product/6320", "VERIFIED", "51 in stock. Powers the Pinecil over USB-C PD and can bench-power USB loads. It is not the battery or solar emulator.", False, "flatsat"),
    ("T-GEAR-05", "test", "Adafruit lead-free rosin-core solder, 0.5 mm, 50 g, product 2473", 1, 12.50, "Adafruit", "https://www.adafruit.com/product/2473", "VERIFIED", "85 in stock.", False, "flatsat"),
    ("T-GEAR-06", "test", "Korad KA3005D 0-30 V, 0-5 A DC bench power supply", 1, 129.99, "Micro Soldering Supply", "https://microsolderingsupply.com/korad-ka3005d-dc-bench-power-supply-30v-5a", "VERIFIED", "Listed at $129.99, availability 10. Constant-current and constant-voltage modes can emulate a battery near 3.7 V or a solar input in the 6-24 V charger window, with a current limit.", False, "flatsat"),
    ("T-GEAR-07", "test", "VEVOR 3 gallon stainless vacuum chamber with 3.5 CFM pump", 1, 135.90, "FactoryPure", "https://factorypure.com/products/vevor-vacuum-chamber-with-pump-3-gallon-stainless-steel-degassing-kit-new", "VERIFIED", "Listed at $135.90, in stock, free shipping. Ultimate vacuum listed as 5 Pa. This is a hobby degassing chamber for vacuum-lite and outgassing checks, not a thermal-vacuum qualification facility.", False, "environmental"),
    ("O-CAM-01", "optional_camera", "Raspberry Pi HQ Camera Module, optional imaging upgrade", 1, 63.75, "SparkFun", "https://www.sparkfun.com/raspberry-pi-hq-camera-module.html", "VERIFIED", "SparkFun lists $63.75 and in stock. PiShop HQ Camera CS is $55.00 and out of stock. Adafruit 4561 is $55.00 and out of stock. Optional; excluded from the controlling total. Needs a lens.", True, "optional"),
    ("O-CAM-02", "optional_camera", "16 mm telephoto lens for Raspberry Pi HQ Camera", 1, 62.50, "PiShop.us", "https://www.pishop.us/product/16mm-telephoto-lens-for-raspberry-pi-hq-camera-cs/", "VERIFIED", "In stock at $62.50. Optional with O-CAM-01; excluded from the controlling total.", True, "optional"),
]

UNPRICED = [
    {
        "id": "U-ADC-01",
        "item": "HyMu 80 or equivalent hysteresis-rod material for passive magnetic ADCS",
        "status": "UNPRICED",
        "notes": "No usable US retail price was found. ESPI Metals lists Hy-Mu Rod 0.040 in by the foot with no price on the fetched page. Bulk mill listings and finished CubeSat rods are not a small-quantity retail quote. Do not invent a price. Magnets alone are the priced ADCS hardware.",
    },
    {
        "id": "U-BAL-01",
        "item": "Optional future high-altitude balloon kit, helium, and recovery gear",
        "status": "EXCLUDED",
        "notes": "Dropped from the controlling BOM. A balloon flight can be a later optional step, but the $425 Rocketman kit plus helium does not fit alongside the engineering-model test gear under the $2,000 cap.",
    },
]


def money(value: float) -> float:
    return round(value + 1e-9, 2)


def unit_text(unit: float) -> str:
    if abs(unit * 100 - round(unit * 100)) > 1e-9:
        return f"{unit:.3f}"
    return f"{unit:.2f}"


def landed(parts: float, vendor_count: int) -> dict[str, float]:
    shipping = money(vendor_count * SHIPPING_PER_VENDOR_USD)
    tax = money(parts * TAX_RATE)
    before = money(parts + shipping + tax)
    contingency = money(before * CONTINGENCY_RATE)
    total = money(before + contingency)
    return {
        "parts_usd": parts,
        "shipping_estimate_usd": shipping,
        "tax_estimate_usd": tax,
        "contingency_usd": contingency,
        "total_usd": total,
        "margin_usd": money(CAP_USD - total),
        "vendor_count": vendor_count,
    }


def main() -> None:
    running = 0.0
    out_rows = []
    controlling_vendors: set[str] = set()
    optional_vendors: set[str] = set()
    optional_parts = 0.0
    phase_parts = {"flatsat": 0.0, "engineering_model": 0.0, "environmental": 0.0, "optional": 0.0}

    for row in ROWS:
        ident, category, item, qty, unit, vendor, url, verification, notes, optional, phase = row
        extended = money(qty * unit)
        if optional:
            optional_parts = money(optional_parts + extended)
            optional_vendors.add(vendor)
            running_display = ""
        else:
            running = money(running + extended)
            controlling_vendors.add(vendor)
            running_display = f"{running:.2f}"
        phase_parts[phase] = money(phase_parts[phase] + extended)
        out_rows.append(
            {
                "id": ident,
                "category": category,
                "item": item,
                "quantity": qty,
                "unit_price_usd": unit_text(unit),
                "extended_usd": f"{extended:.2f}",
                "running_total_usd": running_display,
                "vendor": vendor,
                "source_url": url,
                "price_check_date": PRICE_CHECK_DATE,
                "verification": verification,
                "optional": "yes" if optional else "no",
                "phase": phase,
                "notes": notes,
            }
        )

    controlling = landed(running, len(controlling_vendors))
    if controlling["total_usd"] > CAP_USD:
        raise SystemExit(f"BOM total {controlling['total_usd']:.2f} exceeds cap {CAP_USD:.2f}")

    extra_optional_vendors = optional_vendors - controlling_vendors
    optional_with = landed(
        money(running + optional_parts),
        len(controlling_vendors) + len(extra_optional_vendors),
    )
    if optional_with["total_usd"] > CAP_USD:
        raise SystemExit(
            f"Optional camera total {optional_with['total_usd']:.2f} exceeds cap {CAP_USD:.2f}"
        )

    fieldnames = list(out_rows[0].keys())
    with BOM_PATH.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(out_rows)
        summaries = (
            ("SUM-PARTS", "Parts subtotal, controlling engineering-model lines only", controlling["parts_usd"], "CALCULATED"),
            ("SUM-SHIP", f"Shipping estimate, {controlling['vendor_count']} vendor orders at $15 each; not a carrier quote", controlling["shipping_estimate_usd"], "ESTIMATE"),
            ("SUM-TAX", "Sales-tax estimate at 8 percent of parts; actual tax depends on ship-to address", controlling["tax_estimate_usd"], "ESTIMATE"),
            ("SUM-CONT", "Contingency, 10 percent of parts plus shipping plus tax", controlling["contingency_usd"], "ESTIMATE"),
            ("SUM-TOTAL", "Hardware and parts total under the US$2,000 cap", controlling["total_usd"], "CALCULATED"),
            ("SUM-OPT-PARTS", "Optional HQ camera and 16 mm lens parts, excluded from the controlling total", optional_parts, "CALCULATED"),
            ("SUM-OPT-TOTAL", "Landed total if the optional HQ camera and lens are added", optional_with["total_usd"], "CALCULATED"),
        )
        for ident, item, amount, verification in summaries:
            writer.writerow(
                {
                    "id": ident,
                    "category": "summary",
                    "item": item,
                    "quantity": 1,
                    "unit_price_usd": f"{amount:.2f}",
                    "extended_usd": f"{amount:.2f}",
                    "running_total_usd": f"{amount:.2f}",
                    "vendor": "",
                    "source_url": "",
                    "price_check_date": PRICE_CHECK_DATE,
                    "verification": verification,
                    "optional": "yes" if ident.startswith("SUM-OPT") else "no",
                    "phase": "summary",
                    "notes": "Summary row. Not a purchased part.",
                }
            )

    payload = {
        "price_check_date": PRICE_CHECK_DATE,
        "scope": "1U CubeSat engineering model; not launch-qualified; no orbit claimed",
        "parts_usd": controlling["parts_usd"],
        "shipping_estimate_usd": controlling["shipping_estimate_usd"],
        "tax_estimate_usd": controlling["tax_estimate_usd"],
        "contingency_usd": controlling["contingency_usd"],
        "total_usd": controlling["total_usd"],
        "cap_usd": CAP_USD,
        "margin_usd": controlling["margin_usd"],
        "vendor_count": controlling["vendor_count"],
        "line_count": sum(1 for row in ROWS if not row[9]),
        "optional_parts_usd": optional_parts,
        "optional_total_usd": optional_with["total_usd"],
        "phase_parts_usd": phase_parts,
        "unpriced": UNPRICED,
    }
    SUMMARY_PATH.write_text(json.dumps(payload, indent=2) + "\n")
    print(
        "parts={parts_usd:.2f} shipping={shipping_estimate_usd:.2f} tax={tax_estimate_usd:.2f} "
        "contingency={contingency_usd:.2f} total={total_usd:.2f} optional_total={opt:.2f} "
        "vendors={vendor_count}".format(opt=optional_with["total_usd"], **controlling)
    )


if __name__ == "__main__":
    main()
