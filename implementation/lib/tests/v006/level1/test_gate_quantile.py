"""Poziom 1, sesja 2 — bramka kwantylowa P3Net-gate-q.

Źródła: karta `notes/plans/v006/v006-sources/p3net-gate-quantile.md` (D-Q1–D-Q10, W-Q1–W-Q12), interfejsy
`notes/plans/v006/g3/v006-interfaces.md` §4, decyzje G2-D3, G2-D11; v005: `p3net.md` (D-1 b, Z-G1, W17),
`p3net-surrogate.md` (S-7 a), `bartnik-mo-sa-p3-gomea.md` (B5–B7, Z-B1′, Z-B3), `v005-interfaces.md` §7 (runda 10).

Technika (dozwolona w interfejsach §4 i v005 runda 10): po konstrukcji metody podmieniamy na instancji
`surrogate.fit` i `surrogate.predict_chain` na funkcje sztuczne, a prawdziwe ewaluacje liczymy na sztucznej funkcji celu.
Kolejność wywołań (`fit`, `predict_chain`, zdarzenia obserwatora, ewaluacje) zapisujemy w jednym śladzie.
Zdarzenia są emitowane synchronicznie po rozstrzygnięciu kroku (v005 Q-02), więc wywołania `predict_chain` między
dwoma kolejnymi zdarzeniami należą do decyzji kroku zgłoszonego drugim zdarzeniem.
"""

from __future__ import annotations

import math
import random
from collections import Counter as Multiset

import numpy as np
import pytest

from p3net.harness.runner import Observation, RunState
from p3net.problem.genotype import CategoricalDomain, Genotype, SearchSpace
from p3net.problem.objectives import dominates

GAMMA = 0.999  # D-Q7 (Bartnik B5, B-3 a)
# I2-02 (`g4/v006-g4-answers.md`): 6 × 3 przy b = 60 dawało 1–6 kroków bramki (pierwszy FIHC zużywa budżet);
# przestrzeń binarna daje tani FIHC i setki kroków mieszania przy b = 200–250.
MIX_N, MIX_K, MIX_BUDGET = 10, 2, 200
COLLAPSE_ITERATIONS = 1000  # D-Q8 (Bartnik B7)
DATA_SEED = 20261126  # seed danych losowych w testach czystych funkcji


# ---------------------------------------------------------------------------------------------------------------
# Wspólne narzędzia
# ---------------------------------------------------------------------------------------------------------------


@pytest.fixture
def gate():
    import p3net.v006.gate as module

    return module


def int_space(n: int, k: int) -> SearchSpace:
    return SearchSpace(domains=tuple(CategoricalDomain(values=tuple(range(k))) for _ in range(n)))


CELL_OPS = ("none", "skip_connect", "nor_conv_3x3")


def cell_space() -> SearchSpace:
    """Przestrzeń z komórką (pierwsze 6 współrzędnych zawiera 'none' → reguła Validity #33) i dwiema zmiennymi HP."""
    edges = tuple(CategoricalDomain(values=CELL_OPS) for _ in range(6))
    hps = tuple(CategoricalDomain(values=(0, 1, 2)) for _ in range(2))
    return SearchSpace(domains=edges + hps)


def _index(space: SearchSpace, g: Genotype) -> list[int]:
    out = []
    for i, v in enumerate(g.values):
        vals = space.domains[i].values
        out.append(vals.index(v) if v in vals else int(v))
    return out


def make_objective(space: SearchSpace):
    """Deterministyczna funkcja dwóch celów (minimalizacja), obie wartości > 0 (skala log surogatu, S-3 a)."""

    def f(g: Genotype) -> tuple[float, float]:
        x = _index(space, g)
        n = len(x)
        f1 = 1.0 + sum(((xi * 7 + 3 * i) % 5) * (i + 1) for i, xi in enumerate(x)) / (2.0 * n)
        f1 += 0.5 * sum(1 for i in range(n - 1) if x[i] == x[i + 1])
        f2 = 1.0 + sum(((xi * 3 + 2 * i + 1) % 4) * (n - i) for i, xi in enumerate(x)) / (2.0 * n)
        return (f1, f2)

    return f


def make_cell_objective(space: SearchSpace):
    """Funkcja celu na `cell_space` (I2-03): krawędź `none` nic nie kosztuje, inne operacje kosztują wagę krawędzi —
    w f1 rosnącą (1…6), w f2 malejącą (6…1). Optima lokalne to komórki z jedną ścieżką wejście–wyjście, różne ścieżki
    są wzajemnie niezdominowane, więc w piramidzie są dawcy z innymi ścieżkami; przeniesienie klastra krawędzi od
    takiego dawcy przecina ścieżkę bieżącego rozwiązania i daje komórkę niepoprawną (Validity #33)."""

    def f(g: Genotype) -> tuple[float, float]:
        x = _index(space, g)
        none = space.domains[0].values.index("none")
        f1 = 1.0 + sum((e + 1) * (1 + x[e]) for e in range(6) if x[e] != none)
        f2 = 1.0 + sum((6 - e) * (1 + x[e]) for e in range(6) if x[e] != none)
        f1 += 0.1 * x[6]
        f2 += 0.1 * x[7]
        return (f1, f2)

    return f


class Counter:
    """Sztuczna funkcja celu z licznikiem prawdziwych ewaluacji."""

    def __init__(self, space: SearchSpace, f):
        from p3net.v005.common import is_valid

        self._is_valid = is_valid
        self.space = space
        self.f = f
        self.n = 0
        self.order: list[Genotype] = []
        self.values: dict[Genotype, tuple[float, float]] = {}
        self.invalid: list[Genotype] = []

    def __call__(self, g: Genotype) -> tuple[float, float]:
        if not self._is_valid(self.space, g):
            self.invalid.append(g)
        self.n += 1
        o = tuple(float(v) for v in self.f(g))
        self.order.append(g)
        self.values[g] = o
        return o

    def true_log(self, g: Genotype) -> tuple[float, float]:
        return tuple(math.log(v) for v in self.f(g))

    def evaluated_after(self, n: int) -> list[Genotype]:
        return self.order[:n]


