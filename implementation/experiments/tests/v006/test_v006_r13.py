"""Testy poziomu 1: runda R13 (sesja 3, rundy 1–3, 2026-11-30 / 12-01) — W-D32–W-D37 (część potoku), W-D28 (jedno API).

Źródła: `notes/plans/v006/g3/v006-interfaces.md` §13.23 (I-D39, I-D40, R12-C; W-D32, W-D33) i §13.24 (I-D41–I-D44;
W-D34–W-D37); §12.1 / §12.3 (`run_single_v006`, `persist_run_v006`), §12.4 I-H5 (harness = wartości domen), §13.8 (flaga
`"oracle"`), §13.15 (`"v006"["q"]`), §13.18 (kodek, W-H10), §13.20 Q3-52 i §13.21 I2-30 (wzór strażnika TGT); rejestr
`notes/plans/v006/g1/v006-g1-decisions.md` R7-B, R3-Q3, A8-II, S19, R12-A–R12-D; karty `p3net-gate-quantile.md` (D-Q1,
D-Q8) i `nashpobench2plus.md` (D-N1).

q w bazach pilotażowych (pierwsza część W-D33): `test_v006_r9.py::test_W_D23_pilot_base_holds_d_of_the_other_source`.
Odpowiedzi autora na Q3-62–Q3-68 (runda 2, `QUESTIONS_3.md`) obowiązują przed §13.23 / §13.24.

Dane: wyłącznie atrapy substratu i syntetyczne siły; konfiguracje czytane jako YAML, przestrzenie genotypów bez danych
benchmarków; pliki w katalogach tymczasowych. Żadnych danych instancji docelowych. Kod implementacji nie był czytany.
"""

from __future__ import annotations

import hashlib
import importlib
import inspect
import itertools
import json
import sys
import types
from pathlib import Path

import pytest

import test_v006_g4d as G
import test_v006_g4d_r26 as R26
import test_v006_harness as H
import test_v006_r9 as R9
from test_v006_r9 import env, measured  # noqa: F401  (fixtures)

PIPE = H.CONFIGS / "pipeline"
SS = H.CONFIGS / "search_spaces"
GATE = "v006_p3net_gate_q"
SOURCES = R9.SOURCES
SRC = SOURCES[0]  # NB201/cifar100
EX5 = {SOURCES[0]: "v006_ex5__NB201-cifar100", SOURCES[1]: "v006_ex5__NB201-ImageNet16-120"}
EX5_SEED = 31
SEEDS_Q3 = set(range(62, 92))
BUDGETS_Q3 = {50, 100, 200, 350}


def _stages():
    return importlib.import_module("p3net.v006.stages")


def _space_cfg(name: str) -> dict:
    if name.endswith("_v005"):
        return dict(H._r5().load_search_space_config(name))
    return dict(H._load(SS / f"{name}.yaml"))


def _expected_hash(arm: str, instance: str, q: int, strengths, seed: int) -> str:
    from p3net.v006.arms import arm_config, graph_hash

    cfg = arm_config(arm, "NB201", dataset=instance.split("/")[1], q_star=q, q_r_star=q, seed=seed,
                     base_strengths=strengths)
    return graph_hash(cfg["graph"])


# ==============================================================================================================
# W-D32 (I-D39, I-D40): plik oracle
# ==============================================================================================================

PAIRS15 = list(itertools.combinations(range(6), 2))
ORACLE_D = {0: {p: round(0.9 - 0.05 * t, 2) for t, p in enumerate(PAIRS15)},
            1: {p: round(0.1 + 0.05 * t, 2) for t, p in enumerate(PAIRS15)}}  # 15 par dodatnich na cel
Q_ORACLE = (10, 75)  # k = 3 i k = 12 z 15 par (D-G7, R2-D21): różne grafy
Q_BASE = 30


def _save_oracle(path: Path, *, target: str = SRC, q_star: int = 10) -> Path:
    """Q3-62: `save_oracle_strengths(base_strengths, path, *, target, q_star, manifest)`."""
    from p3net.v006.oracle import save_oracle_strengths

    path.parent.mkdir(parents=True, exist_ok=True)
    save_oracle_strengths(ORACLE_D, path, target=target, q_star=q_star, manifest={"instance": target})
    return path


def _dirs(tmp: Path) -> tuple[Path, Path]:
    """Q3-63: katalog bazy i plik oracle `<oracle_dir>/oracle__NB201__cifar100.json`; `oracle_dir` niezależny od `base_dir`."""
    return tmp / "base", tmp / "other" / "oracle_files" / "oracle__NB201__cifar100.json"


def _save_base(base: Path) -> Path:
    from p3net.v006.graph import save_base_strengths

    p = H._strengths_path(base, SRC)
    p.parent.mkdir(parents=True, exist_ok=True)
    save_base_strengths(H.STRENGTHS, p, target=SRC, sources=(SOURCES[1],), q_star=Q_BASE, q_r_star=Q_BASE)
    return p


def _run_ex5(arm: str, tmp: Path, sub=None):
    """Run EX5 (b = 350, seed 31) z plikami w katalogu tymczasowym (Q3-63: `base_dir`, `oracle_dir`)."""
    base, ofile = _dirs(tmp)
    return H._rx().run_single_v006(H._method_cfg_for(arm), _space_cfg(EX5[SRC]), 350, EX5_SEED,
                                   substrate=H.FakeSubstrate() if sub is None else sub, base_dir=base,
                                   oracle_dir=ofile.parent)


def test_W_D32_oracle_dir_default():
    """Q3-63 (I-D38): `run_single_v006(..., oracle_dir=None)`; `ORACLE_DIR` = `results/v006/oracle` (obok `BASE_DIR`
    w `run_experiment_v006`), różny od katalogu bazy zamrażanego na G6b."""
    rx = H._rx()
    assert inspect.signature(rx.run_single_v006).parameters["oracle_dir"].default is None
    assert Path(rx.ORACLE_DIR).parts[-3:] == ("results", "v006", "oracle")
    assert Path(rx.ORACLE_DIR).parent == Path(rx.BASE_DIR).parent


@pytest.mark.parametrize("q", Q_ORACLE)
def test_W_D32_oracle_run_uses_strengths_and_q_of_oracle_file(q, tmp_path):
    """W-D32 (I-D39, I-D40): oracle-KG w EX5 — graf = graf z sił i `q_star` pliku oracle, `"v006"["q"]` = `q_star` pliku
    (§13.15), także gdy baza tej instancji ma inne siły i q* = 30; dwa pliki o różnym `q_star` dają różne grafy (brak
    stałej)."""
    from p3net.v006.arms import graph_hash

    base, ofile = _dirs(tmp_path)
    _save_base(base)
    _save_oracle(ofile, q_star=q)
    res = _run_ex5("oracle-KG", tmp_path)
    want = {x: _expected_hash("oracle-KG", SRC, x, ORACLE_D, EX5_SEED) for x in Q_ORACLE}
    assert len(set(want.values())) == 2, "grafy dla obu q identyczne — test nie rozróżnia q"
    assert graph_hash(res.method.config()["graph"]) == want[q]
    rec = H._persist(res, tmp_path / "raw", "v006_oracle_kg", EX5[SRC], seed=EX5_SEED)
    assert rec["v006"]["q"] == q and rec["v006"]["graph_hash"] == want[q]


