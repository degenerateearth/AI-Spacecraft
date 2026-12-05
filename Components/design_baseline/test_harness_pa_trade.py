import csv
from collections import Counter
from copy import deepcopy
from decimal import Decimal
import unittest

from screen_harness_pa_trade import OUTPUT, SCHEDULE, inventories, render


class HarnessTradeTests(unittest.TestCase):
    def setUp(self):
        with SCHEDULE.open(newline="", encoding="utf-8") as stream:
            self.schedule = list(csv.DictReader(stream))

    def test_canonical_reproduction_and_scope(self):
        rows, length = inventories(self.schedule)
        self.assertEqual(render(rows).encode("utf-8"), OUTPUT.read_bytes())
        self.assertEqual(length, Decimal("2.40"))
        self.assertEqual(len({(r[0], r[2], r[3]) for r in rows}), 42)
        self.assertEqual(Counter(r[-1] for r in rows), {
            "POWER_PAPER_ONLY": 14, "SIGNAL_PAPER_ONLY_0.002_MM_MARGIN": 18,
            "CAVITY_WIRE_ASSIGNMENT_OPEN": 10,
        })
        for row in rows:
            self.assertNotIn(row[0], {"HAR-FLT-010", "HAR-FLT-011"})
            if row[1] == "ground":
                self.assertEqual(row[7:9], ("", ""))

    def test_reject_missing_duplicate_moved_and_changed_inputs(self):
        for mode in ("omit", "duplicate", "move", "swap"):
            altered = deepcopy(self.schedule)
            if mode == "omit":
                del altered[0]
            elif mode == "duplicate":
                altered.append(altered[0])
            elif mode == "move":
                altered[0]["connector_a"], altered[0]["connector_b"] = (
                    altered[0]["connector_b"], altered[0]["connector_a"])
            else:
                altered[0]["wire_or_cable"] = altered[0]["wire_or_cable"].replace(
                    "55A0111-24-2", "55A0811-24-2")
            with self.subTest(mutation=mode), self.assertRaises(ValueError):
                inventories(altered)


if __name__ == "__main__":
    unittest.main()
