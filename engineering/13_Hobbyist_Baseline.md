# D1-EM-001 — 1U engineering-model baseline

Revision EM | 2026-12-30  
Status: **DESIGN BASELINE FOR A US$2,000 ENGINEERING MODEL / NOT BUILT**

This is the current purchasing baseline. Earlier Revision A and BIRDS-derived records remain in the repository as history. They are not the purchasing baseline.

The article is a **minimal orbit-representative 1U CubeSat engineering model**. It is not launch-qualified. No orbit is claimed.

## Mission that fits US$2,000

Build and test a 1U-class engineering model that can photograph a distant scene, store the image, return health telemetry, demonstrate charging and inhibits, and survive environmental-lite checks.

Success for this baseline:

1. FlatSat boots, logs health, captures images, and exchanges 433 MHz packets.
2. The integrated engineering model repeats those functions in the printed 1U-class frame, with solar charging, inhibit switches, and passive magnets installed.
3. Vacuum-lite, thermal-lite, and basic vibration checks are recorded.
4. Ground sample distance, mass estimate, and as-built measurements are written down.

A one-year LEO mission, selected-location targeting, CDS compliance, and a printed orbital photograph are not success criteria for this budget.

## Architecture

```text
Solar cells, 2S2P per face, six faces
        |
   blocking diodes
        |
Waveshare Solar Power Manager (D) -- 1S2P 18650 pack
        |                         DS18B20 on the pack
        |                         RBF / battery inhibit switch
     5 V rail -- INA219 -- Raspberry Pi Zero 2 W
                                |   (Pi 4 used for FlatSat while Zero 2 W is out of stock)
                +---------------+----------------+
                |               |                |
         Camera Module 3   RFM96W LoRa     I2C sensors
                           radio inhibit   BNO055, BMP280, PA1010D
                                |
                         433 MHz spring
                                |
              Pico W + RFM96W local receiver
              RTL-SDR + 146/437 Yagi survey station
                                |
                    D84 magnets; hysteresis rods unpriced
```

The frame is a printed PETG 1U-class box, about 100 x 100 x 113.5 mm, with aluminum closeout panels. It is a packaging choice so the experiment stays recognizable. It is not claimed to meet the CubeSat Design Specification or a deployer ICD.

Commercial CDS frames do not fit this cap: Aphelion lists a 1U structure at US$950, and Blackwing lists the Sparrow 1U at US$1,000–1,500. Either frame would consume about half the cap or more before avionics.

## Selected parts

Every purchased line, price, and source is in [`procurement/BOM.csv`](../procurement/BOM.csv).

| Function | Selection | Why it fits |
|---|---|---|
| Structure | Printed PETG frame, 6061-T6 closeout sheet, M3 nylon hardware | Metal commercial 1U frames alone cost US$950–1,500 |
| Computer | Raspberry Pi Zero 2 W preferred; Pi 4 2 GB for FlatSat while the Zero is out of stock | Camera support and local storage. Zero 2 W was out of stock at PiShop, Adafruit, and SparkFun on 2026-12-30 |
| Camera | Camera Module 3 Standard; optional HQ camera and 16 mm lens | Module 3 is in stock. HQ improves geometric sampling if purchased later |
| Power | Waveshare Solar Power Manager (D), two KeepPower protected 18650 cells in parallel, DS18B20 on the pack | 3.7 V charger matches the cells. Firmware must stop charging at or below 0 °C |
| Solar | 24 ANYSOLAR SM141K08L cells, four per face as 2S2P | Two series cells put the string inside the charger's 6–24 V input |
| Radio | Adafruit RFM96W, 433 MHz, spring antenna | Orbit-representative amateur-band local link. Bench TX is Part 15 only |
| ADCS | Two K&J D84 magnets | Minimal passive magnetic hardware. Hysteresis rods are unpriced |
| Inhibits | Two SPDT slide switches | Battery/RBF inhibit and radio inhibit for the engineering model |
| Sensors | BNO055, BMP280, PA1010D, INA219 | Health, rotation, pressure, and rail current |
| Ground | Pico W plus RFM96W, RTL-SDR Blog V3, Arrow 146/437-10BP Yagi | Local LoRa pair plus a receive/survey station |
| Test | Korad KA3005D, Klein MM325, vacuum chamber | Bench supply can emulate battery or solar input. Chamber is vacuum-lite only |

