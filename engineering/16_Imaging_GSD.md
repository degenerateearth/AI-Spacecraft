# D1-EM-004 — Imaging geometry and ground sample distance

Revision EM | 2026-12-30  
Status: **CALCULATED FROM PUBLISHED SENSOR FIGURES / NOT MEASURED**

These are geometric sampling figures. They are not demonstrated resolution. Atmosphere, focus, motion, and compression will make real images worse.

Sources: Raspberry Pi camera documentation, https://www.raspberrypi.com/documentation/accessories/camera.html, and the PiShop Camera Module 3 and 16 mm lens pages.

## Camera Module 3 Standard

| Quantity | Value | Basis |
|---|---|---|
| Sensor | Sony IMX708 | Raspberry Pi documentation |
| Image area | 6.45 × 3.63 mm | Raspberry Pi documentation |
| Pixel size | 1.4 µm | Raspberry Pi documentation |
| Still resolution | 4608 × 2592 | Raspberry Pi documentation |
| Focal length | 4.74 mm | Raspberry Pi documentation |
| Official horizontal FOV | 66° | Raspberry Pi documentation |
| Focus | Motorized autofocus, about 10 cm to infinity | Lock at infinity for distant scenes |

Pinhole GSD uses `altitude × pixel pitch / focal length`.

| Altitude | GSD | Horizontal swath at 4608 pixels |
|---|---:|---:|
| 475 km | 140 m/pixel | 646 km |
| 500 km | 148 m/pixel | 680 km |

From 500 km, 148 m/pixel is enough for a recognizable Earth disk or large coastline, not for selected-site detail.

## Optional HQ camera with 16 mm lens

| Quantity | Value | Basis |
|---|---|---|
| Sensor | Sony IMX477 | Raspberry Pi documentation |
| Image area | 6.287 × 4.712 mm | Raspberry Pi documentation |
| Pixel size | 1.55 µm | Raspberry Pi documentation |
| Still resolution | 4056 × 3040 | Raspberry Pi documentation |
| Focal length | 16 mm | PiShop lens page |
| Focus | Manual | Lens is manual focus |

| Altitude | GSD | Horizontal swath at 4056 pixels |
|---|---:|---:|
| 475 km | 46 m/pixel | 187 km |
| 500 km | 48 m/pixel | 196 km |

The HQ camera is optional and is not in the controlling total. PiShop and Adafruit listed the HQ camera out of stock on 2026-12-30. SparkFun listed it in stock at US$63.75. The 16 mm lens was in stock at PiShop at US$62.50.

## Focus lock

Camera Module 3 autofocus is useful on the bench and for nearby targets. Distant Earth-like scenes should use a locked infinity focus so the lens does not hunt. Record the lock method with the image logs.