@pytest.mark.parametrize("base_state", ["valid", "broken", "absent"])
def test_W_D32_oracle_reads_only_oracle_file(base_state, tmp_path):
    """W-D32 (I-D39 „czyta wyłącznie plik oracle”): plik bazy obecny, uszkodzony albo brak — run przechodzi, otwarty
    plik oracle, plik bazy nieotwarty."""
    base, ofile = _dirs(tmp_path)
    bfile = H._strengths_path(base, SRC)
    if base_state == "valid":
        _save_base(base)
    elif base_state == "broken":
        bfile.parent.mkdir(parents=True)
        bfile.write_text("{ to nie jest JSON", encoding="utf-8")
    _save_oracle(ofile)
    rec = H.OpenRecorder()
    with pytest.MonkeyPatch.context() as mp:
        rec.install(mp)
        _run_ex5("oracle-KG", tmp_path)
    assert str(ofile.resolve()) in rec.paths
    assert str(bfile.resolve()) not in rec.paths


@pytest.mark.parametrize("arm", ["KG", "KG-random", "weak", "bad"])
def test_W_D32_other_graph_arms_do_not_read_oracle_file(arm, tmp_path):
    """W-D32 (I-D39), kontrola odwrotna: inne ramię grafowe w EX5 czyta bazę; pliku oracle nie otwiera, nawet
    uszkodzonego; `"v006"["q"]` = 30 z bazy."""
    base, ofile = _dirs(tmp_path)
    bfile = _save_base(base)
    ofile.parent.mkdir(parents=True)
    ofile.write_text("{ to nie jest JSON", encoding="utf-8")
    rec = H.OpenRecorder()
    with pytest.MonkeyPatch.context() as mp:
        rec.install(mp)
        res = _run_ex5(arm, tmp_path)
    assert str(bfile.resolve()) in rec.paths
    assert str(ofile.resolve()) not in rec.paths
    assert H._persist(res, tmp_path / "raw", f"v006_{arm}", EX5[SRC], seed=EX5_SEED)["v006"]["q"] == Q_BASE


def _spoil(path: Path, how: str) -> None:
    doc = json.loads(path.read_text(encoding="utf-8"))
    assert doc["oracle"] is True
    if how == "flag_removed":
        del doc["oracle"]
    elif how == "flag_false":
        doc["oracle"] = False
    elif how == "bad_hash":
        key = sorted(doc["strengths"])[0]
        doc["strengths"][key][0][2] = float(doc["strengths"][key][0][2]) + 0.123
    path.write_text(json.dumps(doc), encoding="utf-8")


@pytest.mark.parametrize("how", ["flag_removed", "flag_false", "bad_hash", "plain_base_file", "other_target", "missing"])
def test_W_D32_oracle_refuses_bad_file_before_first_evaluation(how, tmp_path):
    """W-D32 (I-D39 „odrzuca plik bez flagi”; I-D38 zła suma; W-C2 inny cel; I-D2 brak pliku): pod ścieżką oracle plik
    bez flagi, z flagą `false`, zwykły plik bazy, ze złą sumą, innego celu albo brak pliku → `ValueError`, 0 zapytań;
    poprawny plik bazy obok nie zastępuje pliku oracle. Przyjęcie dobrego pliku: testy wyżej."""
    base, ofile = _dirs(tmp_path)
    bfile = _save_base(base)
    if how == "plain_base_file":
        ofile.parent.mkdir(parents=True)
        ofile.write_bytes(bfile.read_bytes())
    elif how != "missing":
        _save_oracle(ofile, target=SOURCES[1] if how == "other_target" else SRC)
        _spoil(ofile, how)
    sub = H.FakeSubstrate()
    with pytest.raises(ValueError):
        _run_ex5("oracle-KG", tmp_path, sub)
    assert sub.f1_calls == 0


def _bridge(arm: str, path: Path):
    from methods.v006_adapter import build_v006_method

    cfg = H._method_cfg_for(arm)
    return build_v006_method(cfg["method"], cfg["params"], search_space=G._nb201_space(), budget=350, seed=EX5_SEED,
                             instance=SRC, base_strengths_file=path, shadow_objective=H.fake_objectives)


@pytest.mark.parametrize("arm", ["KG", "KG-random", "weak", "bad"])
def test_W_D32_bridge_other_arms_refuse_real_oracle_file(arm, tmp_path):
    """W-D32 (I-D39): most z plikiem zapisanym przez `save_oracle_strengths` → `ValueError` dla każdego innego ramienia
    grafowego; kontrola: ten sam plik przyjęty dla oracle-KG. (Sama flaga na zwykłym pliku: `test_W_D2_*`.)"""
    p = _save_oracle(tmp_path / "oracle__NB201__cifar100.json")
    assert _bridge("oracle-KG", p).config()["arm"] == "oracle-KG"
    with pytest.raises(ValueError):
        _bridge(arm, p)


def test_W_D32_kg_run_refuses_oracle_file_in_base_place(tmp_path):
    """W-D32 (I-D39): plik oracle skopiowany pod `base_strengths_path` → run KG odmawia przed pierwszym zapytaniem."""
    base, ofile = _dirs(tmp_path)
    _save_oracle(ofile)
    bfile = H._strengths_path(base, SRC)
    bfile.parent.mkdir(parents=True)
    bfile.write_bytes(ofile.read_bytes())
    sub = H.FakeSubstrate()
    with pytest.raises(ValueError):
        _run_ex5("KG", tmp_path, sub)
    assert sub.f1_calls == 0


# ==============================================================================================================
# W-D33 (R12-C): KG w EX5 na bazie pilotażowej
# ==============================================================================================================


