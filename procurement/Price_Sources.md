# Price sources — 30 December 2026

This register lists the pages used for the hobbyist BOM. A verified price means the cited page showed that price on the check date. Stock can change the same day.

| BOM ID | Source | Observed price | Verification |
|---|---|---:|---|
| H-STR-01 | https://www.prusa3d.com/product/prusament-petg-jet-black-1kg/?country=US&currency=usd | 25.49 | VERIFIED, in stock |
| H-STR-02 | https://www.onlinemetals.com/en/buy/aluminum/0-04-aluminum-sheet-6061-t6/pid/1240 | 10.59 for 12 x 12 in | VERIFIED, in stock |
| H-STR-03 | https://www.adafruit.com/product/4685 | 16.95 | VERIFIED, 47 in stock |
| H-OBC-01 | https://www.pishop.us/product/raspberry-pi-zero-2-w/ | 17.25 | VERIFIED price; stock not explicit on fetched page |
| H-OBC-02 | https://www.pishop.us/product/microsd-card-32-gb-class-10-blank/ | 13.95 | VERIFIED, in stock |
| H-CAM-01 | https://www.pishop.us/product/raspberry-pi-camera-module-3/ | 29.25 | VERIFIED, in stock |
| H-CAM-02 | https://www.pishop.us/product/raspberry-pi-zero-v1-3-camera-cable/ | 5.95 | VERIFIED, in stock |
| H-COM-01 / G-COM-02 | https://www.adafruit.com/product/3072 | 19.95 | VERIFIED, in stock |
| H-COM-02 / G-COM-03 | https://www.adafruit.com/product/1661 | 0.75 | VERIFIED, in stock |
| H-COM-03 / G-COM-04 | https://www.adafruit.com/product/851 | 3.95 | VERIFIED, in stock |
| H-COM-04 / G-COM-05 | https://www.digikey.com/en/products/detail/2j-antennas/2J0C15-915-C884G/22108776 | 6.29 | VERIFIED, 12 in stock |
| H-EPS-01 | https://www.waveshare.com/solar-power-manager-d.htm | 11.99–12.99 | VERIFIED range; BOM uses 12.99 |
| H-EPS-02 | https://illumn.com/batteries/18650.html | 9.99 | VERIFIED, Add to Cart shown |
| H-EPS-03 | https://www.digikey.com/en/products/detail/keystone-electronics/1049/2745670 | 6.35 | VERIFIED, in stock |
| H-EPS-04 | https://www.adafruit.com/product/261 | 0.75 | VERIFIED, in stock |
| H-SOL-01 | https://www.digikey.com/en/products/detail/anysolar-ltd/SM141K08L/9990463 | 7.233 at qty 10 | VERIFIED, 934 in stock |
| H-SOL-02 | https://www.digikey.com/en/products/detail/diotec-semiconductor/1N5819/13164178 | 0.185 at qty 10 | VERIFIED, in stock |
| H-SEN-01 | https://www.adafruit.com/product/4646 | 29.95 | VERIFIED, in stock |
| H-SEN-02 | https://www.adafruit.com/product/4415 | 29.95 | VERIFIED, in stock |
| H-SEN-03 | https://www.pishop.us/product/adafruit-bmp280-i2c-or-spi-barometric-pressure-altitude-sensor/ | 9.95 | VERIFIED, in stock |
| H-SEN-04 | https://www.adafruit.com/product/904 | 9.95 | VERIFIED, in stock |
| H-HAR-01 | https://www.plusivo.com/awg22-silicone-wire-kit/67-22-awg-hook-up-wire-kit-600v-tinned-stranded-silicone-wire-of-6-different-colors-x-23-ft-each.html | 16.95 | VERIFIED on product page |
| G-COM-01 | https://www.pishop.us/product/raspberry-pi-pico-w/ | 6.00 | VERIFIED, in stock |
| G-TST-01 | https://www.adafruit.com/product/4539 | 5.00 | VERIFIED, 90 in stock |
| T-GEAR-01 | https://www.kleintools.com/catalog/multimeters/digital-multimeter-manual-ranging-600v-0 and Home Depot listing | 34.98 budgeted | PRICE_PAGE_UNVERIFIED; Klein page confirms identity, Home Depot fetch timed out |
| T-GEAR-02 | https://www.adafruit.com/product/6271 | 14.95 | VERIFIED, in stock |
| T-GEAR-03 | https://pine64.com/product/pinecil-smart-mini-portable-soldering-iron | 25.99 | VERIFIED, in stock |
| T-GEAR-04 | https://www.adafruit.com/product/6320 | 16.50 | VERIFIED, 51 in stock |
| T-GEAR-05 | https://www.adafruit.com/product/2473 | 12.50 | VERIFIED, 85 in stock |
| B-FLT-01 | https://www.the-rocketman.com/products/hab-kit-complete-package | 425.00 | VERIFIED for the 600 g option |

## Could not verify

- Klein MM325 selling price on the Home Depot product page.
- Live helium price. Local cylinder prices vary; no national quote is used.
- Actual shipping charges and sales tax.
- Pi Zero 2 W stock on the PiShop page that was fetched.
- Whether DigiKey will apply the quantity-10 solar-cell price to a 24-piece order in the cart. The published break is quantity 10 at US$7.233.

## Rejected as outside the cap or unnecessary

- Aphelion 1U structure, listed at US$950: https://www.aphelionorbitals.com/store/1u-cubesat-structure
- Blackwing Sparrow 1U chassis, listed at US$1,000–1,500: https://blackwingspace.com/shop/sparrow-1u
- Earlier commercial ISISPACE/GomSpace stack, preserved in the Revision A BOM copy

Those metal frames can be reconsidered only if the rest of the BOM is reduced and a new total still fits under US$2,000. They are not required for the balloon and bench mission.