class Trace:
    """Jeden ślad: ("event", kind, payload, n), ("fit", len, genotypy, klastry, n), ("pred", anchor, chain, wynik, n)."""

    def __init__(self, counter: Counter):
        self.c = counter
        self.items: list[tuple] = []

    def observer(self, kind: str, payload: dict) -> None:
        self.items.append(("event", kind, dict(payload), self.c.n))

    def events(self, kind: str | None = None) -> list[tuple[str, dict, int]]:
        return [(it[1], it[2], it[3]) for it in self.items if it[0] == "event" and (kind is None or it[1] == kind)]


class FakeSurrogate:
    """Podmiana `fit` / `predict_chain` na instancji (interfejsy §4; v005 runda 10) oraz — dla v006 —
    `predict_history` (interfejsy §10 I-G1). Bez `history_predictor` oryginalne `predict_history` jest tylko
    owinięte (zapis wywołania); jego domyślna treść woła `predict_chain(anchor, [h])` dla każdego h (I-G1)."""

    def __init__(self, method, counter: Counter, trace: Trace, predictor, history_predictor=None):
        self.c = counter
        self.trace = trace
        self.predictor = predictor
        method.surrogate.fit = self.fit
        method.surrogate.predict_chain = self.predict_chain
        if hasattr(method, "predict_history"):  # v006; P3NetGate v005 go nie ma
            original = method.predict_history

            def predict_history(anchor, history):
                history = list(history)
                self.trace.items.append(("hist", anchor, tuple(history), self.c.n))
                if history_predictor is None:
                    return original(anchor, history)
                return [tuple(float(v) for v in history_predictor(anchor, [h], self.c)) for h in history]

            method.predict_history = predict_history

    def fit(self, history, clusters, *args, **kwargs):
        hist = list(history)
        self.trace.items.append(
            (
                "fit",
                len(hist),
                frozenset(o.genotype for o in hist),
                frozenset(tuple(c) for c in clusters),
                self.c.n,
            )
        )

    def predict_chain(self, anchor, chain):
        chain = list(chain)
        p = tuple(float(v) for v in self.predictor(anchor, chain, self.c))
        self.trace.items.append(("pred", anchor, tuple(chain), p, self.c.n))
        return p


def _stable_code(g: Genotype) -> int:
    """Kod genotypu niezależny od PYTHONHASHSEED."""
    return sum((i + 1) * (sum(map(ord, repr(v))) % 97) for i, v in enumerate(g.values))


def pred_oracle_anchor(anchor, chain, c: Counter):
    """Prawdziwe log-cele ostatniego elementu łańcucha + przesunięcie zależne od kotwicy (zmiana kotwicy zmienia
    każdą predykcję — W-Q5). Nie liczy ewaluacji."""
    t = c.true_log(chain[-1])
    off = 1e-3 * (1 + _stable_code(anchor.genotype) % 101)
    return (t[0] + off, t[1] - off)


def pred_oracle_shifted(anchor, chain, c: Counter):
    """`pred_oracle_anchor` obniżona o 0,5 na obu celach: kandydat bywa poniżej progu historii, ale nie zawsze —
    w przebiegu pojawiają się oba wyniki bramki (W-Q4 w metodzie; zmierzone: ~30 % przepuszczonych przy 10 × 2,
    b = 200, seedy 11 i 13)."""
    t = pred_oracle_anchor(anchor, chain, c)
    return (t[0] - 0.5, t[1] - 0.5)


def pred_split(anchor, chain, c: Counter):
    """+1e9 dla genotypów z H_t, −1e9 dla pozostałych: próg = +∞ względem każdego kandydata spoza H_t (W-Q12)."""
    return (1e9, 1e9) if chain[-1] in c.values else (-1e9, -1e9)


def pred_minus_inf(anchor, chain, c: Counter):
    """Kandydat −1e9 (W-Q12: kandydat −∞; v005: predykcja dominuje każdą wartość — bramka przyjmuje)."""
    return (-1e9, -1e9)


def pred_plus_inf(anchor, chain, c: Counter):
    """Historia +1e9 (W-Q12: historia +∞ → próg +∞; interfejsy §10 I-G1)."""
    return (1e9, 1e9)


def pred_const(anchor, chain, c: Counter):
    """Stała predykcja: kandydat zawsze równy progowi → nierówność ścisła odrzuca (W-Q3) — każdy krok odrzucony."""
    return (0.5, 0.5)


def drive(method, objective: Counter, budget: int, max_rounds: int = 10**6) -> RunState:
    state = RunState(history=[], evaluations_used=0)
    for _ in range(max_rounds):
        proposals = method.propose(state)
        if not proposals:
            return state
        obs = [Observation(g, objective(g)) for g in proposals]
        state.history.extend(obs)
        state.evaluations_used += len(obs)
        assert state.evaluations_used <= budget, "metoda przekroczyła budżet (K-2)"
        method.update(state, obs)
    raise AssertionError("metoda nie zatrzymała się")


def build_gate(gate, space, budget, seed, predictor, *, objective=None, history_predictor=None):
    c = Counter(space, objective or make_objective(space))
    tr = Trace(c)
    m = gate.P3NetQuantileGate(space, budget, random.Random(seed), observer=tr.observer)
    FakeSurrogate(m, c, tr, predictor, history_predictor)
    return m, c, tr