@pytest.mark.parametrize("arm", ["KG", "KG-random"])
@pytest.mark.parametrize("pilot,other", [(SOURCES[0], SOURCES[1]), (SOURCES[1], SOURCES[0])])
def test_W_D33_kg_in_ex5_has_nonempty_graph(pilot, other, arm, measured):  # noqa: F811
    """W-D33 (§13.23 R12-C): ramię w EX5 na bazie zapisanej przez `measure_nb201` (atrapy) — graf celu k niepusty
    dokładnie wtedy, gdy P⁺_k > 0; `"v006"["q"]` = 30; KG: graf = graf z sił pliku przy q* = 30; graf ≠ graf V0."""
    from p3net.v006.arms import graph_hash

    d = R9._norm_strengths(R9._call_for(measured["calls"], other)["out"]["D"])
    p_plus = {k: sum(1 for v in m.values() if v > 0) for k, m in d.items()}
    assert sum(p_plus.values()) > 0, "P+ puste na atrapie — test byłby pusty"
    res = H._run(H._method_cfg_for(arm), _space_cfg(EX5[pilot]), 350, EX5_SEED, H.FakeSubstrate(), measured["out"])
    g = res.method.config()["graph"]
    for k, edges in enumerate((g.edges_f1, g.edges_f2)):
        assert bool(edges) == (p_plus[k] > 0), (k, p_plus)
    assert graph_hash(g) != graph_hash(None)
    if arm == "KG":
        assert graph_hash(g) == _expected_hash("KG", pilot, 30, d, EX5_SEED)
    rec = H._persist(res, measured["out"] / "raw", f"v006_{arm}", EX5[pilot], seed=EX5_SEED)
    assert rec["v006"]["q"] == 30


# ==============================================================================================================
# W-D34 (I-D41): metoda v006_p3net_gate_q
# ==============================================================================================================

GATE_B, GATE_SEED = 120, 62
GATE_SPACES = {"IIPLUS": ("nas_hpo_bench_ii_plus_v006", 12), "NB201_v005": ("nas_bench_201_v005", 200),
               "NB201_source": ("nb201_source_cifar100_v006", 200)}
NONE = "none"


def _cell_objectives(values) -> tuple[float, float]:
    """Cele > 0 (skala log surogatu); każda krawędź ≠ `'none'` kosztuje (f1 rosnąca, f2 malejąca waga), więc metoda bez
    sprawdzenia poprawności dochodzi do komórek bez ścieżki."""
    v = tuple(values)
    f1 = 1.0 + sum((e + 1) * (1 + H._h(v[e]) % 3) for e in range(6) if v[e] != NONE)
    f2 = 1.0 + sum((6 - e) * (1 + H._h(v[e]) % 3) for e in range(6) if v[e] != NONE)
    f1 += sum(H._h((i, x)) for i, x in enumerate(v)) / 970.0
    f2 += sum(97 - H._h((i, x)) for i, x in enumerate(v)) / 970.0
    return (f1, f2)


class CellSubstrate(R26.DomainCheckingSubstrate):
    """Atrapa z rejestrem wartości spoza domen i komórek bez ścieżki (W-H10), cele `_cell_objectives`."""

    def query_f1(self, genotype, fidelity):
        super().query_f1(genotype, fidelity)
        return _cell_objectives(genotype.values)[0]

    def analytic_f2(self, genotype):
        self._check(genotype)
        return _cell_objectives(genotype.values)[1]


def _even(genotype) -> bool:
    return sum((i + 1) * int(v) for i, v in enumerate(genotype.values)) % 2 == 0


def _gate_run(key: str, tmp: Path, *, seed: int = GATE_SEED, stop_at: int | None = None, budget: int = GATE_B,
              fake_surrogate: bool = False) -> dict:
    """Run bramki przez `run_single_v006` z atrapą; rejestr propozycji i obserwacji metody (`P3NetQuantileGate`) oraz
    liczby `PairwiseSurrogate.fit`. `stop_at`: symulacja `exploration_collapse` po tylu ewaluacjach (pusta propozycja,
    `stop_reason` ustawiony jak po D-Q8) — 1 000 iteracji bez ewaluacji sprawdza W-Q10 (sesja 2). Zdarzenia bramki
    zapisuje osobny obserwator dołożony w `__init__` (obserwator adaptera działa dalej). `fake_surrogate`: predykcje
    historii = 0, kandydat −1 (parzysty `_even`) albo +1 na obu celach — bramka przepuszcza dokładnie parzystych przy
    każdym α."""
    from p3net.v005.surrogates.pairwise import PairwiseSurrogate
    from p3net.v006.gate import P3NetQuantileGate

    name, epochs = GATE_SPACES[key]
    cfg = _space_cfg(name)
    domains = [tuple(d.values) for d in R26._space(cfg).domains]
    sub = CellSubstrate(epochs, domains, R26._cell_edges())
    proposed, observed, fits, events = [], [], [], []
    init = P3NetQuantileGate.__init__

    def rec_init(self, *a, observer=None, **k):
        def tee(event, payload):
            events.append((event, dict(payload)))
            if observer is not None:
                observer(event, payload)

        init(self, *a, observer=tee, **k)

    propose, update, fit = P3NetQuantileGate.propose, P3NetQuantileGate.update, PairwiseSurrogate.fit

    def rec_propose(self, state, *a, **k):
        if stop_at is not None and state.evaluations_used >= stop_at:
            self.stop_reason = "exploration_collapse"
            return []
        out = list(propose(self, state, *a, **k))
        proposed.extend(tuple(g.values) for g in out)
        return out

    def rec_update(self, state, observations, *a, **k):
        observations = list(observations)
        observed.extend(tuple(o.genotype.values) for o in observations)
        return update(self, state, observations, *a, **k)

    def rec_fit(self, *a, **k):
        fits.append(1)
        return None if fake_surrogate else fit(self, *a, **k)

    def fake_chain(self, anchor, chain, *a, **k):
        return (-1.0, -1.0) if _even(list(chain)[-1]) else (1.0, 1.0)

    def fake_history(self, anchor, history, *a, **k):
        return [(0.0, 0.0) for _ in history]

    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(P3NetQuantileGate, "propose", rec_propose)
        mp.setattr(P3NetQuantileGate, "update", rec_update)
        mp.setattr(PairwiseSurrogate, "fit", rec_fit)
        mp.setattr(P3NetQuantileGate, "__init__", rec_init)
        if fake_surrogate:
            mp.setattr(PairwiseSurrogate, "predict_chain", fake_chain)
            mp.setattr(P3NetQuantileGate, "predict_history", fake_history)
        res = H._run(H._r5().load_method_config(GATE), cfg, budget, seed, sub, tmp / "base_missing")
        rec = H._persist(res, tmp / "raw", GATE, name, seed=seed, budget=budget)
    return {"result": res, "record": rec, "sub": sub, "domains": domains, "proposed": proposed, "observed": observed,
            "fits": len(fits), "events": events}


@pytest.fixture(scope="module")
def gate_runs(tmp_path_factory):
    cache = {}

    def get(key: str) -> dict:
        if key not in cache:
            cache[key] = _gate_run(key, tmp_path_factory.mktemp(f"gate_{key}"))
        return cache[key]

    return get


