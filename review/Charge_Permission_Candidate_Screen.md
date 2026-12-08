# EC-011: Charge-permission component and common-cause screen

Paper study for [EC-010](Charge_Permission_Trade.md), CP-01–04, R10 and EPS-004.
The frozen D1-EPS-001 charger bus is nominally 6.0 V from the LTC3119.
This screen does not choose a part, alter the frozen architecture, size
thresholds, allocate a power budget, or release wiring or firmware.

| Function and exact candidate | Source-backed result | Disposition |
| --- | --- | --- |
| Window detection: TI TPS3700DDCR | TPS3700 SBVS187G, §6.5 and §7.4: 1.8–18 V recommended VDD, 400 mV nominal comparator threshold, open-drain outputs. §7.4.2 distinguishes the two outputs during undervoltage; below POR the electrical table does not guarantee valid outputs. | Candidate for a window, not a permit generator. Reject a pulled-up open-drain-only enable as proof of fail-closed behavior while the detector rail is absent or collapsing. |
| Series charger input interruption: TI TPS22917DBVR | TPS22917 Rev. B, recommended operating conditions and §9.4: specified upper operating input is 5.5 V even though it includes reverse-current blocking. | Reject directly on the frozen 6.0 V charger bus. Do not use absolute maximum as an operating limit, or move it to another node without a new trade. |
| Wider voltage input interrupt: TI TPS259470ARPWR | TPS25947 SLVSFC9C, device comparison and §§8.3, 8.5: 2.7–23 V recommended input, reverse-current blocking and nonzero leakage. The A option automatically retries specified internal faults. | Voltage-range candidate only. Auto-retry is not an independent non-retriggerable grant. Verify that external deny holds across power/fault recovery; actual voltage headroom, parasitic paths, rail budget and a stuck-on series element remain open. |
| Durable store: Infineon FM24CL64B-GTR | FM24CL64B 001-84458 Rev. *K: 2.7–3.65 V, byte-by-byte writes, WP high protects writes but WP internally pulls down. Power-cycle table: minimum 1 ms before first START following VDD(min), and 30 µs/V minimum ramp-time parameter. | Candidate journal medium only. Neither completed individual bytes nor high endurance imply atomic multi-byte commits or detectable rollback. Do not depend on a floating WP or an unqualified 3.3 V rail. Recheck device availability, retention/endurance and radiation suitability. |

## Common-cause cases to close before a design release

These are design review checks and future acceptance needs. No energization,
bench fault injection or physical validation was performed.

| Case | Why multiplying the number of devices does not close it | Required discriminating evidence |
| --- | --- | --- |
| Detector supply absent while actuator logic or the external pull-up is alive | A permissive level can survive on a separate rail; an unpowered detector output is not a valid window judgment | Power-state table covering every logic and charge-bus ordering; explicit deenergized deny from an independent route, and measured loss-of-power response on a future released assembly |
| Shared thermistor/return or reference fault affects both windows | Two thresholds can be fooled by the same open or short if inputs share a reference or return | Independent sensor/reference/return analysis and a single-fault matrix including shared connector, rail and return faults; define measured off-current acceptance separately |
| Series element stuck conducting or charger current enters through a different path | Reverse-current blocking is directional, is not galvanic isolation, and has nonzero leakage; status alone is not an off-current measurement | All-direction current-path inventory including external-charge and instrumentation paths; verify separate cutoff behavior and residual current versus the future pack envelope |
| Brownout at any byte or acknowledgment of a debit | An I²C record may contain bytes written before reset even without a completed high-level transaction | Demonstrate that no partial record can issue a permit; test replay of an intact stale record in addition to blank/corrupt storage; identify an independently valid freshness mechanism or lock out |
| eFuse auto-retry or local timer rearmed while a previous request is high | A persistent request or internal fault clearing can resume work with no new debit if the gate behaves like an ordinary enable | Trace reset and fault-clear transitions across grant, watchdog/timer and enable domains; require exactly one bounded hardware grant or no grant per debit before setting a pack limit |
| Charge status changes with sensor invalid or stored allowance unknown | Charger I/O reports its local state, not a proof of supervisory validity or zero current | Separate observable deny cause and grant state from charge/status and independent current evidence |

## Evidence custody

The three TI documents below were retrieved on 2026-12-08,
parsed as PDFs, and hashed. Hashes describe the retrieved copies only.
No PDFs were added to the controlled archive or substituted for
existing exact harness evidence.

| Manufacturer source | SHA-256 of retrieved bytes |
| --- | --- |
| [TI TPS3700 SBVS187G](https://www.ti.com/lit/ds/symlink/tps3700.pdf) | `3bb7daed20b154bf22ded78e23269c6437eb587400b89bce0f543813df94ebf0` |
| [TI TPS22917 Rev. B](https://www.ti.com/lit/ds/symlink/tps22917.pdf) | `9e428109074d48937f40f0d93237440cfaef04f8fa2d7852ae61d8fa7728ddf3` |
| [TI TPS25947 SLVSFC9C](https://www.ti.com/lit/ds/symlink/tps25947.pdf) | `8f96de389903091650d4f462dcfad3210071c3ae7093623a7978f34baf8a65b4` |
| [Infineon FM24CL64B 001-84458 Rev. *K](https://www.infineon.com/assets/row/public/documents/10/49/infineon-fm24cl64b-64-kbit-8-k-8-serial-i2c-f-ram-datasheet-en.pdf) | Manufacturer PDF indexed and readable; direct download produced no bytes. No hash claimed. |

Advance a non-retriggerable independent grant review and a persistence
freshness trade. If no valid state is available, retain lockout. The pack
envelope, actual bus transient bounds, failure independence and the project
harness evidence remain open. This does not close R10, EPS-004 or G1.