def run_gate(gate, space, budget, seed, predictor, *, objective=None, history_predictor=None):
    m, c, tr = build_gate(gate, space, budget, seed, predictor, objective=objective, history_predictor=history_predictor)
    drive(m, c, budget)
    return m, c, tr


def gate_steps(tr: Trace) -> list[dict]:
    """Każde zdarzenie `cluster_step` z wywołaniami `predict_chain` i `predict_history` od poprzedniego zdarzenia
    i licznikami ewaluacji."""
    steps, group, hists, prev_n = [], [], [], 0
    for it in tr.items:
        if it[0] == "pred":
            group.append(it)
        elif it[0] == "hist":
            hists.append(it)
        elif it[0] == "event":
            _, kind, payload, n = it
            if kind == "cluster_step":
                steps.append({"p": payload, "preds": group, "hists": hists, "n_before": prev_n, "n_at": n})
            group, hists, prev_n = [], [], n
    return steps


def mixing_phases(tr: Trace) -> list[list[tuple[str, dict, int]]]:
    """Zdarzenia między `fihc_end` a kończącym iterację `iteration` (faza mieszania jednej iteracji)."""
    phases, cur = [], None
    for kind, p, n in tr.events():
        if kind == "fihc_end":
            cur = [(kind, p, n)]
        elif kind == "iteration":
            if cur is not None:
                cur.append((kind, p, n))
                phases.append(cur)
            cur = None
        elif cur is not None:
            cur.append((kind, p, n))
    return phases


def nondominated(points) -> list[tuple[float, float]]:
    pts = list(dict.fromkeys(tuple(p) for p in points))
    return [p for p in pts if not any(dominates(q, p) for q in pts)]


def _tuple2(x) -> tuple[float, float]:
    return tuple(float(v) for v in x)


# ---------------------------------------------------------------------------------------------------------------
# W-Q1–W-Q4: czyste funkcje progu i bramki
# ---------------------------------------------------------------------------------------------------------------


def test_W_Q1_alpha_one_passes_only_when_better_than_all_history(gate):
    """W-Q1: „α = 1: kandydat przechodzi tylko, gdy jego predykcja jest lepsza od wszystkich predykcji historii
    na obu celach” (D-Q2, D-Q7: α = 1 na starcie; Bartnik Z-B1′: „α = 1 → lepsza od wszystkich”)."""
    hist = [(1.0, 5.0), (2.0, 4.0), (3.0, 3.0), (2.5, 6.0)]
    assert gate.quantile_threshold([h[0] for h in hist], 1.0) == 1.0
    assert gate.quantile_threshold([h[1] for h in hist], 1.0) == 3.0
    assert gate.gate_passes((0.5, 2.9), hist, 1.0) is True
    # lepszy od większości, ale nie od wszystkich na f1
    assert gate.gate_passes((1.5, 2.0), hist, 1.0) is False
    # lepszy od wszystkich na f1, nie od wszystkich na f2
    assert gate.gate_passes((0.0, 3.5), hist, 1.0) is False
    # gorszy od wszystkich
    assert gate.gate_passes((9.0, 9.0), hist, 1.0) is False


def test_W_Q2_better_on_one_objective_only_does_not_pass(gate):
    """W-Q2: „Kandydat lepszy na jednym celu i gorszy od progu na drugim nie przechodzi” (D-Q2: na **obu** celach)."""
    hist = [(float(i), float(10 - i)) for i in range(11)]
    alpha = 0.5
    t1 = gate.quantile_threshold([h[0] for h in hist], alpha)
    t2 = gate.quantile_threshold([h[1] for h in hist], alpha)
    assert gate.gate_passes((t1 - 3.0, t2 + 1.0), hist, alpha) is False
    assert gate.gate_passes((t1 + 1.0, t2 - 3.0), hist, alpha) is False
    assert gate.gate_passes((t1 - 3.0, t2 - 3.0), hist, alpha) is True  # kontrola: oba lepsze → przechodzi


@pytest.mark.parametrize("alpha", [1.0, 0.7, 0.35, 0.1])
def test_W_Q3_equality_with_threshold_does_not_pass(gate, alpha):
    """W-Q3: „Równość z progiem nie przechodzi (nierówność ścisła)” (D-Q2: „ściśle lepsza”)."""
    rng = np.random.default_rng(DATA_SEED)
    hist = [tuple(float(v) for v in row) for row in rng.normal(size=(9, 2))]
    t1 = float(np.quantile([h[0] for h in hist], 1 - alpha, method="linear"))
    t2 = float(np.quantile([h[1] for h in hist], 1 - alpha, method="linear"))
    assert gate.gate_passes((t1, t2), hist, alpha) is False
    assert gate.gate_passes((t1, t2 - 1.0), hist, alpha) is False
    assert gate.gate_passes((t1 - 1.0, t2), hist, alpha) is False
    below = (float(np.nextafter(t1, -np.inf)), float(np.nextafter(t2, -np.inf)))
    assert gate.gate_passes(below, hist, alpha) is True


@pytest.mark.parametrize("alpha", [1.0, 0.999, 0.9, 0.5, 0.25, 0.01, 0.0])
def test_W_Q4_threshold_is_numpy_linear_quantile_at_one_minus_alpha(gate, alpha):
    """W-Q4: „Próg = numpy.quantile(…, 1 − α, method="linear") na predykcjach historii w skali log” (D-Q4;
    Bartnik `bartnik.py:73-75`, Q-12). Dane asymetryczne: (1 − α)-kwantyl ≠ α-kwantyl (v005 Bartnik)."""
    rng = np.random.default_rng(DATA_SEED + 1)
    data = list(rng.exponential(size=17) - 3.0)
    expected = float(np.quantile(data, 1 - alpha, method="linear"))
    assert gate.quantile_threshold(data, alpha) == expected
    assert gate.quantile_threshold(list(reversed(data)), alpha) == expected