def test_W_D34_method_config():
    """I-D41: `configs/methods/v006_p3net_gate_q.yaml` z `method: v006_p3net_gate_q`, poza siatką domyślną
    (`default_grid: false`, jak pozostałe metody v006), bez ramienia toru G (`params.arm`); moduł adaptera istnieje."""
    cfg = H._load(H.CONFIGS / "methods" / f"{GATE}.yaml")
    assert cfg["method"] == GATE
    assert cfg.get("default_grid") is False
    assert "arm" not in (cfg.get("params") or {})
    importlib.import_module("methods.v006_gate_adapter")


@pytest.mark.parametrize("key", sorted(GATE_SPACES))
def test_W_D34_gate_runs_to_budget_on_fake_substrate(key, gate_runs):
    """W-D34 (I-D41 „metoda budowana na II-Plus i NB201”): run przez `run_single_v006` (bez pliku sił i katalogu bazy)
    zużywa b = 120 i woła `P3NetQuantileGate`; historia z celami atrapy; konfiguracja przestrzeni v005 też działa."""
    r = gate_runs(key)
    st = r["result"].state
    assert st.evaluations_used == len(st.history) == GATE_B
    assert r["proposed"], "P3NetQuantileGate nie był wołany"
    for o in st.history:
        assert tuple(o.objectives) == pytest.approx(_cell_objectives(o.genotype.values))


@pytest.mark.parametrize("key", sorted(GATE_SPACES))
def test_W_D34_codec_indices_inside_values_outside(key, gate_runs):
    """W-D34 (I-D41 „kodek indeksy ↔ wartości”, I-H5): metoda proponuje i obserwuje indeksy 0…k−1, substrat i historia
    mają wartości domen; wartość = `domena[indeks]` na każdej pozycji, w kolejności historii; tłumaczenie odwracalne."""
    r = gate_runs(key)
    dom = r["domains"]
    assert r["sub"].bad_value == []
    hist = [tuple(o.genotype.values) for o in r["result"].state.history]
    for seq in (r["proposed"], r["observed"]):
        for idx in seq:
            assert len(idx) == len(dom)
            assert all(not isinstance(v, (str, float)) and 0 <= int(v) < len(d) for v, d in zip(idx, dom)), idx
    assert [tuple(d[int(i)] for i, d in zip(idx, dom)) for idx in r["proposed"]][:len(hist)] == hist
    assert r["observed"], "update niewołane"
    assert [tuple(d.index(v) for v, d in zip(h, dom)) for h in hist][:len(r["observed"])] == r["observed"]


@pytest.mark.parametrize("key", sorted(GATE_SPACES))
def test_W_D34_invalid_cell_costs_no_evaluation(key, gate_runs):
    """W-D34 (D-Q1, W-Q11, G0-6): substrat nie dostaje komórki bez ścieżki, a zapytania = `evaluations_used`. Strażnik:
    w historii jest komórka, z której jedna zmiana krawędzi na `'none'` (sąsiad FIHC) daje komórkę niepoprawną."""
    r = gate_runs(key)
    edges = R26._cell_edges()
    assert r["sub"].no_path == [], r["sub"].no_path[:3]
    assert r["sub"].f1_calls == r["result"].state.evaluations_used

    def neighbours(v):
        return (v[:e] + (NONE,) + v[e + 1:] for e in range(6))

    assert any(not R26.has_io_path(n, edges) for o in r["result"].state.history
               for n in neighbours(tuple(o.genotype.values))), "brak niepoprawnego sąsiada — test byłby pusty"


@pytest.mark.parametrize("key", sorted(GATE_SPACES))
def test_W_D34_deterministic_at_seed(key, gate_runs, tmp_path):
    """W-D34 („run deterministyczny przy seedzie”; jak W-H8): ten sam punkt drugi raz → identyczna historia i klucz
    `"v006"`; kontrola: inny seed → inna historia."""
    a, b = gate_runs(key), _gate_run(key, tmp_path / "again")
    assert H._history(a["result"]) == H._history(b["result"])
    assert a["record"]["v006"] == b["record"]["v006"]
    c = _gate_run(key, tmp_path / "other", seed=GATE_SEED + 1)
    assert H._history(a["result"]) != H._history(c["result"])


def test_W_D34_v005_is_valid_agrees_on_iiplus():
    """R12-D („zgodność `is_valid` v005 na II-Plus sprawdzają testy W przed kodem, rozbieżność → stop do autora”): na
    wszystkich 4 096 komórkach II-Plus `p3net.v005.common.is_valid` (genotyp w indeksach, jak w `gate.py`, §13.18) =
    ścieżka wejście–wyjście liczona niezależnie = walidność przestrzeni harnessu (`validity(g) <= 0`, genotyp w
    wartościach); obie klasy niepuste. Bez celów II-Plus i bez metody: wynik czerwony = stop do autora (nie poprawka)."""
    from p3net.problem.genotype import Genotype
    from p3net.v005.common import is_valid
    from scripts.run_experiment_v006 import build_search_space_v006

    space, validity = build_search_space_v006(_space_cfg("nas_hpo_bench_ii_plus_v006"))
    dom = [tuple(d.values) for d in space.domains]
    assert len(dom) == 12 and [len(d) for d in dom[:6]] == [4] * 6
    edges, bad, counts = R26._cell_edges(), [], {True: 0, False: 0}
    for cell in itertools.product(range(4), repeat=6):
        idx = cell + (0,) * 6
        vals = tuple(d[i] for i, d in zip(idx, dom))
        want = R26.has_io_path(vals, edges)
        harness = True if validity is None else bool(validity(Genotype(values=vals)) <= 0)
        got = bool(is_valid(space, Genotype(values=idx)))
        counts[want] += 1
        if not (got == want == harness):
            bad.append((vals[:6], got, want, harness))
    assert min(counts.values()) > 0
    assert bad == [], f"{len(bad)} rozbieżności (is_valid, ścieżka, harness), np. {bad[:3]}"


# --- tor G i A11a bez zmian -----------------------------------------------------------------------------------


def test_W_D34_gate_kind_is_not_a_track_g_kind():
    """I-D41 („rozpoznaje tę metodę obok `V006_METHODS`”, „ramiona toru G bez zmian”): `V006_METHODS` nie zawiera
    `v006_p3net_gate_q`."""
    assert GATE not in set(H._rx().V006_METHODS)


def test_W_D34_track_g_arms_unchanged():
    """I-D41: `ARMS`, `EXPLORATORY_ARMS` i ramiona plików `v006_*.yaml` te same co przed R13; plik bramki nie ma ramienia.
    `ITEMS` bez zmian: `test_v006_r9.py::test_W_D24_items_without_tgt_and_unchanged` (sha256)."""
    from p3net.v006 import arms

    assert tuple(arms.ARMS) == G.ARMS8
    assert tuple(arms.EXPLORATORY_ARMS) == ("KG-f1", "KG-f2")
    found = [a for p in (H.CONFIGS / "methods").glob("v006_*.yaml")
             if (a := (H._load(p).get("params") or {}).get("arm")) is not None]
    assert sorted(found) == sorted((set(G.ARMS8) - {"MO-LS"}) | {"KG-f1", "KG-f2"})


