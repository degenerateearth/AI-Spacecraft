#!/usr/bin/env python3
"""Build a preliminary PA cavity trade from the current controlled schedule."""

import argparse
import csv
from decimal import Decimal
from io import StringIO
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "harness_pa_cavity_trade.csv"
SCHEDULE = HERE / "harness_schedule.csv"
D = Decimal

P = "55A0111-24-2"
N = "55A0111-24-0"
S = "55A0111-26-9"
G = "55A0111-26-0"
OLD = "SPHD-001T-P0.5"
SMALL = "SPHD-002T-P0.5"
PA = "PAP-"
POWER = {P: "55A0811-24-2", N: "55A0811-24-0"}
SOLAR = ("SOL_X_POS", "SOL_X_NEG", "SOL_Y_POS", "SOL_Y_NEG", "SOL_Z_NEG")


def flight_map():
    result = {
        "HAR-FLT-001": [("BAT_POS_A", P), ("BAT_POS_B", P), ("BAT_NEG_A", N),
                        ("BAT_NEG_B", N), ("BAT_NTC_HI", S), ("BAT_NTC_RET", G)],
    }
    for index, face in enumerate(SOLAR, start=2):
        result[f"HAR-FLT-{index:03d}"] = [
            (f"{face}_PV_POS", P), (f"{face}_PV_NEG", N),
            (f"{face}_RTD_HI", S), (f"{face}_RTD_RET", G),
        ]
    for index in range(7, 10):
        channel = index - 6
        result[f"HAR-FLT-{index:03d}"] = [
            (f"INHIBIT_{channel}_CONTACT", S), (f"INHIBIT_{channel}_RETURN", G),
        ]
    return result


def inventories(rows):
    """Require an exact match to the design assumptions; reject schedule drift."""
    known = flight_map()
    seen = set()
    output = []
    power_length_m = D("0")
    for row in rows:
        jid = row["harness_id"]
        ends = [key for key in ("a", "b") if row[f"connector_{key}"].startswith(PA)]
        if not ends:
            if jid in known or jid == "HAR-GSE-001":
                raise ValueError(f"{jid}: expected PA endpoint")
            continue
        if jid in seen or len(ends) != 1 or row["quantity"] != "1":
            raise ValueError(f"{jid}: repeated or unsupported PA endpoint")
        seen.add(jid)
        end = ends[0]
        if jid == "HAR-GSE-001":
            if end != "a" or row["circuits"] != "10" or not row["connector_a"].startswith("PAP-10V-S / "):
                raise ValueError(f"{jid}: expected a 10-way ground service connector")
            if row["wire_or_cable"] != f"{S} and {G}":
                raise ValueError(f"{jid}: service wire family changed")
            for cavity in range(1, 11):
                output.append((jid, "ground", end, cavity, "SEE_FAB_MAP",
                               "", OLD, "", "", "CAVITY_WIRE_ASSIGNMENT_OPEN"))
            continue
        pins = known.get(jid)
        if (pins is None or end != "b" or row["circuits"] != str(len(pins))
                or not row["connector_b"].startswith(f"PAP-{len(pins):02d}V-S / ")):
            raise ValueError(f"{jid}: PA cavity map no longer matches the schedule")
        counts = {}
        for _, wire in pins:
            counts[wire] = counts.get(wire, 0) + 1
        wanted = {f"{wire} x{count}" for wire, count in counts.items()}
        scheduled = [part.strip() for part in row["wire_or_cable"].split(";")]
        if wanted != set(scheduled) or len(wanted) != len(scheduled):
            raise ValueError(f"{jid}: flight wire inventory changed")
        length = D(row["cut_length_allocation_mm"])
        if not length.is_finite() or length <= 0:
            raise ValueError(f"{jid}: invalid allocated length")
        for cavity, (signal, wire) in enumerate(pins, start=1):
            if wire in POWER:
                candidate = (POWER[wire], OLD, "POWER_PAPER_ONLY")
                power_length_m += length / 1000
            else:
                candidate = (wire, SMALL, "SIGNAL_PAPER_ONLY_0.002_MM_MARGIN")
            output.append((jid, "flight", end, cavity, signal, wire, OLD, *candidate))
    if seen != {*known, "HAR-GSE-001"}:
        raise ValueError("expected all nine flight PA harnesses and ground service")
    return output, power_length_m


def render(rows):
    text = StringIO()
    writer = csv.writer(text, lineterminator="\n")
    writer.writerow(("harness_id", "use", "pa_endpoint", "cavity", "net",
                     "baseline_wire", "baseline_contact", "candidate_wire",
                     "candidate_contact", "disposition"))
    writer.writerows(rows)
    return text.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    with SCHEDULE.open(newline="", encoding="utf-8") as stream:
        rows, length = inventories(csv.DictReader(stream))
    result = render(rows)
    if args.write:
        OUTPUT.write_bytes(result.encode("utf-8"))
    elif args.check and OUTPUT.read_bytes() != result.encode("utf-8"):
        parser.exit(1, "stale PA cavity trade output\n")
    elif not args.check:
        print(result, end="")
    power = sum(r[-1] == "POWER_PAPER_ONLY" for r in rows)
    signal = sum(r[-1].startswith("SIGNAL_") for r in rows)
    ground = sum(r[1] == "ground" for r in rows)
    if args.check or args.write:
        delta = D("0.30") * D("453.59237") / D("304.8") * length
        print(f"{power} power, {signal} signal, {ground} ground PA cavities; "
              f"{length:.2f} m power allocation, {delta:.2f} g wire-only delta")


if __name__ == "__main__":
    main()