def test_W_Q4_threshold_on_log_values_as_given(gate):
    """W-Q4: próg liczony liniową interpolacją na wartościach podanych (już w skali log), bez przekształceń:
    przy historii {0, 10} i α = 0,5 próg = 5 (w skali exp byłby log((1 + e^10)/2) ≈ 9,3)."""
    hist = [(0.0, 0.0), (10.0, 10.0)]
    assert gate.quantile_threshold([0.0, 10.0], 0.5) == 5.0
    assert gate.gate_passes((7.0, 4.0), hist, 0.5) is False
    assert gate.gate_passes((4.0, 4.0), hist, 0.5) is True


def test_W_Q4_threshold_separately_per_objective(gate):
    """W-Q4: „osobno dla każdego celu”. f1 historii w [0, 1], f2 w [100, 101]: wspólny kwantyl z obu kolumn
    (≈ 50) dałby inną decyzję niż kwantyle kolumn (≈ 0,5 i ≈ 100,5)."""
    hist = [(i / 10, 100 + i / 10) for i in range(11)]
    assert gate.gate_passes((0.4, 100.4), hist, 0.5) is True
    assert gate.gate_passes((0.4, 100.6), hist, 0.5) is False
    assert gate.gate_passes((0.6, 100.4), hist, 0.5) is False


def test_W_Q4_gate_decision_equals_per_objective_threshold_rule(gate):
    """W-Q1–W-Q4 razem: decyzja `gate_passes` = (c_j < quantile_threshold(historia celu j, α)) dla obu j
    (interfejsy §4), na 300 losowych przypadkach (seed DATA_SEED + 2)."""
    rng = np.random.default_rng(DATA_SEED + 2)
    for _ in range(300):
        n = int(rng.integers(1, 12))
        hist = [tuple(float(v) for v in row) for row in rng.normal(size=(n, 2))]
        alpha = float(rng.choice([1.0, 0.999, 0.8, 0.5, 0.2, rng.uniform()]))
        cand = tuple(float(v) for v in rng.normal(size=2))
        expected = all(
            cand[j] < float(np.quantile([h[j] for h in hist], 1 - alpha, method="linear")) for j in (0, 1)
        )
        assert gate.gate_passes(cand, hist, alpha) is expected


# ---------------------------------------------------------------------------------------------------------------
# W-Q4, W-Q5: bramka w metodzie (zdarzenia `cluster_step`)
# ---------------------------------------------------------------------------------------------------------------


def _gated_steps(steps):
    """Kroki, które przechodzą przez bramkę: zmiana i poprawny kandydat (I-G2: pola `changed`, `valid`)."""
    return [s for s in steps if s["p"].get("changed") and s["p"].get("valid", True) and s["preds"]]


@pytest.mark.parametrize("seed", [11, 12])
def test_W_Q5_reference_predictions_use_candidate_anchor(gate, seed):
    """W-Q5: „Predykcje historii liczone względem tej samej kotwicy co kandydat; zmiana kotwicy zmienia wszystkie
    predykcje” (D-Q3, G2-D11: każda pozycja H_t przewidywana względem bieżącego rozwiązania, łańcuch długości 1).

    Sprawdzane na każdym kroku bramki: jedna kotwica (bieżące rozwiązanie z prawdziwymi celami), po jednym wywołaniu
    na każdy element H_t i jedno na kandydata, `reference_log_preds` = predykcje dla H_t przy tej kotwicy. Sztuczny
    surogat przesuwa predykcje zależnie od kotwicy, więc zmiana kotwicy zmienia każdą predykcję."""
    space = int_space(MIX_N, MIX_K)
    m, c, tr = run_gate(gate, space, MIX_BUDGET, seed, pred_oracle_anchor)
    steps = _gated_steps(gate_steps(tr))
    assert len(steps) >= 50, "za mało kroków bramki, test byłby pusty"
    anchors_seen = set()
    for s in steps:
        p, preds = s["p"], s["preds"]
        anchors = {(a.genotype, _tuple2(a.objectives)) for (_, a, *_r) in preds}
        assert len(anchors) == 1, "predykcje jednego kroku z różnymi kotwicami"
        ((ag, ao),) = anchors
        assert ag == p["current"], "kotwica ≠ bieżące rozwiązanie"
        assert ao == c.values[ag], "kotwica bez prawdziwych celów bieżącego rozwiązania"
        assert all(len(ch) == 1 for (_, _, ch, *_r) in preds), "łańcuch długości ≠ 1 (D-Q3)"
        n_at_preds = {it[4] for it in preds}
        assert len(n_at_preds) == 1
        history = c.evaluated_after(n_at_preds.pop())
        got = Multiset(ch[0] for (_, _, ch, *_r) in preds)
        assert got == Multiset(history) + Multiset([p["candidate"]]), "wywołania ≠ H_t + kandydat"
        refs = sorted(_tuple2(r) for r in p["reference_log_preds"])
        anchor = preds[0][1]
        assert refs == sorted(pred_oracle_anchor(anchor, [h], c) for h in history)
        # I-G1: jedno wywołanie predict_history na krok, z kotwicą kandydata i całą H_t
        assert len(s["hists"]) == 1, "predict_history wywołane ≠ 1 raz w kroku bramki"
        _, h_anchor, h_hist, _n = s["hists"][0]
        assert h_anchor.genotype == ag and _tuple2(h_anchor.objectives) == ao
        assert Multiset(h_hist) == Multiset(history), "predict_history nie dostało całej H_t"
        anchors_seen.add(ag)
    assert len(anchors_seen) >= 5, "kotwica nie zmieniła się w przebiegu, test byłby pusty"