@pytest.mark.parametrize("plan,runs", [("v006", 4740), ("v006-selection", 7200), ("v006-pilots", 502),
                                       ("v006-nb201-targets", 60), ("v006-nhb2plus-baselines", 2400)])
def test_W_D34_existing_plans_same_counts_without_gate(plan, runs):
    """I-D41 / I-D42: plany sprzed R13 mają te same liczby runów i nie zawierają bramki."""
    _, by_stage = G._points(PIPE / f"{plan}.yaml")
    pts = set().union(*by_stage.values())
    assert len(pts) == runs
    assert GATE not in {m for m, *_ in pts}


@pytest.mark.parametrize("item", ["EX1", "EX2", "EX4", "EX5", "EX6"])
def test_W_D34_gate_is_not_on_a11a(item):
    """A11a, R3-Q3 („ramię z bramką nie jest ramieniem G … nie wchodzi do listy EX1–EX6”): manifest pozycji z bramką wśród
    ramion → `ValueError`; kontrola: ten sam manifest bez niej przyjęty."""
    m = G.valid_manifest(item)
    _stages().check_manifest(m, G.STAGE_OF[item])
    m["arms"] = [*m["arms"], GATE]
    with pytest.raises(ValueError):
        _stages().check_manifest(m, G.STAGE_OF[item])


@pytest.mark.parametrize("item", ["EX2", "EX5"])
def test_W_D34_gate_run_on_a11a_item_refused(item, tmp_path):
    """A11a / R3-Q3: run bramki na przestrzeni z `item` EX2 / EX5 → `ValueError`, 0 zapytań."""
    space = {"EX2": "v006_ex2__NB201-cifar100", "EX5": EX5[SRC]}[item]
    sub = H.FakeSubstrate()
    with pytest.raises(ValueError):
        H._run(H._r5().load_method_config(GATE), _space_cfg(space), G.B_OF[item], 31, sub, tmp_path / "base")
    assert sub.f1_calls == 0


# ==============================================================================================================
# W-D35 (I-D42): plany Q-3
# ==============================================================================================================

PLAN_II = PIPE / "v006-q3-iiplus.yaml"
PLAN_9 = PIPE / "v006-q3-spaces9.yaml"
N5_PLAN_SHA256 = {  # treść 2026-11-30: końce linii CRLF (kopia robocza) albo LF (po normalizacji gita), poza nimi bajtowo
    "51f49314eec85cd61651b3a0cb467fa1013d03315e94d8dec960d03b43031a9e",
    "da263f76bfd63e5f4b97f285b697e44c7695782f42c7208448b4928533f263fb",
}


def _expanded(path: Path) -> list[tuple]:
    """Punkty wszystkich etapów siatki jako lista (duplikaty widoczne)."""
    from scripts import run_pipeline

    plan = run_pipeline.load_plan(path)
    return [(p.method, p.search_space, p.budget, p.seed) for st in plan["stages"] if st.get("kind", "grid") == "grid"
            for p in run_pipeline.expand_stage(st)]


def test_W_D35_iiplus_plan_120_positions():
    """W-D35 (I-D42, A8-II, R12-B): dokładnie 120 różnych pozycji = 1 metoda × `nas_hpo_bench_ii_plus_v006` × b ∈ {50,
    100, 200, 350} × seedy 62–91."""
    pts = _expanded(PLAN_II)
    want = {(GATE, "nas_hpo_bench_ii_plus_v006", b, s) for b in BUDGETS_Q3 for s in SEEDS_Q3}
    assert len(pts) == 120 and set(pts) == want


def test_W_D35_spaces9_plan_1080_positions():
    """W-D35 (I-D42, S19): 1 080 różnych pozycji = 1 metoda × 9 przestrzeni × 4 budżety × seedy 62–91; bez II-Plus i bez
    źródeł NB201."""
    pts = _expanded(PLAN_9)
    assert len(pts) == len(set(pts)) == 1080
    spaces = {s for _, s, _, _ in pts}
    assert len(spaces) == 9
    assert set(pts) == {(GATE, s, b, sd) for s in spaces for b in BUDGETS_Q3 for sd in SEEDS_Q3}
    assert not {_space_cfg(s).get("instance") for s in spaces} & {H.IIPLUS, *SOURCES}


def test_W_D35_spaces9_are_v005_search_spaces():
    """W-D35 (I-D42 „na 9 przestrzeniach v005”; Q3-65): przestrzenie planu = `search_spaces` planu `v005.yaml`, konfiguracje `*_v005`."""
    spaces = {s for _, s, _, _ in _expanded(PLAN_9)}
    assert spaces == set(H._load(H.PLAN_V005)["search_spaces"])
    assert all(s.endswith("_v005") for s in spaces)


@pytest.mark.parametrize("path", [PLAN_II, PLAN_9], ids=lambda p: p.stem)
def test_W_D35_plan_names_distinct_and_configs_exist(path):
    """I-D42: `name` planu nie powtarza nazwy innego planu v006 (osobny plan); pliki metody i przestrzeni istnieją."""
    names = {p.stem: H._load(p)["name"] for p in PIPE.glob("v006*.yaml")}
    assert [k for k, v in names.items() if v == names[path.stem]] == [path.stem]
    for m, s in {(m, s) for m, s, _, _ in _expanded(path)}:
        assert (H.CONFIGS / "methods" / f"{m}.yaml").is_file() and (SS / f"{s}.yaml").is_file()


@pytest.mark.parametrize("item", ["q3", "q3s9", "q3cost"])
def test_W_D35_run_root_q3(item):
    """W-D35, W-D36 (I-D42; Q3-65, Q3-66): `"q3"`, `"q3s9"` (plan spaces9) i `"q3cost"` w `RUN_ROOT_ITEMS`; run root
    `<commit>-<pozycja>`; dotychczasowe pozycje zostają."""
    from scripts import run_pipeline_v006

    items = set(_stages().RUN_ROOT_ITEMS)
    assert {item, "tgt", "ex1", "ex2", "ex4", "ex5", "ex6", "n4", "n5"} <= items
    assert Path(run_pipeline_v006.run_root_for(commit="abc1234", item=item)).name == f"abc1234-{item}"


def test_W_D35_n5_plan_unchanged():
    """W-D35 (I-D42 „plan N-5 bajtowo bez zmian”): sha256 `v006-nhb2plus-baselines.yaml` = stan sprzed R13."""
    assert hashlib.sha256((PIPE / "v006-nhb2plus-baselines.yaml").read_bytes()).hexdigest() in N5_PLAN_SHA256


# ==============================================================================================================
# W-D36 (I-D43): Q3COST
# ==============================================================================================================

Q3C_SEEDS = (31, 32, 33)


