# D1-HOB-001 — Hobbyist 1U-class baseline

Revision H | 2026-12-30  
Status: **DESIGN BASELINE FOR A US$2,000 HARDWARE BUILD / NOT BUILT**

This is the current spacecraft baseline. Earlier Revision A and BIRDS-derived records remain in the repository as history. They are not the purchasing baseline.

## Mission that fits US$2,000

Capture a recognizable photograph of Earth, store it, and return health telemetry to a ground receiver. The first real flight is a high-altitude balloon. Orbit is a later, separately funded step.

Success for this baseline:

1. The payload boots, logs health, and stores camera images on the bench.
2. The ground radio receives those health packets.
3. On a balloon flight, the camera returns at least one image in which Earth, horizon, or Earth curvature is recognizable.
4. The payload is recovered and the stored images are reconstructed on the ground computer.

A one-year LEO mission, selected-location targeting, and a printed orbital photograph are not success criteria for this budget.

## Architecture

```text
Solar cells, 2S2P per face, six faces
        |
   blocking diodes
        |
Waveshare Solar Power Manager (D) -- 1S2P 18650 pack
        |
     5 V rail -- INA219 -- Raspberry Pi Zero 2 W
                                |
                +---------------+----------------+
                |               |                |
         Camera Module 3   RFM95W LoRa     I2C sensors
                                           BNO055, BMP280, PA1010D
                                |
                         915 MHz whip
                                |
                    Pico W + RFM95W ground receiver
```

The frame is a printed PETG 1U-class box, about 100 x 100 x 113.5 mm, with aluminum closeout panels. It is a packaging choice so the experiment stays recognizable. It is not claimed to meet the CubeSat Design Specification or a deployer ICD.

## Selected parts

Every purchased line, price, and source is in [`procurement/BOM.csv`](../procurement/BOM.csv).

| Function | Selection | Why it fits |
|---|---|---|
| Structure | Printed PETG frame, 6061-T6 closeout sheet, M3 nylon hardware | Metal commercial 1U frames alone cost US$950–1,500 |
| Computer | Raspberry Pi Zero 2 W, 32 GB microSD | Camera support, local storage, low cost |
| Camera | Camera Module 3 Standard, 75 degree diagonal field of view | Current purchasable camera; enough for a recognizable Earth or horizon image |
| Power | Waveshare Solar Power Manager (D), two KeepPower protected 18650 cells in parallel | 3.7 V charger matches the cells; protection is on the cells and the board |
| Solar | 24 ANYSOLAR SM141K08L cells, four per face as 2S2P | Two series cells put the string inside the charger's 6–24 V input |
| Radio | Adafruit RFM95W, 915 MHz, SMA whip | Purchasable LoRa pair for bench and balloon tests |
| Sensors | BNO055, BMP280, PA1010D, INA219 | Health, rotation, pressure altitude, and rail current |
| Ground | Pico W plus a second RFM95W | Matching receiver; laptop assumed owned |
| ADCS | None | Balloon and bench tests do not need orbital pointing |

## Power and solar, screening only

Each SM141K08L cell is listed by DigiKey at 246 mW and 4.46 V at maximum power. Four cells per face as 2S2P give about 0.98 W on a fully sunlit face, before wiring and temperature losses. Six faces do not all see the Sun at once.

The Pi Zero 2 W, camera, radio, and sensors will draw more than one shaded face can supply. The battery is the flight energy source. Solar is included to demonstrate charging and to extend a daylight bench or balloon run. This is not an orbital energy-balance claim.

Two 3500 mAh cells in parallel store about 25.9 Wh at 3.7 V nominal. A balloon flight of a few hours is the intended load. Continuous full-power operation is not the operating plan. Duty-cycle the camera and radio.

## Radio and imaging limits

The RFM95W is a 915 MHz LoRa module. Adafruit describes about 2 km with simple antennas and longer range with better antennas and settings. A balloon link can work with line of sight, but range, packet loss, and image downlink rate are untested.

Full 12 MP images stay on the microSD card. The radio is for health telemetry and small thumbnails. After recovery, the card is the image archive.

The PA1010D datasheet lists a maximum altitude of 18,000 m. A 600 g balloon kit is advertised to burst near 95,000 ft, about 29 km. GPS may stop being a reliable tracker above 18 km. Pressure altitude and the LoRa beacon are the backup. Do not treat GPS as guaranteed for the whole flight.

## ADCS

No magnet, reaction wheel, or pointing mode is included. The earlier passive magnetic design is preserved as history and is not part of this build. Image success depends on taking many frames and keeping the ones that show Earth.

## What this baseline does not claim

- CubeSat dispenser compliance
- orbital thermal, radiation, or vacuum survival
- a licensed space radio
- a NOAA remote-sensing authorization
- measured mass, power, or link margin
- any hardware test

Those claims need purchase, build, and test, and orbit needs a separate budget.