@pytest.mark.parametrize("seed", [11, 13])
def test_W_Q4_method_thresholds_and_decision_from_reference_predictions(gate, seed):
    """W-Q4 (i W-Q1–W-Q3 w metodzie): w zdarzeniu `cluster_step` progi = numpy.quantile(predykcje historii celu j,
    1 − α, "linear") na wartościach zwróconych przez surogat (skala log, bez przekształceń); `candidate_log_pred` =
    predykcja kandydata przy tej samej kotwicy; `gate_passed` ⇔ ściśle poniżej progu na obu celach (D-Q2, D-Q4).
    Historia: `predict_history` = predykcja „oracle” zależna od kotwicy (I-G1); kandydat: ta sama predykcja obniżona
    o 0,5 — w przebiegu muszą wystąpić oba wyniki bramki (inaczej decyzja nie byłaby sprawdzona w obu kierunkach)."""
    space = int_space(MIX_N, MIX_K)
    m, c, tr = run_gate(gate, space, MIX_BUDGET, seed, pred_oracle_shifted, history_predictor=pred_oracle_anchor)
    steps = _gated_steps(gate_steps(tr))
    assert len(steps) >= 50, "za mało kroków bramki, test byłby pusty"
    outcomes = set()
    for s in steps:
        p = s["p"]
        refs = np.array([_tuple2(r) for r in p["reference_log_preds"]], dtype=float)
        a = float(p["alpha"])
        T = [float(np.quantile(refs[:, j], 1 - a, method="linear")) for j in (0, 1)]
        assert [float(t) for t in p["thresholds"]] == T
        anchor = s["preds"][0][1]
        assert len(s["preds"]) == 1 and s["preds"][0][2] == (p["candidate"],), "predict_chain poza kandydatem"
        history = c.evaluated_after(s["preds"][0][4])
        assert sorted(_tuple2(r) for r in p["reference_log_preds"]) == sorted(
            pred_oracle_anchor(anchor, [h], c) for h in history
        ), "reference_log_preds ≠ wynik predict_history"
        cand = pred_oracle_shifted(anchor, [p["candidate"]], c)
        assert _tuple2(p["candidate_log_pred"]) == cand
        expected = cand[0] < T[0] and cand[1] < T[1]
        assert bool(p["gate_passed"]) == expected
        outcomes.add(expected)
    assert outcomes == {True, False}, "brak obu wyników bramki, test byłby pusty"


# ---------------------------------------------------------------------------------------------------------------
# W-Q6, W-Q7: skutki decyzji bramki
# ---------------------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("seed", [5, 6])
def test_W_Q6_rejected_step_costs_nothing_and_keeps_solution(gate, seed):
    """W-Q6: „Odrzucony krok: zero prawdziwych ewaluacji, rozwiązanie bez zmian” (karta §3 krok 5; Z-G1 (4)).
    Stała predykcja → kandydat = próg → każdy krok bramki odrzucony; w fazie mieszania żadnych ewaluacji
    i bieżące rozwiązanie stałe."""
    space = int_space(MIX_N, MIX_K)
    m, c, tr = run_gate(gate, space, MIX_BUDGET, seed, pred_const)
    gated = _gated_steps(gate_steps(tr))
    assert len(gated) >= 50, "za mało kroków bramki, test byłby pusty"
    for s in gated:
        p = s["p"]
        assert not p["gate_passed"]
        assert not p["real_evaluation"]
        assert not p["accepted"]
        assert s["n_at"] == s["n_before"], "odrzucony krok kosztował ewaluację"
    phases = mixing_phases(tr)
    assert len(phases) >= 5, "za mało faz mieszania, test byłby pusty"
    for ph in phases:
        assert ph[-1][2] == ph[0][2], "prawdziwa ewaluacja w mieszaniu przy bramce odrzucającej wszystko"
        currents = {p["current"] for kind, p, _ in ph if kind == "cluster_step"}
        assert len(currents) <= 1, "rozwiązanie zmieniło się mimo odrzuconych kroków"


@pytest.mark.parametrize("seeds", [(7, 8)])
def test_W_Q7_passed_step_one_real_evaluation_and_mogomea_on_true_values(gate, seeds):
    """W-Q7: „Przepuszczony krok: jedna prawdziwa ewaluacja (albo odczyt z H_t bez kosztu), przyjęcie wg
    `mogomea_accept` na prawdziwych wartościach” (D-Q5, D-1 b, Z-G1 (3)).
    Sztuczny surogat przepuszcza każdego kandydata spoza H_t. Dla każdego przepuszczonego kroku: dokładnie jedna
    ewaluacja (kandydata), `accepted` = mogomea_accept(f(kandydat), f(bieżące), archiwum ND przed krokiem); kolejny
    krok iteracji startuje z kandydata, gdy przyjęty, a z poprzedniego rozwiązania, gdy odrzucony."""
    from p3net.v005.p3.mixing import mogomea_accept

    n_passed = 0
    outcomes = set()
    for seed in seeds:
        space = int_space(12, 2)
        m, c, tr = run_gate(gate, space, 250, seed, pred_split)
        for s in gate_steps(tr):
            p = s["p"]
            if not (p.get("changed") and p.get("gate_passed")):
                continue
            n_passed += 1
            cand, cur = p["candidate"], p["current"]
            assert cand not in c.evaluated_after(s["n_before"])
            assert s["n_at"] == s["n_before"] + 1, "przepuszczony krok ≠ jedna prawdziwa ewaluacja"
            assert c.order[s["n_at"] - 1] == cand, "oceniono inny genotyp niż kandydat"
            assert p["real_evaluation"]
            archive = nondominated(c.values[g] for g in c.order[: s["n_at"] - 1])
            expected = mogomea_accept(c.values[cand], c.values[cur], archive)
            assert bool(p["accepted"]) == expected, "przyjęcie ≠ mogomea_accept na prawdziwych wartościach"
            outcomes.add(expected)
        for ph in mixing_phases(tr):
            cs = [p for kind, p, _ in ph if kind == "cluster_step"]
            for prev, nxt in zip(cs, cs[1:]):
                applied = prev["candidate"] if prev.get("accepted") else prev["current"]
                assert nxt["current"] == applied, "stan rozwiązania po kroku niezgodny z decyzją"
    assert n_passed >= 20, "za mało przepuszczonych kroków, test byłby pusty"
    assert outcomes == {True, False}, "brak obu wyników mogomea_accept, test byłby pusty"


