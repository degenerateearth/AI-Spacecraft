import unittest

from charge_allowance_model import State, explore


class AllowanceTests(unittest.TestCase):
    def test_reachable_graph(self):
        for allowance in range(9):
            with self.subTest(allowance=allowance):
                states, edges = explore(allowance)
                self.assertGreater(states, 1)
                self.assertEqual(edges, states * 10)

    def test_reset_before_and_after_enable_consumes_reservation(self):
        start = State(2).step("commit_reservation")
        for before in (start, start.step("enable")):
            for event in ("power_loss", "ts_fault", "local_fault", "obc_reset", "lease_expired"):
                with self.subTest(armed=before.armed, event=event):
                    after = before.step(event)
                    self.assertEqual(after.left, 1)
                    self.assertEqual(after.step("enable").step("deliver"), after)

    def test_ambiguous_storage_cannot_recover_by_reset(self):
        for event in ("store_interrupted", "ambiguous_store"):
            state = State(3).step("commit_reservation").step(event)
            self.assertFalse(state.readable)
            for retry in ("power_loss", "commit_reservation", "enable", "deliver"):
                self.assertEqual(state.step(retry), state)

    def test_delivery_cannot_be_repeated_without_durable_reservation(self):
        state = State(1).step("commit_reservation").step("enable").step("deliver")
        self.assertEqual((state.left, state.spent), (0, 1))
        for retry in ("commit_reservation", "enable", "deliver"):
            self.assertEqual(state.step(retry), state)


if __name__ == "__main__":
    unittest.main()
