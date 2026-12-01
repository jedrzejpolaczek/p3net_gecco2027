"""Adapter between the production harness and P3Net-gate-q, `p3net.v006.gate.P3NetQuantileGate` (interfaces §13.24
I-D41, I-D44, clarifications R13 Q3-67, Q3-68; registry g1 R12-B, R12-D; card `p3net-gate-quantile.md`; W-D34, W-D37).

- One method kind, `v006_p3net_gate_q` (`configs/methods/v006_p3net_gate_q.yaml`), beside `V006_METHODS` of
  `methods.v006_adapter`; not an arm of track G and not on A11a (R3-Q3).
- Genotypes: the harness holds domain values, the method indices -- `_Codec` / `V005Method` of the v005 adapter. The
  method is built as `build_v005_method` builds P3Net-gate: `cls(space, budget, random.Random(seed), observer=...)`.
- Run record (I-D44): `gate_record` = the v005 record fields (`_info`: class, config, diagnostics, stop_reason, events)
  + seed (I2-01 (a)), budget, evaluations_used, surrogate_fits and, from the observer events (I2-36 (b), R12-F),
  gate_passed, gate_rejected, gate_real_evaluations, alpha_trace; written as the key "v006" of the run file.
"""

from __future__ import annotations

import random
from typing import Any

from p3net.harness.runner import Observation, RunState
from p3net.problem.genotype import SearchSpace
from p3net.v006.gate import STOP_BUDGET, P3NetQuantileGate
from p3net.v006.stages import Q3COST_METHOD

from methods.v005_adapter import V005Method, _EventCounter

#: I-D41: the method kind of P3Net-gate-q (the method of the Q3COST item, I-D43).
GATE_METHODS: tuple[str, ...] = (Q3COST_METHOD,)
#: I-D44, Q3-67 (D-Q6, W-Q9): the event of `P3NetQuantileGate` emitted at every refit of the surrogate.
SURROGATE_FIT_EVENT = "surrogate_fit"


class GateEvents(_EventCounter):
    """W-D37 (I2-36 (b), R12-F): the event counter of the v005 adapter + counts of the gate steps (`cluster_step` with
    `gate_passed` not None, D-Q1) and alpha after every iteration (`iteration`, D-Q7); per-step events are not kept."""

    def __init__(self):
        super().__init__()
        self.gate_passed = self.gate_rejected = self.gate_real_evaluations = 0
        self.alpha_trace: list[float] = []

    def __call__(self, kind: str, payload: dict | None = None) -> None:
        super().__call__(kind, payload)
        if kind == "cluster_step" and payload["gate_passed"] is not None:
            if payload["gate_passed"]:
                self.gate_passed += 1
            else:
                self.gate_rejected += 1
            self.gate_real_evaluations += int(bool(payload["real_evaluation"]))
        elif kind == "iteration":
            self.alpha_trace.append(float(payload["alpha"]))


class V006GateMethod(V005Method):
    """`p3net.harness.runner.Method` around `P3NetQuantileGate` (W-D34)."""

    def __init__(self, method: P3NetQuantileGate, space: SearchSpace, events: GateEvents, *, budget: int, seed: int):
        super().__init__(method, space, events)
        self.budget, self.seed = int(budget), int(seed)

    def update(self, state: RunState, new_observations: list[Observation]) -> None:
        """W-D37 (I-D44, I2-36 (b); D-Q8, Q2-29 (A)): the harness loop (`Runner.run`) ends a run with the whole budget
        used without asking the method again, so the iteration cut by the budget and the stop are closed here as
        `P3NetQuantileGate.propose` closes them: `_end_iteration` (its `iteration` event), then `_stop("budget")`."""
        super().update(state, new_observations)
        if state.evaluations_used >= self.budget and self.method.stop_reason is None:
            # OPEN I2-38: a gate step whose evaluation used up the budget has no `cluster_step` event, so is not counted
            self.method._end_iteration()
            self.method._stop(STOP_BUDGET)

    @property
    def stop_reason(self) -> str | None:
        """W-D37 (I-D44, D-Q8): "budget" or "exploration_collapse"."""
        return self.method.stop_reason

    @property
    def surrogate_fits(self) -> int:
        """W-D37 (I-D44, Q3-67): number of refits of the surrogate in the run."""
        return int(self.events.counts[SURROGATE_FIT_EVENT])


def build_gate_method(kind: str, params: dict, *, search_space: SearchSpace, budget: int, seed: int) -> V006GateMethod:
    """I-D41 (W-D34): P3Net-gate-q on `search_space` (harness space, domain values); `seed` seeds
    `random.Random(seed)`. The method has no parameters (card D-Q7, D-Q8, D-Q10: fixed), so any is refused."""
    if kind not in GATE_METHODS:
        raise ValueError(f"unknown gate method {kind!r}")
    if params:
        raise ValueError(f"{kind}: no parameters (card p3net-gate-quantile.md), got {sorted(params)}")
    events = GateEvents()
    method = P3NetQuantileGate(search_space, int(budget), random.Random(seed), observer=events)
    wrapper = V006GateMethod(method, search_space, events, budget=budget, seed=seed)
    wrapper.kind = kind
    return wrapper


def gate_record(wrapper: V006GateMethod, evaluations_used: int) -> dict[str, Any]:
    """W-D37 (I-D44, R12-D, R12-F, Q3-67, I2-36 (b)): the "v006" record of a gate run, the same fields for a run ended by the budget and
    by `exploration_collapse` (a property of the method, not a failure, Q3-68)."""
    return {**wrapper.v005_info, "seed": wrapper.seed, "budget": wrapper.budget,
            "evaluations_used": int(evaluations_used), "surrogate_fits": wrapper.surrogate_fits,
            "gate_passed": wrapper.events.gate_passed, "gate_rejected": wrapper.events.gate_rejected,
            "gate_real_evaluations": wrapper.events.gate_real_evaluations,
            "alpha_trace": list(wrapper.events.alpha_trace)}