def _q3c_manifest(**over) -> dict:
    m = {"method": GATE, "instances": list(SOURCES), "seeds": list(Q3C_SEEDS), "b": 350}
    m.update(over)
    return m


def test_W_D36_manifest_accepted():
    """W-D36 (I-D43): metoda bramki, oba źródła NB201, seedy 31–33, b = 350 → przyjęte."""
    assert _stages().check_q3cost_manifest(_q3c_manifest()) is None


Q3C_BAD = {
    "method_v005_gate": {"method": "v005_p3net_gate"},
    "method_v006_v0": {"method": "v006_v0"},
    "method_canonical": {"method": "v005_p3_canonical"},
    "one_source": {"instances": [SOURCES[0]]},
    "plus_target": {"instances": [*SOURCES, R9.TARGET]},
    "target_for_source": {"instances": [SOURCES[0], R9.TARGET]},
    "iiplus": {"instances": [H.IIPLUS]},
    "seeds_missing_33": {"seeds": [31, 32]},
    "seeds_shifted": {"seeds": [30, 31, 32]},
    "seeds_plus_34": {"seeds": [31, 32, 33, 34]},
    "seeds_v005": {"seeds": [62, 63, 64]},
    "seeds_test": {"seeds": [122, 123, 124]},
    "b_100": {"b": 100},
    "b_349": {"b": 349},
    "b_351": {"b": 351},
}


@pytest.mark.parametrize("case", sorted(Q3C_BAD))
def test_W_D36_manifest_any_deviation_refused(case):
    """W-D36 (I-D43; R3-Q3 W „manifest ma tylko te instancje i seedy”): każde odstępstwo → `ValueError`."""
    with pytest.raises(ValueError):
        _stages().check_q3cost_manifest(_q3c_manifest(**Q3C_BAD[case]))


@pytest.mark.parametrize("field", ["method", "instances", "seeds", "b"])
def test_W_D36_manifest_missing_field_refused(field):
    """W-D36: manifest bez pola → `ValueError`."""
    m = _q3c_manifest()
    del m[field]
    with pytest.raises(ValueError):
        _stages().check_q3cost_manifest(m)


def test_W_D36_q3cost_not_in_items():
    """I-D43 („nie należy do A11a”): `ITEMS` bez `Q3COST`; `check_manifest` odmawia takiej pozycji na każdym etapie."""
    st = _stages()
    assert not [k for k in st.ITEMS if str(k).upper() == "Q3COST"]
    for stage in st.STAGES:
        m = G.valid_manifest("EX2")
        m.update({"item": "Q3COST", "stage": stage})
        with pytest.raises(ValueError):
            st.check_manifest(m, stage)


def _q3cost_files() -> dict[str, Path]:
    return {H._load(p)["instance"]: p for p in sorted(SS.glob("q3cost__*.yaml"))}


def test_W_D36_q3cost_spaces_two_nb201_sources():
    """I-D43: dokładnie dwie konfiguracje `q3cost__*` (cifar100, ImageNet16-120), `item: Q3COST`, `source_seed: null`
    (R7-A); poza `item` równe `nb201_source_*_v006.yaml` (jak `v006_tgt__*`)."""
    assert len(list(SS.glob("q3cost__*.yaml"))) == 2
    files = _q3cost_files()
    assert set(files) == set(SOURCES)
    for inst, p in files.items():
        cfg, src = H._load(p), H._load(SS / f"{R9.SPACE_FILE[inst]}.yaml")
        assert cfg.get("item") == "Q3COST"
        assert "source_seed" in cfg and cfg["source_seed"] is None
        assert {k: v for k, v in cfg.items() if k != "item"} == {k: v for k, v in src.items() if k != "item"}


def _q3c_cfg(source: str = SRC, **over) -> dict:
    """Konfiguracja `q3cost__*` źródła `source` (wybór pliku) z nadpisanymi polami `over` (także `instance`; I2-37)."""
    cfg = dict(H._load(_q3cost_files()[source]))
    cfg.update(over)
    return cfg


@pytest.mark.parametrize("instance", SOURCES)
@pytest.mark.parametrize("seed", Q3C_SEEDS)
def test_W_D36_run_item_accepted(instance, seed):
    """W-D36 (I-D43, wzór I2-30): `run_item` dla bramki na źródle, seed 31–33, b = 350 → `("Q3COST", None)`."""
    got = H._rx().run_item(H._r5().load_method_config(GATE), _q3c_cfg(instance), 350, seed)
    assert tuple(got) == ("Q3COST", None)


Q3C_RUN_BAD = {
    "method_v005_gate": {"method": "v005_p3net_gate"},
    "method_v006_v0": {"method": "v006_v0"},
    "method_mo_ls": {"method": "v005_mo_ls"},
    "instance_target": {"cfg": {"instance": "NB201/cifar10-valid"}},
    "instance_jahs": {"cfg": {"instance": "JAHS-Bench-201/cifar10"}},
    "instance_iiplus": {"cfg": {"instance": H.IIPLUS}},
    "seed_30": {"seed": 30},
    "seed_34": {"seed": 34},
    "seed_62": {"seed": 62},
    "b_100": {"b": 100},
    "b_351": {"b": 351},
    "fold": {"cfg": {"fold": ["NB201/cifar10-valid", "NB201/cifar100"]}},
}


@pytest.mark.parametrize("via", ["run_item", "run_single_v006"])
@pytest.mark.parametrize("case", sorted(Q3C_RUN_BAD))
def test_W_D36_run_item_refused(case, via, tmp_path):
    """W-D36 (I-D43 „tylko ta metoda, te instancje i seedy”; b = 350; wzór I2-30): run Q3COST z odstępstwem →
    `ValueError`, 0 zapytań."""
    bad = Q3C_RUN_BAD[case]
    mcfg, cfg = H._r5().load_method_config(bad.get("method", GATE)), _q3c_cfg(**bad.get("cfg", {}))
    b, seed = bad.get("b", 350), bad.get("seed", 31)
    sub = H.FakeSubstrate()
    with pytest.raises(ValueError):
        if via == "run_item":
            H._rx().run_item(mcfg, cfg, b, seed)
        else:
            H._run(mcfg, cfg, b, seed, sub, tmp_path / "base")
    assert sub.f1_calls == 0


def test_W_D36_report_has_exactly_four_fields(tmp_path):
    """W-D36 (I-D43; R3-Q3 „wyłącznie czas i awarie”): raport ma dokładnie `item`, `runs`, `failures`, `seconds_total`
    z podanymi wartościami; cele, wskaźniki, czasy per run i źródło nie wychodzą."""
    want = {"item": "Q3COST", "runs": 6, "failures": 0, "seconds_total": 123.5}
    leaky = {**G.LEAKY, "stop_reason": {"budget": 5}, "seconds_per_run": [1.0], "evaluations_used": [350], "f1": 1.0}
    out = _stages().closed_report("Q3COST", want | leaky, log_path=tmp_path / "q3cost.log.json")
    assert out == want