@pytest.mark.parametrize("seed", [9, 10])
def test_W_Q7_passed_candidate_from_history_read_without_cost(gate, seed):
    """W-Q7: „… (albo odczyt z H_t bez kosztu), przyjęcie wg `mogomea_accept` na prawdziwych wartościach”; D-Q1:
    bramka działa także dla kandydata z H_t. Historia +1e9, kandydat −1e9 (interfejsy §10 I-G1) → każdy krok bramki
    przechodzi. Kandydat z H_t: zero ewaluacji, `real_evaluation = False` (odpowiedź Q2-23 (B), §10 I-G2: pole liczy
    koszt), `accepted` = mogomea_accept(f(kandydat) z H_t, f(bieżące), archiwum ND przed krokiem). Kandydat spoza H_t:
    jedna ewaluacja, `real_evaluation = True`."""
    from p3net.v005.p3.mixing import mogomea_accept

    space = int_space(MIX_N, MIX_K)
    m, c, tr = run_gate(gate, space, MIX_BUDGET, seed, pred_minus_inf, history_predictor=pred_plus_inf)
    from_history = 0
    for s in _gated_steps(gate_steps(tr)):
        p = s["p"]
        assert p["gate_passed"], "przy progu +∞ i kandydacie −∞ krok nie przeszedł bramki"
        cand, cur = p["candidate"], p["current"]
        before = c.evaluated_after(s["n_before"])
        if cand in before:
            from_history += 1
            assert s["n_at"] == s["n_before"], "odczyt kandydata z H_t kosztował ewaluację"
            assert p["real_evaluation"] is False, "real_evaluation ≠ False przy odczycie z H_t (Q2-23)"
        else:
            assert s["n_at"] == s["n_before"] + 1 and c.order[s["n_at"] - 1] == cand
            assert p["real_evaluation"] is True
        archive = nondominated(c.values[g] for g in before)
        assert bool(p["accepted"]) == mogomea_accept(c.values[cand], c.values[cur], archive)
    assert from_history >= 1, "żaden kandydat z H_t, test byłby pusty"


# ---------------------------------------------------------------------------------------------------------------
# W-Q8: harmonogram α
# ---------------------------------------------------------------------------------------------------------------


def _alpha_check(gate, space, budget, seed, predictor):
    m, c, tr = build_gate(gate, space, budget, seed, predictor)
    assert m.alpha == 1.0, "α ≠ 1 na starcie runu"
    drive(m, c, budget)
    alphas_by_iter: list[list[float]] = [[]]
    changed: list[bool] = []
    iter_alpha: list[float] = []
    n_at_iter: list[int] = []
    for kind, p, n in tr.events():
        if kind == "cluster_step" and p.get("changed") and p.get("valid", True) and p.get("alpha") is not None:
            alphas_by_iter[-1].append(float(p["alpha"]))
        elif kind == "iteration":
            changed.append(bool(p["archive_changed"]))
            iter_alpha.append(float(p["alpha"]))
            n_at_iter.append(n)
            alphas_by_iter.append([])
    # archive_changed zgodne z prawdziwymi ewaluacjami iteracji
    prev_n = 0
    for k, n in enumerate(n_at_iter):
        before = set(nondominated(c.values[g] for g in c.order[:prev_n]))
        after = set(nondominated(c.values[g] for g in c.order[:n]))
        assert changed[k] == (before != after), "archive_changed niezgodne ze zmianą archiwum elitarnego"
        prev_n = n
    expected = 1.0
    seq = []
    for k, alphas in enumerate(alphas_by_iter):
        for a in alphas:
            assert math.isclose(a, expected, rel_tol=1e-12, abs_tol=0.0), "α niezgodne z harmonogramem D-Q7"
        seq.append(expected)
        if k < len(changed):
            expected = 1.0 if changed[k] else expected * GAMMA
            # I-G3: `iteration["alpha"]` = α po aktualizacji
            ok = math.isclose(iter_alpha[k], expected, rel_tol=1e-12, abs_tol=0.0)
            assert ok, "iteration[alpha] ≠ α po aktualizacji"
    return alphas_by_iter, seq


def test_W_Q8_alpha_schedule_decay_and_reset(gate):
    """W-Q8: „α: × 0,999 po iteracji bez zmiany archiwum; reset do 1 po zmianie” (D-Q7; Bartnik B5, Z-B3:
    iteracja = jedno nowe rozwiązanie przez piramidę). α na starcie = 1; α w każdym kroku bramki = wartość
    harmonogramu dla jego iteracji; `iteration["alpha"]` = α po aktualizacji (interfejsy §10 I-G3, Q2-04 (c));
    `archive_changed` sprawdzane na prawdziwych ewaluacjach, także dla iteracji przerwanej budżetem (Q2-29 (A))."""
    decayed = reset = False
    for seed in (21, 22, 23):
        alphas_by_iter, _ = _alpha_check(gate, int_space(4, 3), 45, seed, pred_oracle_anchor)
        seen_low = False
        for alphas in alphas_by_iter:
            if any(a < 1.0 for a in alphas):
                decayed = seen_low = True
            elif alphas and seen_low and all(a == 1.0 for a in alphas):
                reset = True
    assert decayed, "żadna iteracja bez zmiany archiwum przed krokiem bramki, test byłby pusty"
    assert reset, "brak resetu α po spadku, test byłby pusty"


