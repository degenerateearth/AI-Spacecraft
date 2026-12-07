"""Review-only model for CP-02, not flight firmware or a hardware interface."""

from dataclasses import dataclass, replace


@dataclass(frozen=True)
class State:
    # Dimensionless accounting tokens; illustrative, not a battery setpoint.
    left: int
    reserved: int = 0
    armed: bool = False
    spent: int = 0          # verification-only observer
    readable: bool = True

    def step(self, event):
        if event == "ambiguous_store":
            return replace(self, readable=False, reserved=0, armed=False)
        if event in {"power_loss", "ts_fault", "obc_reset", "local_fault", "lease_expired"}:
            # A reservation is non-refundable even if no charge was delivered.
            return replace(self, reserved=0, armed=False)
        if not self.readable:
            return self
        if event == "store_interrupted" and not self.armed:
            # Unknown persistence cannot authorize a lease. It locks out.
            return replace(self, readable=False, reserved=0)
        if event == "commit_reservation" and self.left and not (self.armed or self.reserved):
            # Abstract durable/monotonic commit with confirmed readback; storage
            # fault tolerance and uniqueness are obligations outside this model.
            return replace(self, left=self.left - 1, reserved=1)
        if event == "enable" and self.reserved and not self.armed:
            # Abstract enable assumes a separate live hardware window passes.
            return replace(self, armed=True)
        if event == "deliver" and self.armed:
            # One lease accounts for at most one unit of exposure. It cannot be
            # resumed. Independent one-shot enforcement is not modeled.
            return replace(self, reserved=0, armed=False, spent=self.spent + 1)
        return self


EVENTS = ("commit_reservation", "enable", "deliver", "power_loss", "ts_fault",
          "obc_reset", "local_fault", "lease_expired",
          "store_interrupted", "ambiguous_store")


def explore(allowance):
    """Enumerate the full reachable graph with no replenishment enabled."""
    first = State(allowance)
    seen, pending = {first}, [first]
    edges = 0
    while pending:
        before = pending.pop()
        for event in EVENTS:
            after = before.step(event)
            edges += 1
            if not (0 <= after.left <= before.left and
                    after.spent + after.reserved + after.left <= allowance and
                    (not after.armed or after.reserved == 1) and
                    (after.readable or not after.armed) and
                    (before.readable or not after.readable) and
                    (after.spent == before.spent or
                     (event == "deliver" and before.armed and before.readable and
                      after.spent == before.spent + 1))):
                raise AssertionError((before, event, after))
            if after not in seen:
                seen.add(after)
                pending.append(after)
    return len(seen), edges


if __name__ == "__main__":
    for budget in range(5):
        states, edges = explore(budget)
        print(f"{budget} tokens: {states} states, {edges} transitions")