# ==============================================================================================================
# W-D37 (I-D44): stop_reason i exploration_collapse
# ==============================================================================================================

COLLAPSE_AT = 20


@pytest.fixture(scope="module")
def collapsed_runs(tmp_path_factory):
    cache = {}

    def get(key: str) -> dict:
        if key not in cache:
            cache[key] = _gate_run(key, tmp_path_factory.mktemp(f"collapse_{key}"), stop_at=COLLAPSE_AT)
        return cache[key]

    return get


@pytest.mark.parametrize("key", sorted(GATE_SPACES))
def test_W_D37_budget_stop_reason_in_record(key, gate_runs):
    """W-D37 (I-D44; §13.9: rekord = klucz `"v006"`): run z pełnym budżetem ma `stop_reason = "budget"` i
    `evaluations_used = b` w pliku runu."""
    v = gate_runs(key)["record"]["v006"]
    assert v["stop_reason"] == "budget"
    assert v["evaluations_used"] == GATE_B


@pytest.mark.parametrize("key", sorted(GATE_SPACES))
def test_W_D37_collapse_is_a_normal_run_not_a_failure(key, collapsed_runs):
    """W-D37 (I-D44, R12-D): run zakończony `exploration_collapse` po 20 ze 120 ewaluacji — bez wyjątku, zapisany przez
    `persist_run_v006`; `stop_reason = "exploration_collapse"`, `budget` = 120 (żądany), `evaluations_used` = długość
    historii = 20 na obu poziomach. Awaria = wyjątek potoku (Q3-68), więc
    run bez wyjątku nie jest awarią."""
    r = collapsed_runs(key)
    rec, v = r["record"], r["record"]["v006"]
    n = r["result"].state.evaluations_used
    assert n == COLLAPSE_AT < GATE_B
    assert v["stop_reason"] == "exploration_collapse"
    assert rec["budget"] == GATE_B and rec["evaluations_used"] == v["evaluations_used"] == n
    assert len(rec["history"]) == n
    assert r["sub"].f1_calls == n


@pytest.mark.parametrize("key", sorted(GATE_SPACES))
def test_W_D37_short_run_same_format(key, gate_runs, collapsed_runs):
    """W-D37 (I-D44 „ten sam format”): pola pliku (najwyższy poziom, `"v006"`, wpis historii) jak w runie pełnym tego
    samego punktu; historia krótkiego = prefiks pełnego."""
    full, short = gate_runs(key)["record"], collapsed_runs(key)["record"]
    assert set(short) == set(full)
    assert set(short["v006"]) == set(full["v006"])
    assert {frozenset(e) for e in short["history"]} == {frozenset(e) for e in full["history"]}
    assert short["history"] == full["history"][:COLLAPSE_AT]


@pytest.mark.parametrize("which", ["full", "collapsed"])
def test_W_D37_surrogate_refits_recorded(which, gate_runs, collapsed_runs):
    """W-D37 (I-D44 „liczbę … przeuczeń surogatu”): `"v006"["surrogate_fits"]` = liczba wywołań `PairwiseSurrogate.fit`
    w runie (niezależny licznik)."""
    r = (gate_runs if which == "full" else collapsed_runs)("NB201_source")
    got = r["record"]["v006"]["surrogate_fits"]
    assert isinstance(got, int) and not isinstance(got, bool)
    assert got == r["fits"]
    if which == "full":
        assert got > 0, "run nie doszedł do bramki — test byłby pusty"


# --- I2-36 (b): liczniki bramki i ślad α w rekordzie -------------------------------------------------------------

GATE_COUNTS = ("gate_passed", "gate_rejected", "gate_real_evaluations")
FAKE_B, FAKE_STOP = 250, 150


@pytest.fixture(scope="module")
def fake_gate_runs(tmp_path_factory):
    """Dwa runy na źródle NB201 z atrapą surogatu (bramka = parzystość kandydata): pełny b = 250 i skrócony
    (`exploration_collapse` po 150 ewaluacjach); ten sam seed."""
    out = {}
    for which, stop in (("full", None), ("collapsed", FAKE_STOP)):
        out[which] = _gate_run("NB201_source", tmp_path_factory.mktemp(f"fake_{which}"), stop_at=stop, budget=FAKE_B,
                               fake_surrogate=True)
    return out


def _expected_alpha(events) -> list[float]:
    """D-Q7: start 1; po iteracji bez zmiany archiwum × 0,999, po zmianie = 1 (`iteration.archive_changed`)."""
    alpha, out = 1.0, []
    for name, p in events:
        if name == "iteration":
            alpha = 1.0 if p["archive_changed"] else alpha * 0.999
            out.append(alpha)
    return out


def _check_gate_fields(r) -> None:
    v = r["record"]["v006"]
    for k in GATE_COUNTS:
        assert isinstance(v[k], int) and not isinstance(v[k], bool) and v[k] >= 0, k
    assert v["gate_real_evaluations"] <= v["gate_passed"]
    steps = [p for e, p in r["events"] if e == "cluster_step" and p["gate_passed"] is not None]
    assert v["gate_passed"] + v["gate_rejected"] == len(steps)
    assert v["gate_passed"] == sum(bool(p["gate_passed"]) for p in steps)
    assert v["gate_real_evaluations"] == sum(bool(p["real_evaluation"]) for p in steps)
    want = _expected_alpha(r["events"])
    assert isinstance(v["alpha_trace"], list) and len(v["alpha_trace"]) == len(want)
    assert all(0 < a <= 1 for a in v["alpha_trace"])
    assert v["alpha_trace"] == pytest.approx(want, rel=1e-12, abs=0.0)


@pytest.mark.parametrize("which", ["full", "collapsed"])
@pytest.mark.parametrize("key", sorted(GATE_SPACES))
def test_W_D37_gate_fields_in_full_and_short_record(key, which, gate_runs, collapsed_runs):
    """W-D37 (I2-36 (b)): rekord runu pełnego i krótkiego, prawdziwy surogat: `gate_passed`, `gate_rejected`,
    `gate_real_evaluations` (int ≥ 0) i `alpha_trace` zgodne ze zdarzeniami bramki (niezależny obserwator)."""
    r = (gate_runs if which == "full" else collapsed_runs)(key)
    assert r["events"], "obserwator pusty — test byłby próżny"
    _check_gate_fields(r)


