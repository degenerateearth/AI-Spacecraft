import unittest

from charge_tail_bound import FIELDS, assess


class ChargeTailBoundTests(unittest.TestCase):
    def setUp(self):
        # Deliberately synthetic numbers: not a CubeSat allocation or limit.
        self.synthetic = dict(zip(FIELDS, (6, 9, 40, 81, 8, 20, 3, 7, 172)))

    def test_rounds_indirect_up_and_charges_full_leakage_interval(self):
        result = assess(self.synthetic)
        self.assertEqual(result, {
            "result": "WITHIN_STATED_ALLOCATION", "delay_nC": 54,
            "direct_nC": 40, "indirect_nC": 11, "sustained_nC": 60,
            "uncertainty_nC": 7, "total_nC": 172,
        })

    def test_one_nc_over_is_not_within_allocation(self):
        self.synthetic["allocated_limit_nC"] -= 1
        self.assertEqual(assess(self.synthetic)["result"], "EXCEEDS_STATED_ALLOCATION")

    def test_each_missing_bound_prevents_a_pass(self):
        for key in FIELDS:
            with self.subTest(key=key):
                self.assertEqual(assess({**self.synthetic, key: None}),
                                 {"result": "UNBOUNDED_FROM_RECORD", "unknown": [key]})

    def test_no_negative_current_credit_or_invalid_voltage(self):
        for key, value in (("post_cut_total_positive_uA", -1),
                           ("boundary_min_mV", 0), ("allocated_limit_nC", True),
                           ("direct_unreplenished_reservoir_nC", 0.1)):
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                assess({**self.synthetic, key: value})

    def test_sustained_duration_must_be_bounded(self):
        self.synthetic["deny_interval_ms"] = None
        self.assertEqual(assess(self.synthetic)["result"], "UNBOUNDED_FROM_RECORD")

    def test_all_open_is_not_zero(self):
        self.assertEqual(assess(dict.fromkeys(FIELDS))["unknown"], list(FIELDS))