def test_W_Q8_alpha_independent_between_runs(gate):
    """W-Q8: „α niezależne między runami”: dwie instancje z tym samym seedem — druga, uruchomiona po zakończeniu
    pierwszej, startuje od α = 1 i ma identyczny ciąg α (stan α nie przechodzi między instancjami)."""
    space = int_space(4, 3)
    a1, _ = _alpha_check(gate, space, 40, 31, pred_oracle_anchor)
    a2, _ = _alpha_check(gate, space, 40, 31, pred_oracle_anchor)
    assert a1 == a2


# ---------------------------------------------------------------------------------------------------------------
# W-Q9: przeuczanie
# ---------------------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("seed", [41, 42])
def test_W_Q9_refit_before_prediction_iff_history_grew(gate, seed):
    """W-Q9: „Surogat przeuczony przed predykcją, gdy historia urosła od ostatniego dopasowania; nieprzeuczony, gdy
    nie” (D-Q6, S-7 a, Bartnik B6). Każda predykcja bramki następuje po dopasowaniu na całej bieżącej historii;
    dopasowanie bez nowej ewaluacji i bez zmiany drzewa (ten sam zbiór klastrów) jest błędem (Q2-05). `fit(history,
    clusters)`: `history` = wszystkie prawdziwe ewaluacje, `clusters` = drzewo poziomu, z którym trwa mieszanie
    (odpowiedź Q2-05) — klaster kroku bramki należy do drzewa ostatniego dopasowania. Zdarzenie `surrogate_fit` przy
    każdym przeuczeniu (interfejsy §4)."""
    space = int_space(6, 3)
    m, c, tr = run_gate(gate, space, 60, seed, pred_oracle_anchor)
    last_fit = None
    n_fits = n_preds = n_checked = 0
    pending_pred = False
    for it in tr.items:
        if it[0] == "fit":
            _, hlen, hset, clusters, n = it
            n_fits += 1
            assert hlen == n and hset == frozenset(c.order[:n]), "dopasowanie nie na pełnej historii H_t"
            if last_fit is not None:
                assert not (last_fit[4] == n and last_fit[3] == clusters), "przeuczenie bez nowej ewaluacji i drzewa"
            last_fit = it
        elif it[0] == "pred":
            n_preds += 1
            assert last_fit is not None, "predykcja przed pierwszym dopasowaniem"
            assert last_fit[4] == it[4], "predykcja na modelu sprzed ostatniej prawdziwej ewaluacji"
            pending_pred = True
        elif it[0] == "event":
            if it[1] == "cluster_step" and pending_pred:
                n_checked += 1
                assert tuple(it[2]["cluster"]) in last_fit[3], "klaster kroku spoza drzewa ostatniego dopasowania"
            pending_pred = False
    assert n_preds > 0 and n_fits >= 2 and n_checked > 0
    assert len(tr.events("surrogate_fit")) == n_fits, "liczba zdarzeń surrogate_fit ≠ liczba przeuczeń"


# ---------------------------------------------------------------------------------------------------------------
# W-Q10: zatrzymanie
# ---------------------------------------------------------------------------------------------------------------


def test_W_Q10_thousand_iterations_without_real_evaluation_stop_run(gate):
    """W-Q10: „1 000 kolejnych iteracji bez prawdziwej ewaluacji kończy run z powodem `exploration_collapse`
    w logu” (D-Q8, Bartnik B7). Przestrzeń 2 × 2 (4 genotypy) i budżet 50: po ocenieniu wszystkich genotypów
    każda iteracja jest bez ewaluacji; run kończy się po dokładnie 1 000 takich iteracjach (odpowiedź Q2-04 (b);
    `iteration` po każdej iteracji, także ostatniej — I-G3)."""
    space = int_space(2, 2)
    m, c, tr = run_gate(gate, space, 50, 51, pred_oracle_anchor)
    assert c.n <= 4 < 50
    assert m.stop_reason == "exploration_collapse"
    stops = tr.events("stop")
    assert stops and stops[-1][1].get("reason") == "exploration_collapse"
    n_at_iter = [n for kind, p, n in tr.events("iteration")]
    last_eval_iter = next(k for k, n in enumerate(n_at_iter) if n == c.n)
    assert len(n_at_iter) - (last_eval_iter + 1) == COLLAPSE_ITERATIONS


def test_W_Q10_budget_stop_is_not_collapse(gate):
    """W-Q10 (kontrola): run zużywający budżet kończy się powodem `budget` (interfejsy §4); innych powodów
    zatrzymania nie ma (I-G3), więc każde zdarzenie `stop` ma powód `budget`. Iteracja przerwana budżetem też
    emituje `iteration` (odpowiedź Q2-29 (A)): ostatnie `iteration` następuje po ostatniej prawdziwej ewaluacji."""
    space = int_space(6, 3)
    m, c, tr = run_gate(gate, space, 25, 52, pred_oracle_anchor)
    assert c.n == 25
    assert m.stop_reason == "budget"
    assert all(p.get("reason") == "budget" for _, p, _ in tr.events("stop"))
    iters = tr.events("iteration")
    assert iters and iters[-1][2] == c.n, "brak zdarzenia iteration po iteracji przerwanej budżetem (Q2-29)"


