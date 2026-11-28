"""P3Net-gate-q: P3Net with the quantile gate (card `notes/plans/v006/v006-sources/p3net-gate-quantile.md`,
D-Q1-D-Q10, W-Q1-W-Q12; interfaces §4 and §10 I-G1-I-G3).

Everything as P3Net-gate v005 (`p3net.v005.p3.engine.P3Engine`, step evaluator "gate": P3 engine, pairwise
surrogate, first FIHC on real evaluations, mixing with the pyramid levels), except
- the gate rule (D-Q2-D-Q4): a changing, valid mixing candidate is evaluated really iff its predicted log
  objectives are strictly below the (1 - alpha)-quantile of the predictions for every really evaluated
  solution, on both objectives; all predictions relative to the same anchor (the current solution);
- refitting (D-Q6): right before a gate prediction, iff a real evaluation arrived or the tree changed since
  the last fit (v005 refitted once per level);
- alpha relaxation (D-Q7) and stopping (D-Q8): budget, or 1 000 consecutive iterations without a real
  evaluation ("exploration_collapse"); the v005 stepper's other stop rules are not used (Q2-04 (d)).
"""

from __future__ import annotations

import math
from collections.abc import Generator, Sequence

import numpy as np

from p3net.harness.runner import Observation, RunState
from p3net.problem.genotype import Genotype
from p3net.problem.objectives import Objectives, dominates
from p3net.v005.common import is_valid, random_genotype
from p3net.v005.p3.engine import P3Engine
from p3net.v005.p3.mixing import mix_steps, mogomea_accept

#: D-Q7 (Bartnik B5, Z-B3; `p3net/v005/bartnik.py:7-8`): alpha <- alpha * GAMMA after an iteration that left
#: the elitist archive unchanged, alpha <- 1 after one that changed it.
GAMMA = 0.999
#: D-Q7: alpha at the start of a run.
ALPHA_START = 1.0
#: D-Q8 (Bartnik B7): consecutive iterations without a real evaluation that end the run.
COLLAPSE_ITERATIONS = 1000
#: D-Q8 / interfaces §4: the only two stop reasons (I-G3).
STOP_BUDGET = "budget"
STOP_COLLAPSE = "exploration_collapse"


def _log(o: Sequence[float]) -> tuple[float, ...]:
    return tuple(math.log(x) for x in o)


def quantile_threshold(log_predictions: Sequence[float], alpha: float) -> float:
    """D-Q4, W-Q4: the (1 - alpha)-quantile of the given values (already on the log scale of the surrogate),
    `numpy.quantile(..., method="linear")`, without any transformation."""
    return float(np.quantile(np.asarray(list(log_predictions), dtype=float), 1 - alpha, method="linear"))


def gate_thresholds(history_log_preds: Sequence[tuple[float, float]], alpha: float) -> tuple[float, float]:
    """D-Q2, D-Q4, W-Q4: one threshold per objective, each from that objective's column only."""
    rows = [tuple(float(v) for v in h) for h in history_log_preds]
    return (quantile_threshold([r[0] for r in rows], alpha), quantile_threshold([r[1] for r in rows], alpha))


def gate_passes(candidate_log_pred: tuple[float, float], history_log_preds: Sequence[tuple[float, float]],
                alpha: float) -> bool:
    """D-Q2, W-Q1-W-Q3: True iff, for both objectives, the candidate's prediction is strictly below
    `quantile_threshold(history of that objective, alpha)` (minimisation; equality does not pass)."""
    t = gate_thresholds(history_log_preds, alpha)
    return bool(float(candidate_log_pred[0]) < t[0] and float(candidate_log_pred[1]) < t[1])


