"""V0 and KG in P3-eLyMPuS (card `elympus-domain-graph.md` §2, §4, §5, D-G11, D-G11a; interfaces §2, §10).

V0 = eLyMPuS v005 (`p3net.v005.elympus`) + skipping values that give an invalid cell (G0-6 (ii), G1-O3)
+ full order of the valid value pairs (G1-V12) + lazy dominance (G1-V10, R2-D7). V0-v005-order: V0 with
the v005 order (reference = first valid value, R2-D8). KG: V0 + the graph (D-G11, D-G11a): its edges are
written into the VIG of `elympus[c]` before the first FIHC (so they act as comparison context and, through
`vig_known`, in the linkage: unknown pairs keep the +1 penalty); the rule "VIG empty" looks at discovered
dependencies only and is switched off from the 3rd 1/x call when the graph is not empty (W-G4, W-G4a).
The 1/x schedule (`OneOverX`), RecursiveLL and CheckCircuits are the v005 ones (W-G3).

Mechanism log (card §5, W-G21): `evaluation`, `oneoverx_call`, `lazy_skip`, `shadow_check`, then a final
`final_vig` entry. Shadow measurement (R2-D11 after b-1, W-G14): answers from memory without verification
checked against `shadow_objective`, outside the budget and the cache.
"""

from __future__ import annotations

from collections.abc import Callable
from itertools import combinations
from typing import Literal

from p3net.harness.runner import Observation, RunState
from p3net.problem.genotype import Genotype
from p3net.problem.objectives import Objectives
from p3net.v005.common import is_valid
from p3net.v005.elympus import ELyMPuS, OneOverX, _check_circuits, _Entry, _sign, vig_known
from p3net.v005.p3.engine import P3Engine
from p3net.v006.graph import EMPTY_GRAPH, DomainGraph

VALUE_ORDERS = ("full", "v005")  # G1-V12 / R2-D8
SHADOW_MODES = ("off", "all", "first100")  # R2-D11 after b-1
#: D-G11, R2-D15: with a non-empty graph the rule "VIG empty" is active only in calls 1..2.
EMPTY_RULE_LAST_CALL = 2
#: R2-D11 after b-1: JAHS shadow measurement covers evaluations 1-100.
SHADOW_FIRST_N = 100


def _component(gen, k: int):
    """Lift a scalar generator of objective k to the (f1, f2) protocol (as in v005 `fihc_elympus`)."""
    try:
        g = next(gen)
        while True:
            g = gen.send((yield g)[k])
    except StopIteration as stop:
        return stop.value


def _pairs_of(vig: dict[int, set[int]]) -> list[tuple[int, int]]:
    return sorted({(min(a, b), max(a, b)) for a, nb in vig.items() for b in nb if a != b})