@pytest.mark.parametrize("which", ["full", "collapsed"])
def test_W_D37_gate_counts_on_known_gate(which, fake_gate_runs):
    """W-D37 (I2-36 (b)): bramka o znanej decyzji — `gate_passed` = liczba kroków z bramką (`changed`, `valid`) z kandydatem
    parzystym, `gate_rejected` = z nieparzystym, suma = liczba kroków z bramką; kroki bez zmiany i niepoprawne nie są
    liczone; `gate_real_evaluations` ≤ `gate_passed`. Obie decyzje i prawdziwa ewaluacja występują."""
    r = fake_gate_runs[which]
    v = r["record"]["v006"]
    all_steps = [p for e, p in r["events"] if e == "cluster_step"]
    gated = [p for p in all_steps if p["changed"] and p["valid"]]
    even = sum(_even(p["candidate"]) for p in gated)
    assert 0 < even < len(gated) < len(all_steps), "atrapa nie daje obu decyzji albo kroków poza bramką"
    assert v["gate_passed"] == even
    assert v["gate_rejected"] == len(gated) - even
    assert v["gate_passed"] + v["gate_rejected"] == len(gated)
    assert 0 < v["gate_real_evaluations"] <= v["gate_passed"]
    _check_gate_fields(r)
    assert v["stop_reason"] == ("budget" if which == "full" else "exploration_collapse")


@pytest.mark.parametrize("which", ["full", "collapsed"])
def test_W_D37_alpha_trace_rule(which, fake_gate_runs):
    """W-D37 (I2-36 (b), D-Q7): `alpha_trace[t]` = α po iteracji t: 1 po zmianie archiwum, poprzednie × 0,999 bez zmiany
    (start 1); długość = liczba iteracji; run ma iteracje z α = 1 i z α < 1."""
    r = fake_gate_runs[which]
    trace = r["record"]["v006"]["alpha_trace"]
    changed = [bool(p["archive_changed"]) for e, p in r["events"] if e == "iteration"]
    assert len(trace) == len(changed) and set(changed) == {True, False}, "brak obu rodzajów iteracji"
    prev = 1.0
    for a, ch in zip(trace, changed):
        assert 0 < a <= 1
        assert a == (1.0 if ch else pytest.approx(prev * 0.999, rel=1e-12, abs=0.0))
        prev = a


# ==============================================================================================================
# W-D28 (decyzja autora 2026-12-01, pamięć jobu bazy): jedno API nats_bench na cztery substraty
# ==============================================================================================================

REPLICAS = {(ds, sd) for ds in ("cifar100", "ImageNet16-120") for sd in (777, 888)}


@pytest.fixture
def one_api(env, monkeypatch):  # noqa: F811
    """`nats_bench.create` → atrapa (rejestr wywołań i stan strażników w tej chwili), `NB201SourceSubstrate` → atrapa
    R9 zapisująca `api`. Prawdziwe API nigdy nie jest tworzone."""
    from p3net.v006.benchmarks import nb201_source

    led, created, built = env["ledger"], [], []
    try:
        nb = importlib.import_module("nats_bench")
    except ImportError:
        nb = types.ModuleType("nats_bench")
    monkeypatch.setitem(sys.modules, "nats_bench", nb)

    def create(*a, **k):
        api = object()
        created.append({"api": api, "checks": len(R9._checks(led)), "queries": led.queries, "built": len(built)})
        return api

    monkeypatch.setattr(nb, "create", create, raising=False)

    class Sub(R9.AtrapaNB201):
        def __init__(self, dataset, *a, seed=None, api=None, **k):
            super().__init__(dataset, seed=seed, ledger=led)
            built.append({"key": (dataset, seed), "api": api, "checks": len(R9._checks(led)), "queries": led.queries})

    R9._patch_both(monkeypatch, nb201_source, "NB201SourceSubstrate", Sub, env["script"])
    return {**env, "created": created, "built": built}


def test_W_D28_single_api_shared_by_four_substrates(one_api):
    """W-D28: `substrates=None` → `nats_bench.create` dokładnie raz; cztery `NB201SourceSubstrate` (2 źródła × seedy 777,
    888), każdy z TYM SAMYM obiektem `api=`; API i substraty powstają po `check_base_measurement`, przed pierwszym
    zapytaniem; pomiar kończy się plikami obu źródeł."""
    R9._call(one_api, substrates=None)
    created, built = one_api["created"], one_api["built"]
    assert len(created) == 1, f"{len(created)} instancji API"
    assert sorted(b["key"] for b in built) == sorted(REPLICAS)
    assert all(b["api"] is created[0]["api"] for b in built)
    assert created[0]["built"] == 0
    assert all(e["checks"] >= 1 and e["queries"] == 0 for e in (*created, *built)), "API / substrat przed strażnikiem"
    for src in SOURCES:
        assert (one_api["out"] / f"measure__NB201__{R9.DATASET[src]}.json").is_file()


def test_W_D28_replicas_map_to_their_source_and_seed(one_api):
    """W-D28: wynik przy `substrates=None` = wynik przy tych samych atrapach podanych w `substrates` — wspólne API nie
    miesza źródeł ani replik (777 = replika 1, 888 = replika 2)."""
    R9._call(one_api, substrates=None)
    names = [f"measure__NB201__{R9.DATASET[s]}.json" for s in SOURCES]
    got = {n: json.loads((one_api["out"] / n).read_text(encoding="utf-8")) for n in names}
    for f in R9._files(one_api["out"]):
        (one_api["out"] / f).unlink()
    R9._call(one_api)
    for n in names:
        want = json.loads((one_api["out"] / n).read_text(encoding="utf-8"))
        assert got[n] == want, n


@pytest.mark.parametrize("guard", ["dirty", "check_base_measurement", "bad_keys"])
def test_W_D28_no_api_before_guards(guard, one_api, monkeypatch):
    """W-D28: odmowa strażnika (`-dirty`; `check_base_measurement`; klucze `substrates`) → `ValueError` bez API, bez
    substratów, bez zapytań i plików. Kontrola: bez odmowy API powstaje (test wyżej)."""
    subs = None
    if guard == "dirty":
        (one_api["repo"] / R9.FRONT_CODE_DIRS[0] / "mod.py").write_text("x = 2\n", encoding="utf-8")
    elif guard == "check_base_measurement":
        def refuse(manifest):
            raise ValueError("refused")

        R9._patch_both(monkeypatch, _stages(), "check_base_measurement", refuse, one_api["script"])
    else:
        subs = {"cifar100": (R9.AtrapaNB201("cifar100", 777, one_api["ledger"]),
                             R9.AtrapaNB201("cifar100", 888, one_api["ledger"]))}
    with pytest.raises(ValueError):
        R9._call(one_api, substrates=subs)
    assert one_api["created"] == [] and one_api["built"] == []
    assert one_api["ledger"].queries == 0 and R9._files(one_api["out"]) == set()


def test_W_D28_given_substrates_create_no_api(one_api):
    """W-D28: `substrates` podane → sterownik nie tworzy API ani własnych substratów."""
    R9._call(one_api)
    assert one_api["created"] == [] and one_api["built"] == []
