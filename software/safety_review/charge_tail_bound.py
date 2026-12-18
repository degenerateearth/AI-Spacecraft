"""EC-021 paper bound, not flight logic or electrical validation.

All microampere * millisecond and microfarad * millivolt products are nC.
A reservoir energy upper bound in pJ divided by a strictly positive lower
boundary voltage in mV also gives nC. All inputs must be independent,
worst-case qualified evidence before applying this arithmetic to hardware.
"""

FIELDS = (
    "actuation_delay_ms", "delay_total_positive_uA",
    "direct_unreplenished_reservoir_nC", "indirect_reservoir_energy_pJ",
    "boundary_min_mV", "deny_interval_ms", "post_cut_total_positive_uA",
    "additional_uncertainty_nC", "allocated_limit_nC",
)


def assess(inputs):
    """Compute a worst-case accounting screen or return unknowns.

    The observation boundary must be named outside this helper. A delayed
    opening does not consume any of the allowed post-cut leakage time here:
    we deliberately account for leakage over the full deny interval.
    """
    if set(inputs) != set(FIELDS):
        raise ValueError("exact EC-021 inputs required")
    for key, value in inputs.items():
        if value is not None and (type(value) is not int or value < 0):
            raise ValueError(f"{key}: use a nonnegative integer or null")
    if inputs["boundary_min_mV"] == 0:
        raise ValueError("boundary_min_mV must be strictly positive")
    unknown = [key for key in FIELDS if inputs[key] is None]
    if unknown:
        return {"result": "UNBOUNDED_FROM_RECORD", "unknown": unknown}
    i = inputs
    delay = i["actuation_delay_ms"] * i["delay_total_positive_uA"]
    denominator = i["boundary_min_mV"]
    indirect = (i["indirect_reservoir_energy_pJ"] + denominator - 1) // denominator
    sustained = i["deny_interval_ms"] * i["post_cut_total_positive_uA"]
    total = (delay + i["direct_unreplenished_reservoir_nC"] + indirect
             + sustained + i["additional_uncertainty_nC"])
    return {
        "result": ("WITHIN_STATED_ALLOCATION" if total <= i["allocated_limit_nC"]
                   else "EXCEEDS_STATED_ALLOCATION"),
        "delay_nC": delay,
        "direct_nC": i["direct_unreplenished_reservoir_nC"],
        "indirect_nC": indirect,
        "sustained_nC": sustained,
        "uncertainty_nC": i["additional_uncertainty_nC"],
        "total_nC": total,
    }