## Power and solar, screening only

Each SM141K08L cell is listed by DigiKey at 246 mW and 4.46 V at maximum power. Four cells per face as 2S2P give about 0.98 W on a fully sunlit face, before wiring and temperature losses. Six faces do not all see the Sun at once.

The Pi, camera, radio, and sensors will draw more than one shaded face can supply. The battery is the energy source. Solar is included to demonstrate charging. This is not an orbital energy-balance claim.

Two 3500 mAh cells in parallel store about 25.9 Wh at 3.7 V nominal. Duty-cycle the camera and radio.

The Korad KA3005D can stand in for the battery near 3.7 V, or for a solar input inside the 6–24 V charger window, with a current limit. The USB-C Pi supply remains only a USB and Pinecil source.

## Battery cold-charge protection

Charging Li-ion at or below 0 °C can plate lithium. The Waveshare (D) page lists overheat protection and does not document a low-temperature charge cutoff. The DS18B20 is mounted on the pack. Firmware must inhibit charging when the pack is at or below 0 °C, with a small margin such as 5 °C until the as-built sensor offset is measured. Eclipse-like cold on a later orbital article would use the same rule.

## Radio and imaging limits

The RFM96W is a 433 MHz LoRa module. Adafruit describes about 2 km with simple antennas and longer range with better antennas and settings. Range, packet loss, Doppler, and image downlink rate are untested.

Full images stay on the microSD card. The radio is for health telemetry and small thumbnails.

Camera Module 3 autofocuses. Lock focus at infinity for distant scenes. Geometric GSD figures are in [16_Imaging_GSD.md](16_Imaging_GSD.md).

## ADCS

Passive magnetic stabilization is restored in minimal form: D84 magnets are purchased. Hysteresis-rod material remains unpriced because no usable US retail price was found. Until rods are obtained and the dipole is measured, pointing performance is not claimed. The BNO055 logs rotation; it does not close an active pointing loop.

## Mass estimate

Mass is unmeasured. The estimate below is for planning only. Datasheet masses are used where the seller or manufacturer published them. Other rows are marked estimate or unknown.

| Item | Mass | Basis |
|---|---:|---|
| Pi Zero 2 W | 10.0 g | Adafruit product 5291 |
| Camera Module 3 | 4 g | Raspberry Pi camera documentation |
| RFM96W breakout | 3.1 g | Adafruit product 3073 |
| PA1010D | 5.0 g | Adafruit product 4415 |
| Two D84 magnets | 12.06 g | K&J lists 6.03 g each |
| 12 x 12 in 0.04 in 6061 sheet | 259 g | OnlineMetals lists 0.57 lb; only cut panels are used |
| Two 18650 cells | unknown | Illumn page does not list cell mass; weigh as-built |
| Printed PETG frame, decks, bracket | unknown | Depends on print settings; weigh as-built |
| Remaining boards, cells, harness, solar cells | unknown | Weigh as-built |
| CDS 1U mass limit, for later comparison only | 1.33 kg | Common 1U limit; this model is not claimed to meet CDS |

Record the as-built mass before any later balloon or launch discussion. A 1U package is about 10 x 10 cm, so mass also matters if a future optional balloon flight is considered.

## What this baseline does not claim

- CubeSat dispenser compliance or CDS rails
- orbital thermal, radiation, or vacuum survival
- a licensed space radio
- a NOAA remote-sensing authorization
- measured mass, power, or link margin
- any hardware test

Those claims need purchase, build, and test, and orbit needs a separate budget.