# ---------------------------------------------------------------------------------------------------------------
# W-Q11: kroki poza bramką
# ---------------------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("seed", [61, 62])
def test_W_Q11_invalid_genotypes_never_predicted_nor_evaluated(gate, seed):
    """W-Q11: „Kroki bez zmiany lub z niepoprawnym genotypem nie przechodzą przez bramkę i nie kosztują ewaluacji”
    (D-Q1; Validity #33). Na przestrzeni z komórką: żaden niepoprawny genotyp nie jest oceniany ani przewidywany
    (historia zawiera tylko poprawne, więc niepoprawny genotyp w predykcji byłby kandydatem przepuszczonym do bramki).
    Układ (I2-03): `make_cell_objective` — optima z jedną ścieżką, dawcy z innymi ścieżkami, mieszanie tworzy
    komórki niepoprawne; strażnik: w przebiegu jest ≥ 1 krok z niepoprawnym kandydatem."""
    from p3net.v005.common import is_valid

    space = cell_space()
    m, c, tr = run_gate(gate, space, 200, seed, pred_split, objective=make_cell_objective(space))
    assert c.invalid == [], "prawdziwa ewaluacja niepoprawnego genotypu"
    for it in tr.items:
        if it[0] in ("pred", "hist"):
            assert all(is_valid(space, g) for g in it[2]), "niepoprawny genotyp przekazany do bramki"
    n_invalid = sum(1 for s in gate_steps(tr) if s["p"].get("changed") and not is_valid(space, s["p"]["candidate"]))
    assert n_invalid >= 1, "mieszanie nie utworzyło komórki niepoprawnej, test byłby pusty"


@pytest.mark.parametrize("seed", [61, 63])
def test_W_Q11_unchanged_or_invalid_steps_skip_gate_in_events(gate, seed):
    """W-Q11: kroki bez zmiany i z niepoprawnym kandydatem emitują `cluster_step` (interfejsy §10 I-G2) z
    `changed` / `valid` odpowiednio, `gate_passed = None`, `real_evaluation = False`, `thresholds = None`,
    `reference_log_preds = None`; brak wywołań predykcji (`predict_chain`, `predict_history`) i zero ewaluacji."""
    from p3net.v005.common import is_valid

    space = cell_space()
    m, c, tr = run_gate(gate, space, 200, seed, pred_split, objective=make_cell_objective(space))
    unchanged = invalid = 0
    for s in gate_steps(tr):
        p = s["p"]
        assert bool(p["valid"]) == is_valid(space, p["candidate"]), "pole valid niezgodne z Validity #33"
        if p["changed"] and p["valid"]:
            continue
        unchanged += not p["changed"]
        invalid += bool(p["changed"]) and not p["valid"]
        assert s["preds"] == [] and s["hists"] == [], "krok bez zmiany / niepoprawny przeszedł przez bramkę"
        assert s["n_at"] == s["n_before"], "krok bez zmiany / niepoprawny kosztował ewaluację"
        assert p["gate_passed"] is None
        assert p["real_evaluation"] is False
        assert p["thresholds"] is None and p["reference_log_preds"] is None
    assert unchanged >= 1, "brak kroków bez zmiany w zdarzeniach, test byłby pusty"
    assert invalid >= 1, "brak kroków z niepoprawnym kandydatem, test byłby pusty"


# ---------------------------------------------------------------------------------------------------------------
# W-Q12: skrajność „bramka przyjmuje wszystko”
# ---------------------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("seed", [3, 4])
def test_W_Q12_accept_all_gate_matches_v005_p3netgate_history(gate, seed):
    """W-Q12: „bramka przyjmująca wszystko (próg = +∞) daje historię identyczną z P3Net-gate v005 przy bramce
    przyjmującej wszystko (porównanie z W17)”. Interfejsy §10 I-G1: historia +∞ (`predict_history` → +1e9), kandydat
    −∞ (`predict_chain` → −1e9). P3NetGate v005: `predict_chain` → −1e9 (runda 10: dominuje każdą wartość, bramka
    przyjmuje). Fit zastąpiony no-op w obu; oba `__init__` pobierają dokładnie jedno `getrandbits(64)` (odpowiedź
    Q2-02). Ten sam seed i ta sama funkcja celu ⇒ ta sama kolejność prawdziwych ewaluacji."""
    from p3net.v005.methods import P3NetGate

    space = int_space(7, 3)
    budget = 70
    m6, c6, _ = run_gate(gate, space, budget, seed, pred_minus_inf, history_predictor=pred_plus_inf)

    c5 = Counter(space, make_objective(space))
    tr5 = Trace(c5)
    m5 = P3NetGate(space, budget, random.Random(seed), observer=tr5.observer)
    FakeSurrogate(m5, c5, tr5, pred_minus_inf)
    drive(m5, c5, budget)

    assert c6.n == c5.n
    assert c6.order == c5.order, "historia P3Net-gate-q przy progu +∞ ≠ historia P3Net-gate v005"


def test_W_Q12_init_draws_exactly_one_getrandbits(gate):
    """W-Q12 / odpowiedź Q2-02 (v005 W-K6): `__init__` pobiera z `rng` dokładnie jedno `getrandbits(64)` i nic
    więcej — stan generatora po konstrukcji = stan kopii po jednym `getrandbits(64)`."""
    rng = random.Random(123)
    ref = random.Random(123)
    ref.getrandbits(64)
    gate.P3NetQuantileGate(int_space(5, 3), 30, rng)
    assert rng.getstate() == ref.getstate()


# Sanity samego testu: dane z test_W_Q4_* rozróżniają (1 − α)- i α-kwantyl (inaczej test nie wykryłby pomyłki).
def test_W_Q4_test_data_discriminates_alpha_from_one_minus_alpha():
    """W-Q4 (kontrola testu): na danych testu W-Q4 kwantyl 1 − α ≠ kwantyl α dla α ∉ {0,5}."""
    rng = np.random.default_rng(DATA_SEED + 1)
    data = list(rng.exponential(size=17) - 3.0)
    for alpha in (0.999, 0.9, 0.25, 0.01):
        assert np.quantile(data, 1 - alpha, method="linear") != np.quantile(data, alpha, method="linear")