class ELyMPuSV6(ELyMPuS):
    """eLyMPuS of one objective with G0-6 (ii) / G1-O3 (an invalid value is missing from the entry and is
    not evaluated; an entry missing a needed value does not hit) and the value order of G1-V12 / R2-D8."""

    def __init__(self, domains, rng, *, objective: int, value_order: str, valid, owner):
        super().__init__(domains, rng)
        self.objective = objective
        self.value_order = value_order
        self._valid = valid
        self._owner = owner
        self.discovered = 0  # dependencies found by RecursiveLL in the whole run (D-G11a)
        self.last_hit = False  # the last partial comparison was answered from memory

    def _compute(self, x: tuple[int, ...], var: int):
        f: list[float | None] = []
        for v in range(self.domains[var]):
            y = Genotype(values=x[:var] + (v,) + x[var + 1:])
            if not self._valid(y):  # G0-6 (ii), G1-O3: missing, no evaluation
                f.append(None)
                continue
            f.append((yield y))
        return f

    def orders_equal(self, f, g) -> bool:
        """G1-V12: full order of the valid value pairs; R2-D8: v005 order (reference = first valid value).
        Entries with different sets of valid values are compared on the common part."""
        common = [v for v in range(len(f)) if f[v] is not None and g[v] is not None]
        if self.value_order == "v005":
            # I1-03 (a): reference = first value valid in both entries (common part, G1-V12)
            if not common:
                return True
            ref = common[0]
            return all(_sign(f[a] - f[ref]) == _sign(g[a] - g[ref]) for a in common[1:])
        return all(_sign(f[a] - f[b]) == _sign(g[a] - g[b]) for a, b in combinations(common, 2))

    def _pc_gen(self, x: Genotype, var: int, value: int, verify: bool):
        xv = tuple(x.values)
        e = self._find(xv, var)
        hit = e is not None and e.f[xv[var]] is not None and e.f[value] is not None  # G1-O3
        self.last_hit = hit and not verify
        if self.last_hit:
            answer = _sign(e.f[xv[var]] - e.f[value])
            self._owner._memory_answer(self.objective, x, var, value, answer)
            return answer
        self._owner._verified = verify
        f = yield from self._compute(xv, var)
        # I1-09 (a): unverified call + entry missing a needed value = miss, no order check / RLL (G1-O3)
        if e is not None and verify and not self.orders_equal(e.f, f):
            # E3: the stored answer is wrong in this context -> a missing dependency
            yield from self._rll_gen(Genotype(values=e.solution), x, var)
        self.entries[var].append(_Entry(xv, f))
        return _sign(f[xv[var]] - f[value])

    def _rll_gen(self, x1: Genotype, x2: Genotype, var: int):
        """v005 RecursiveLL (Pseudocode 3) with skipped invalid values and the order comparison above."""
        a, b = tuple(x1.values), tuple(x2.values)
        D = [i for i in range(len(a)) if a[i] != b[i] and i != var]
        if not D:
            return None, 0
        previous = self._owner._source
        self._owner._source = "rll"
        f1 = yield from self._compute(a, var)
        splits = 0
        while len(D) > 1:
            splits += 1
            D1, D2 = D[: len(D) // 2], D[len(D) // 2:]
            mid = list(a)
            for i in D1:
                mid[i] = b[i]
            mid = tuple(mid)
            f_mid = yield from self._compute(mid, var)
            if self.orders_equal(f_mid, f1):  # the change of the comparison lies in D2
                a, D = mid, D2
            else:  # it lies in D1
                b, D = mid, D1
        v = D[0]
        if v not in self.vig[var]:
            self.vig[var].add(v)
            self.vig[v].add(var)
            self.found += 1
            self.discovered += 1
        self._owner._source = previous
        return v, splits


class P3ELyMPuSV6(P3Engine):
    """Arms V0, V0-v005-order and the graph arms of track G (card §2; interfaces §2, §10 I-S8).

    D-G11, D-G11a, G0-6, G1-V10, G1-V12, R2-D7, R2-D8, R2-D11, R2-D15; W-G1-W-G4, W-G4a, W-G14, W-G21."""

    def __init__(self, space, budget: int, rng, *, graph: DomainGraph | None = None,
                 value_order: Literal["full", "v005"] = "full",
                 shadow: Literal["off", "all", "first100"] = "off",
                 shadow_objective: Callable[[Genotype], Objectives] | None = None, observer=None):
        if value_order not in VALUE_ORDERS:
            raise ValueError(f"value_order must be one of {VALUE_ORDERS}")
        if shadow not in SHADOW_MODES:
            raise ValueError(f"shadow must be one of {SHADOW_MODES}")
        if shadow != "off" and shadow_objective is None:
            raise ValueError("shadow != 'off' needs shadow_objective (I-S8)")
        super().__init__(space, budget, rng, step_evaluator="real", observer=observer)
        self.graph = EMPTY_GRAPH if graph is None else graph
        self.value_order = value_order
        self.shadow = shadow
        self._shadow_objective = shadow_objective
        valid = lambda g: is_valid(self.space, g)  # noqa: E731
        self.elympus = tuple(ELyMPuSV6(self.domains, rng, objective=k, value_order=value_order,
                                       valid=valid, owner=self) for k in (0, 1))
        self._seed_graph()
        self.schedule = OneOverX()
        self.pyramid.known = vig_known(self.elympus)  # E-4: graph edges known, other pairs +1
        self._events: list[dict] = []
        self._call_no = 0
        self._source = "init"  # I-L1: the first yield of an iteration is the random start
        self._verified = False
        self._virtual: dict[int, list[tuple[int, ...]]] = {i: [] for i in range(len(self.domains))}

    # -- graph ------------------------------------------------------------------------
    def _seed_graph(self) -> None:
        """D-G11a, W-G2: graph edges of objective c in the VIG of elympus[c] before the 1st FIHC."""
        n = len(self.domains)
        for c, e in enumerate(self.elympus):
            for a, b in self.graph.edges(c):
                if b >= n:
                    raise ValueError(f"graph edge {(a, b)} outside the genotype ({n} variables)")
                e.vig[a].add(b)
                e.vig[b].add(a)

    def empty_vig_rule_active(self, call_no: int) -> bool:
        """W-G4 (D-G11, R2-D15): the rule "VIG empty" is off from the 3rd 1/x call, only with a
        non-empty graph."""
        return self.graph.is_empty() or call_no <= EMPTY_RULE_LAST_CALL

    def config(self) -> dict:
        """Interfaces §0, §10 I-S8: method parameters; `seed` = None (the run seed is in the arm
        configuration; precedent v005 `regevo.py:72`)."""
        return {"method": type(self).__name__, "value_order": self.value_order, "shadow": self.shadow,
                "graph": {"f1": sorted(self.graph.edges_f1), "f2": sorted(self.graph.edges_f2),
                          "definition": sorted(self.graph.definition_edges)},
                "seed": None}

    # -- log (card §5, W-G21) ------------------------------------------------------------
    def _log(self, kind: str, **payload) -> None:
        self._events.append({"event": kind, **payload})
        if self.observer is not None:
            self.observer(kind, dict(payload))

    @property
    def mechanism_log(self) -> list[dict]:
        """W-G21: the v006 events in order, then {"event": "final_vig", ...} with the current VIG (G1-O8)."""
        n_rll = sum(1 for e in self._events if e["event"] == "evaluation" and e["source"] == "rll")
        skips = [e for e in self._events if e["event"] == "lazy_skip"]
        final = {"event": "final_vig", "vig_f1": _pairs_of(self.elympus[0].vig),
                 "vig_f2": _pairs_of(self.elympus[1].vig),
                 # I1-05 / I-L2: counted by arms.run_record(..., functional_key)
                 "functional_duplicates": None,
                 "n_rll_evaluations": n_rll, "n_lazy_skips": len(skips),
                 "lazy_saving_estimate": sum(e["estimated_saving"] for e in skips)}
        return [dict(e) for e in self._events] + [final]

    def update(self, state: RunState, new_observations: list[Observation]) -> None:
        pending = self._pending
        super().update(state, new_observations)
        for obs in new_observations:
            if obs.genotype == pending:
                # I1-04 / I-L1: random start = "init" with call_no 0; FIHC result = "fihc"
                self._log("evaluation", genotype=obs.genotype, objectives=tuple(obs.objectives),
                          source=self._source, call_no=0 if self._source == "init" else self._call_no,
                          verified=bool(self._verified))

    # -- shadow measurement (R2-D11, W-G14) ------------------------------------------------
    def _memory_answer(self, k: int, x: Genotype, var: int, value: int, answer: int) -> None:
        if self.shadow == "off":
            return
        # I1-06 (a): "evaluations 1-100" = fewer than 100 real evaluations done so far
        if self.shadow == "first100" and len(self.cache) >= SHADOW_FIRST_N:
            return
        cand = x.with_values(indices=[var], new_values=[value])
        f = self._shadow_objective
        true = _sign(f(x)[k] - f(cand)[k])
        self._log("shadow_check", genotype=cand, current=x, objective=k, var=var, call_no=self._call_no,
                  answer_from_memory=answer, true_answer=true)

    # -- lazy dominance (G1-V10, R2-D7) ---------------------------------------------------
    def _lazy_skip(self, cur: Genotype, var: int, value: int) -> None:
        e1 = self.elympus[0]
        xv = tuple(cur.values)
        entry = e1._find(xv, var)
        f1_hit = entry is not None and entry.f[xv[var]] is not None and entry.f[value] is not None
        saving = 0
        if not f1_hit:  # R2-D7: counted event = skip of f1 for a candidate without an f1 hit
            ctx = e1.vig[var]
            if not any(all(s[j] == xv[j] for j in ctx) for s in self._virtual[var]):
                for v in range(self.domains[var]):
                    y = Genotype(values=xv[:var] + (v,) + xv[var + 1:])
                    if is_valid(self.space, y) and y not in self.cache:
                        saving += 1
                self._virtual[var].append(xv)
        # I1-10 (a): every skip is logged; R2-D7 counts only skips without an f1 hit (flag f1_hit)
        self._log("lazy_skip", genotype=cur, var=var, value=value, call_no=self._call_no,
                  f1_hit=f1_hit, estimated_saving=saving)

    def _compare(self, cur: Genotype, i: int, v: int, verify: bool):
        """Both partial comparisons; None = f1 skipped by lazy dominance (no move)."""
        e1, e2 = self.elympus
        if verify:  # G1-V10: verified call, order of the queries as in v005
            r1 = yield from _component(e1._pc_gen(cur, i, v, True), 0)
            r2 = yield from _component(e2._pc_gen(cur, i, v, True), 1)
            return r1, r2
        r2 = yield from _component(e2._pc_gen(cur, i, v, False), 1)  # "f2 first"
        if e2.last_hit and r2 < 0:  # A2 / R2-D7: f2 from memory without verification and r2 < 0
            self._lazy_skip(cur, i, v)
            return None
        r1 = yield from _component(e1._pc_gen(cur, i, v, False), 0)
        return r1, r2

    # -- FIHC-eLyMPuS (Pseudocode 4) -------------------------------------------------------
    def _fihc(self, x: Genotype, fx):
        els = self.elympus
        self._call_no += 1
        vig_empty = all(e.discovered == 0 for e in els)  # D-G11a, Q1-25: discovered, both objectives
        active = self.empty_vig_rule_active(self._call_no)
        verify = self.schedule.start_call(vig_empty and active)
        self._log("oneoverx_call", call_no=self._call_no, verify=verify, vig_empty=vig_empty,
                  empty_rule_active=active)
        for e in els:
            e.found = 0
        n = len(self.domains)
        order = list(range(n))
        self.rng.shuffle(order)
        self._source = "fihc"
        cur = x
        trajectory: list[tuple[Genotype, int, int]] = []
        visited: list[Genotype] = [cur]
        quiet = pos = 0
        while quiet < n:
            i = order[pos % n]
            pos += 1
            changed = False
            for v in [v for v in range(self.domains[i]) if v != cur.values[i]]:
                cand = cur.with_values(indices=[i], new_values=[v])
                if not is_valid(self.space, cand):
                    continue
                res = yield from self._compare(cur, i, v, verify)
                if res is not None and all(r >= 0 for r in res) and any(r > 0 for r in res):  # Z-E5
                    trajectory.append((cur, i, v))
                    cur = cand
                    changed = True
                    if cur in visited:  # E10: CheckCircuits
                        yield from _check_circuits(trajectory, els, _component)
                        trajectory, visited = [], [cur]
                    else:
                        visited.append(cur)
            quiet = 0 if changed else quiet + 1
        found = sum(e.found for e in els) > 0
        repeated = cur in els[0].optima
        els[0].optima.add(cur)
        self.schedule.end_call(found, repeated)
        self._verified = False
        f_result = yield cur  # E-3 a: the FIHC result is really evaluated
        return cur, f_result

    def _mix(self, level: int, x: Genotype, fx):
        self._source, self._verified = "mixing", False
        result = yield from super()._mix(level, x, fx)
        self._source, self._verified = "init", False  # next yield: random start of the next iteration
        return result
