"""Main measure of track G (card `elympus-domain-graph.md` D-G12, D-G12a; interfaces §7, §10 I-S4).

Budget to target = first evaluation (1-based) within the horizon at which HV >= target_HV or
IGD+ <= target_IGD+ (whichever first); no target = 351. Main measure = mean of the budgets to the targets
@100 / @200 / @350. Values @50-@100 are read from the prefix of a b = 350 run (G1-V3, A8-I).
Round G4d (interfaces §13.5 I-D17, §13.8 I-D17a): the horizon is a parameter -- h = 100 (EX2 / EX3 / TOST)
uses the targets @50 / @75 / @100 and a missing target = 101; h = 350 unchanged.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence

#: D-G12: horizon; a missing target counts as HORIZON + 1.
HORIZON: int = 350
MISSING: int = 351
#: D-G12 / Q1-09: budgets of the three targets (medians of canonical P3).
TARGET_BUDGETS: tuple[int, ...] = (100, 200, 350)
#: D-G12a: indicator -> higher_is_better.
INDICATORS: dict[str, bool] = {"hv": True, "igd+": False}
#: G1-V3: budgets read from the prefix of a b = 350 run.
PREFIX_BUDGETS: tuple[int, ...] = (50, 75, 100)
#: I-D17a (§13.8): target budgets per horizon -- h = 350 main runs (H1'), h = 100 EX2 / EX3 / TOST
TARGET_BUDGETS_BY_HORIZON: dict[int, tuple[int, ...]] = {HORIZON: TARGET_BUDGETS, 100: PREFIX_BUDGETS}


def budget_to_target(indicator_trace: Sequence[float], target: float, *, higher_is_better: bool,
                     horizon: int = HORIZON) -> int:
    """W-G13, W-D16 (D-G12, I-D17): first evaluation (1-based, within `horizon`) at which the indicator
    reaches the target (equality counts); none -> horizon + 1 (MISSING = 351 at the default HORIZON)."""
    for n, value in enumerate(indicator_trace[:horizon], start=1):
        if (value >= target) if higher_is_better else (value <= target):
            return n
    return horizon + 1


def budget_to_target_any(traces: Mapping[str, Sequence[float]], target_by_indicator: Mapping[str, float], *,
                         horizon: int = HORIZON) -> int:
    """W-G13a (D-G12a): min over the indicators of the first evaluation reaching its target; an
    indicator counts when both its trace and its target are given; none reached -> horizon + 1 (I-D17)."""
    unknown = (set(traces) | set(target_by_indicator)) - set(INDICATORS)
    if unknown:
        raise ValueError(f"unknown indicators {sorted(unknown)}; expected {sorted(INDICATORS)}")
    usable = [k for k in INDICATORS if k in traces and k in target_by_indicator]
    if not usable:
        raise ValueError("no indicator with both a trace and a target")
    return min(budget_to_target(traces[k], target_by_indicator[k], higher_is_better=INDICATORS[k], horizon=horizon)
               for k in usable)


def main_measure_sum(traces: Mapping[str, Sequence[float]], targets: Mapping[int, Mapping[str, float]], *,
                     horizon: int = HORIZON) -> int:
    """§13.16 (R8-A): sum of the budgets to the three targets of the horizon (the same three as `main_measure`;
    h = 350: @100 / @200 / @350, h = 100: @50 / @75 / @100; a missing target = h + 1) -- the integer input of
    `test_b` / `tost`. Target budgets other than those of the horizon, or another horizon -> ValueError."""
    if horizon not in TARGET_BUDGETS_BY_HORIZON:
        raise ValueError(f"horizon must be one of {sorted(TARGET_BUDGETS_BY_HORIZON)}, got {horizon!r}")
    budgets = TARGET_BUDGETS_BY_HORIZON[horizon]
    if set(targets) != set(budgets):
        raise ValueError(f"target budgets must be exactly {budgets}, got {sorted(targets)}")
    return int(sum(budget_to_target_any(traces, targets[b], horizon=horizon) for b in budgets))


def main_measure(traces: Mapping[str, Sequence[float]], targets: Mapping[int, Mapping[str, float]], *,
                 horizon: int = HORIZON) -> float:
    """D-G12, D-G12a (W-G13, W-G13a; I-S4), I-D17a (§13.8): mean of the budgets to the three targets of the
    horizon = `main_measure_sum / 3` (§13.16) -- h = 350: @100 / @200 / @350 (Q1-09), h = 100: @50 / @75 / @100;
    a missing target = h + 1. The target budgets must be exactly those of the horizon; another horizon ->
    ValueError. The analysis scripts give the sum, not this mean, to `test_b` / `tost` (§13.16)."""
    return main_measure_sum(traces, targets, horizon=horizon) / 3


def prefix_values(trace: Sequence[float], budgets: Sequence[int] = PREFIX_BUDGETS) -> dict[int, float]:
    """W-G13 (G1-V3, A8-I): value @b = indicator after the b-th evaluation (trace[b - 1])."""
    out = {}
    for b in budgets:
        if not 1 <= b <= len(trace):
            raise ValueError(f"trace of length {len(trace)} has no value @{b}")
        out[b] = trace[b - 1]
    return out