class P3NetQuantileGate(P3Engine):
    """Card `p3net-gate-quantile.md` §3 (D-Q1-D-Q10; W-Q1-W-Q12).

    The constructor is P3Net-gate v005's (`step_evaluator="gate"`): one `rng.getrandbits(64)` for the
    surrogate and nothing else (Q2-02, v005 W-K6), so with an accept-all gate the history equals v005's
    (W-Q12). `surrogate.fit`, `surrogate.predict_chain` and `predict_history` may be replaced on the instance
    (interfaces §4, §10 I-G1)."""

    def __init__(self, space, budget: int, rng, *, observer=None):
        super().__init__(space, budget, rng, step_evaluator="gate", observer=observer)
        self.alpha: float = ALPHA_START  # D-Q7, W-Q8
        self._archive_at_iteration_start: frozenset[Objectives] = frozenset()
        self._real_in_iteration = 0
        self._idle_iterations = 0  # D-Q8: consecutive iterations without a real evaluation

    def config(self) -> dict:
        """Interfaces §0: the method's configuration (D-Q7, D-Q8 constants)."""
        # I2-01 (a): the method does not know its seed; the run record carries it (bridge gets `seed`, I-C1).
        return {"method": "P3Net-gate-q", "gamma": GAMMA, "alpha_start": ALPHA_START,
                "collapse_iterations": COLLAPSE_ITERATIONS, "seed": None}

    # -- predictions (D-Q3, G2-D11; I-G1) -----------------------------------------------------
    def predict_history(self, anchor: Observation, history: Sequence[Genotype]) -> list[tuple[float, float]]:
        """D-Q3, W-Q5, I-G1: every really evaluated solution predicted relative to the same anchor as the
        candidate, as a chain of length 1: `surrogate.predict_chain(anchor, [h])` for each h."""
        return [tuple(float(v) for v in self.surrogate.predict_chain(anchor, [h])) for h in history]

    def _refit_if_needed(self, clusters) -> None:
        """D-Q6, W-Q9 (S-7 a, Bartnik B6): fit on the whole H_t and the level's tree right before a gate
        prediction, iff a real evaluation arrived or the tree changed since the last fit."""
        key = (len(self.cache), tuple(clusters))
        if key != self._fit_key:
            self.surrogate.fit(self.cache.history(), clusters)
            self._fit_key = key
            self._emit("surrogate_fit", n_history=len(self.cache), n_clusters=len(clusters))

    # -- iteration (Fig. 1 of Goldman & Punch 2014, as v005 P3Engine._run) ---------------------
    def _run(self) -> Generator[Genotype, Objectives, None]:
        pyr = self.pyramid
        while True:
            x = random_genotype(self.space, self.rng)  # P1, O-4
            fx = yield x
            x, fx = yield from self._fihc(x, fx)  # P2 (v005, real evaluations; D-Q9: no warm-up)
            self._emit("fihc_end", genotype=x)
            if pyr.add(0, x):  # P3
                self._emit("insert", level=0, genotype=x)
            i = 0
            while i < len(pyr.levels):  # P4, P6
                before, f_before = x, fx
                x, fx = yield from self._mix(i, x, fx)
                self._emit("level_mix", level=i, before=before, after=x,
                           before_objectives=f_before, after_objectives=fx)
                if dominates(fx, f_before) and pyr.add(i + 1, x):  # P5, D-1 b
                    self._emit("insert", level=i + 1, genotype=x)
                i += 1
            self._end_iteration()
            if self._idle_iterations >= COLLAPSE_ITERATIONS:  # D-Q8, W-Q10
                self._stop(STOP_COLLAPSE)
                return

    def _end_iteration(self) -> None:
        """D-Q7, W-Q8, I-G3: alpha after the iteration (x GAMMA if the elitist archive is unchanged, 1 if it
        changed); the `iteration` event carries `archive_changed` and the updated alpha."""
        points = frozenset(self.archive.points)
        changed = points != self._archive_at_iteration_start
        self.alpha = ALPHA_START if changed else self.alpha * GAMMA
        self._archive_at_iteration_start = points
        real = self._real_in_iteration
        self._idle_iterations = 0 if real else self._idle_iterations + 1
        self._real_in_iteration = 0
        self._emit("iteration", archive_changed=changed, alpha=self.alpha, real_evaluations=real,
                   idle_iterations=self._idle_iterations)

    # -- mixing with one level (D-Q1-D-Q5) -----------------------------------------------------
    def _mix(self, level: int, x: Genotype, fx: Objectives):
        clusters = self.pyramid.clusters(level, self.rng)
        donors = self.pyramid.levels[level]
        steps = mix_steps(x, donors, clusters, self.rng)
        try:
            cluster, cand, cur = next(steps)
            while True:
                accepted, fx, info = yield from self._gate_step(cand, cur, fx, clusters)
                self._emit("cluster_step", level=level, cluster=cluster, candidate=cand, current=cur,
                           accepted=accepted, alpha=self.alpha, **info)
                cluster, cand, cur = steps.send(accepted)
        except StopIteration as stop:
            return stop.value, fx

    def _gate_step(self, cand: Genotype, cur: Genotype, fx: Objectives, clusters):
        """One mixing step. D-Q1, W-Q11, I-G2: unchanged or invalid -> no gate, no prediction, no evaluation.
        Otherwise D-Q2-D-Q6: refit if needed, predict candidate and H_t against the anchor (cur, true fx),
        pass iff strictly below the per-objective (1 - alpha)-quantiles; a passed candidate is evaluated (or
        read from H_t at no cost, W-Q7) and accepted by `mogomea_accept` on true values (D-Q5)."""
        changed = cand != cur
        valid = is_valid(self.space, cand)
        info = {"changed": changed, "valid": valid, "gate_passed": None, "real_evaluation": False,
                "thresholds": None, "candidate_log_pred": None, "reference_log_preds": None}
        if not (changed and valid):
            return False, fx, info
        self._refit_if_needed(clusters)
        anchor = Observation(genotype=cur, objectives=fx)
        history = [o.genotype for o in self.cache.history()]
        cand_pred = tuple(float(v) for v in self.surrogate.predict_chain(anchor, [cand]))
        refs = [tuple(float(v) for v in p) for p in self.predict_history(anchor, history)]
        thresholds = gate_thresholds(refs, self.alpha)
        passed = cand_pred[0] < thresholds[0] and cand_pred[1] < thresholds[1]
        info.update(gate_passed=passed, thresholds=thresholds, candidate_log_pred=cand_pred,
                    reference_log_preds=refs)
        if not passed:  # W-Q6: no evaluation, solution unchanged
            return False, fx, info
        real = cand not in self.cache
        archive = list(self.archive.points)  # elitist archive before the step (D-Q5)
        fc = yield cand
        info["real_evaluation"] = real  # Q2-23 (B): False for a candidate read from H_t
        accepted = mogomea_accept(fc, fx, archive)
        return accepted, (fc if accepted else fx), info

    # -- ask-tell (stop rules D-Q8 only; I-G3) -------------------------------------------------
    def propose(self, state: RunState) -> list[Genotype]:
        """As `p3net.v005.stepper.StepMethod.propose` (cache answers are free, one proposal per call, never
        beyond the budget), but the run stops only for the budget or D-Q8 (Q2-04 (d)); an iteration cut by the
        budget still ends with an `iteration` event (Q2-29 (A))."""
        if self.stop_reason is not None:
            return []
        if self._pending is not None:
            return [self._pending]
        if self._gen is None:
            self._gen = self._run()
            msg: Objectives | None = None
            first = True
        else:
            msg, first = self._to_send, False
        while True:
            try:
                g = next(self._gen) if first else self._gen.send(msg)
            except StopIteration:
                if self.stop_reason is None:  # _run never ends without D-Q8
                    raise RuntimeError("P3Net-gate-q iteration loop ended without a stop reason") from None
                return []
            first = False
            hit = self.cache.get(g)
            if hit is not None:
                msg = hit
                continue
            if self.budget.used >= self.budget.total:
                self._end_iteration()
                self._stop(STOP_BUDGET)
                return []
            self.budget.charge(g, self.cache)
            self._real_in_iteration += 1
            self._pending = g
            return [g]
