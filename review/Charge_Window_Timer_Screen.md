# EC-014 — Charger window timer and rearm screen

2026-12-11 · Paper evidence only, for CP-01–04, R10 and EPS-004.
A non-retriggerable timer ignores some edges **during** a pulse. It does not
by itself know whether the next edge has been debited or whether an old
grant was consumed. The timer is not the charger shutoff element, the
temperature window, or the lifetime allowance. Nothing here sets a charge
current or duration, releases a circuit or changes the frozen 6 V bus.

## Compare the exact parts, not the family names

| Exact study candidate | What public evidence supports | What prevents selection |
| --- | --- | --- |
| TI SN74LV221APWR (TSSOP-16) | [SCLS450H Rev H](https://www.ti.com/lit/ds/symlink/sn74lv221a.pdf), §§4–7 and package addendum: 2–5.5 V operating supply, -40 to 85 °C order code, non-retriggerable during the active pulse, overriding active-low clear, published power-up reset and Ioff behavior. RC sets width. | **Clear release can start a pulse** when A is low and B is high. Holding clear alone through reset is therefore insufficient. The RC nominal formula and typical plots are not worst-case bounds. §7.1 also warns about fast rail collapse with a charged timing capacitor; timing components, rail protections, and below-range behavior are open. Two channels on one chip are not independent. |
| Analog Devices LTC6993CS6-1#TRMPBF (TSOT-23-6) | [69931234 Rev F](https://www.analog.com/media/en/technical-documentation/data-sheets/ltc6993-6993-1-6993-2-6993-3-6993-4.pdf), pp. 1, 3–4, 11–15: 2.25–5.5 V, C grade 0 to 70 °C, **-1** is rising-edge non-retriggerable. The **-2 is retriggerable** and is not a purchasing fallback. Family supports programmed 1 µs–33.6 s; POR sequences OUT low initially. | No independent clear pin to terminate an active pulse; needs separate physical deny. DIV encodes polarity and time; changing code can change a pulse already in progress and active-low polarity comes up high after startup. SET faults change or can halt the oscillator. An unknown code, ordinary POR, or typical startup delay is not deny evidence. C grade only supports its own range; not a flight selection. |
| TI SN74LVC1G123DCUT (VSSOP-8) | [TI order page and datasheet](https://www.ti.com/product/SN74LVC1G123/part-details/SN74LVC1G123DCUT): 1.65–5.5 V and overriding clear, but explicitly retriggerable. | Reject as **sole maximum-duration authority**. An edge train can extend its pulse. Do not let price justify a part that misses this property. |

TI and Analog Devices candidates must run off a qualified logic rail, not
directly on 6 V. For the first paper topology, study the LV221A with positive
permission and a separate hard-deny path; do not release it or assume its
clear input is a safe recovery mechanism. The -1 variant is a comparison
for deterministic timebase and small footprint; it would still require
independent deny, higher temperature grade if needed, and qualified set
components/rail. This is not a decision to buy either part.

### Small-order sourcing, U.S. listings checked Dec 11

- **SN74LV221APWR:** [Mouser](https://www.mouser.com/en/ProductDetail/Texas-Instruments/SN74LV221APWR)
  cut tape $1.76 at 1, indexed stock; [DigiKey exact listing](https://www.digikey.com/en/products/detail/texas-instruments/SN74LV221APWR/3505258)
  did not establish normal stocked/small-order supply. Do not confuse its
  suggested marketplace equivalents with the exact part. TI's full reel is
  2,000, not the cut-tape minimum.
- **LTC6993CS6-1#TRMPBF:** [DigiKey TimerBlox table](https://www.digikey.com/es/product-highlight/l/linear-tech/ltc6993-timerblox)
  showed $4.85 for the exact code (displayed USD; quantity tier not confirmed
  there). The [U.S. exact cut-tape route](https://www.digikey.com/en/products/detail/analog-devices-inc/LTC6993CS6-1-TRMPBF/2404470)
  had conflicting cached availability/expected dates; recheck minimum and
  shipping date. [Mouser exact route](https://www.mouser.com/en/ProductDetail/Analog-Devices/LTC6993CS6-1TRMPBF?qs=hVkxg5c3xu8JQgIR7nvdnw%3D%3D)
  is a second listing, U.S. availability not confirmed.
- These are part-only observations, not qualified quotes, and exclude
  freight/tax, passives, rail supervisor and physical shutoff. Either small
  SMD package requires an appropriate PCB/adapter and inspection for a
  physical prototype; none is selected or priced here. Compare **complete**
  circuit costs after an independent-deny architecture is reviewable.

## Rearm and observable deny: required sequences

Treat SUPPLY_VALID, WINDOW_VALID, and FRESH_DEBIT as separate obligations,
not interchangeable logic flags. On power loss or a fault, allow **drops**
and the remaining pulse cannot be reused. A newly valid voltage or cleared
fault **never** constitutes a grant. No auto-retry and no token replenishment.

| Stimulus | Required response and evidence to close it |
| --- | --- |
| Logic rail ramp up or droop while the 6 V bus survives | Physical deny while any required rail or input is invalid; stable recovery remains denied. Sweep rail order plus brief droops that can reset only one device. Observe both command and actual independent current/status, not an OBC log alone. |
| Clear goes high while A low and B high, or a request is already held high at boot | Show no effective permit, including during any raw timer pulse. Do not clear deny based on stable supply alone; consume any old token, establish a known idle trigger and verify that no stale request is reused. |
| Repeated edges during **and after** the active window | No extension in the active window. An edge after timeout cannot start a new effective permit unless there is a separately committed new debit. Allow a missed/aborted request without a refund. |
| Fault clears while the raw pulse is still active | Force closed immediately and stay closed through recovery; a live raw-pulse output must not reopen the path. Deliverable evidence is the time between fault assertion and actual independent current reaching the future off-current limit. |
| Timing R/C or SET/DIV open or short; timer output held active | Fault may destroy the primary duration bound. Document corresponding electrical behavior or treat as unbounded; show another independent limit/deny or reject the design. A watchdog on the same failed clock is not sufficient. |
| Reports disagree, or commanded permit is low but current is detected | Distinguish raw timer state, logical command, and measured current. Report stuck-on or unobservable state as a fault, not “charge complete” or proof of zero current. Observer path must be assessed for shared power, reference, sensor and wiring faults. |
| CRC-correct stale journal returns after total power loss | Do not rearm from serial number or CRC alone: a stale valid pair is still possible. If a separate freshness source cannot establish a unique committed debit, lock out rather than reset the allowance. |

Any upper bound must cover at least the worst-case grant plus sensing and
isolation latency, residual charge after cutoff, and off-state or parasitic
charge between grants. As a review identity, charge during a bounded active
interval in mAh is at most upper current in mA times upper seconds divided
by 3,600; add any tail and off-path terms not already included. No usable
numeric bound exists until the independent physical path, pack envelope,
fault topology and actual timing tolerances are established. No bench
procedure is released by this paper screen.

### Evidence custody

TI SCLS450H retrieved and parsed 2026-12-11; SHA-256
`ca0820c9a65f05eb1c2b554fa28ba3235287dfa0453616e8ba8f8199886de1c0`.
The ADI Rev F document was checked in the manufacturer's indexed PDF;
direct and alternate-host retrieval both returned HTTP 503, so no ADI
hash is claimed. No PDFs committed. No controlled part, requirements,
budgets, schematic, firmware or G1 disposition changed.
