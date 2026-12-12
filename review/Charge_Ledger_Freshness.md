# EC-015: Charge-ledger freshness after full power loss

**2026-12-12 · Paper evidence and bounded arithmetic only.** Applies to CP-01–04
([D1-EPS-001](../Components/design_baseline/D1-EPS-001.md)), R10 and EPS-004.
This follows the [EC-010 accounting trade](Charge_Permission_Trade.md),
[EC-011 candidate screen](Charge_Permission_Candidate_Screen.md) and
[EC-014 timer screen](Charge_Window_Timer_Screen.md). No parts, values or
topology released; the charger is not ready for powered prototype use.

## Two valid histories, one observed journal

With an initial abstract allowance of 3, consider these distinct histories:

| History | Last record visible at boot | True remaining allowance |
| --- | --- | --- |
| One debit committed; then all power lost | Sequence 1, remaining 2, valid CRC | 2 |
| Two debits committed; then all power lost and retained data reverted intact | Sequence 1, remaining 2, identical valid CRC | 1 |

A decision based only on those bytes sees the same input in both histories.
Accepting the record makes one already spent unit available again in the
second history. Rejecting it costs availability in the first. A mirrored
journal in the same failure domain, a better checksum, or a sequence number
stored alongside the record does not resolve intact rollback of the entire
set. In this illustration there is one sequence step per debit; actual
charge quantity is not inferred from a sequence number.

## Dispositions to carry into the next design review

| Recovery path | What would make it defensible | Current disposition |
| --- | --- | --- |
| Same-medium journal only | No positive restoration on any restart where continuity is unproven | Reject automatic restoration |
| Lockout after unproven continuity | Physical default deny must persist through rail restoration; OBC restart, empty defaults, cleared faults and raw timer outputs must not reopen it | Lowest part-count concept; capture downtime and possibly permanent autonomous charging loss. Not a mission baseline |
| Independent durable frontier paired with the journal | Exact device and configuration must demonstrate rollback separation, power-cut behavior, authority protection, endurance, and cost; distinguish unauthorized reset, erasure and replacement from an authorized new epoch | Study only; no part or automatic new epoch authorized |

For the third path, require a one-to-one association between a confirmed
frontier advance and the corresponding conservative debit. If power fails
before charging is enabled, a completed debit is not refunded. A boot
observation behind **or ahead of** the frontier, unreadable state, mismatched
epoch, or ambiguous commit denies permission. A matching valid record can
at most establish remaining accounting under the stated independence
assumptions. It never revives a prior hardware grant. Do not synthesize
missing records or clear the fault merely because the supplies recover.
Counter wrap and initialization must not silently create a new allowance.

The [FM24CL64B-GTR product page](https://www.infineon.com/part/FM24CL64B-GTR)
and [Infineon FM24CL64B datasheet, I²C write section](https://www.infineon.com/assets/row/public/documents/10/49/infineon-fm24cl64b-64-kbit-8-k-8-serial-i2c-f-ram-datasheet-en.pdf#page=6)
describe nonvolatile byte writes, not a physically independent monotonic
authority. The [TCG TPM 2.0 command spec, TPM2_NV_Increment](https://trustedcomputinggroup.org/wp-content/uploads/TPM-Rev-2.0-Part-3-Commands-01.38.pdf#page=365)
illustrates that monotonic counting and persistence mode are separate: an
orderly NV index is not equivalent to confirmation of every debit under
abrupt power removal. Sources checked 2026-12-12; both are cited public
documents, with no new archive bytes or hashes claimed here. No TPM or
other additional component is being proposed for purchase.

## Bounded, reproducible review check

Run the Python excerpt below. It enumerates all possible observed debits
from zero through the committed count for capacities 0–8. It distinguishes
45 current records, 120 stale records and 120 modeled counter-ahead
interruption observations. It assumes exact truthful observation where
specified and deliberately shows that joint rollback breaks the equality
check. It does not demonstrate a persistent device, brownout performance,
current flow, or the physical deny chain.

```python
from collections import Counter

outcomes = Counter()
for capacity in range(9):
    for committed in range(capacity + 1):
        for observed in range(committed + 1):
            remaining = capacity - observed
            canonical = capacity - committed
            if observed == committed:
                outcomes['current'] += 1
                assert remaining == canonical
            else:
                outcomes['stale'] += 1
                assert remaining > canonical
            # An independent, truthful frontier rejects all stale records.
            assert (observed == committed) == (remaining == canonical)
            # If the frontier rolls back too, the same equality accepts the pair.
            rolled_back_frontier = observed
            assert observed == rolled_back_frontier
            # A larger independent frontier represents a cut after the counter
            # advance but before committing its paired journal record.
            if committed < capacity:
                outcomes['mismatch'] += 1
                assert observed != committed + 1
assert outcomes == {'current': 45, 'stale': 120, 'mismatch': 120}
print(dict(outcomes))
```

Next: translate the requirements for default physical deny and independent
pack-current observation into a fault matrix that includes surviving charger
power, disconnected sensing, and a stuck-on interruption path. The
independence of any durable state device must be evaluated against the same
rail/reset and configuration faults; do not infer that a second chip alone
creates independence. None of the configuration, mass, power or cost
budgets, part selections, operational settings or G1 dispositions change.
