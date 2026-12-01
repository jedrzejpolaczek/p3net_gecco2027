"""Testy poziomu 1: runda R11 (sesja 3, rundy R11-1 i R11-2, 2026-11-30) — W-D28 (I-D35) i W-D29 (I-D36).

Źródła: `notes/plans/v006/g3/v006-interfaces.md` §13.22 (pierwszeństwo przed §13.19–13.21); rejestr
`notes/plans/v006/g1/v006-g1-decisions.md` R11 (R11-A, R11-B, R11-D, R11-F, R11-I), SP2; `g4/v006-g4-answers.md` runda 42;
odpowiedzi Q3-57–Q3-61 (decyzje autora 2026-11-30, `QUESTIONS_3.md` runda R11-2; przy sprzeczności z §13.22 obowiązują one);
§13.19 I-D25 / I-D26 i §13.20 w częściach niezastąpionych (pliki, `out_dir`, klucze `substrates`, `-dirty`).

Części W-D28 wspólne z W-D23 są w `test_v006_r9.py` (`test_W_D23_*`): odmowa `-dirty`, klucze `substrates`,
`check_base_measurement` przed zapytaniem, brak zapisu poza `out_dir`, bazy pilotażowe (D drugiego źródła).

Dane: wyłącznie atrapy z `test_v006_r9.py`; `graph.pair_contexts` podmienione na krótkie listy (`short_contexts`), prawdziwe
substraty na błąd; `main(["calibrate"])` nie może dojść do prawdziwych katalogów (funkcje sterownika podmienione).
"""

from __future__ import annotations

import importlib
import inspect
import itertools
import json

import pytest

import test_v006_harness as H
import test_v006_r9 as R9
from test_v006_r9 import DATASET, SOURCES, env, measured  # noqa: F401  (fixtures)


def _graph():
    return importlib.import_module("p3net.v006.graph")


def _all_pairs(space):
    return list(itertools.combinations(range(len(space.domains)), 2))


def _ctx_map(contexts) -> dict:
    """Mapa kontekstów `{(i, j): lista}` w postaci porównywalnej (wartości genotypów, kolejność zachowana)."""
    assert hasattr(contexts, "items"), f"konteksty nie są mapą par: {type(contexts).__name__}"
    return {tuple(p): [tuple(g.values) for g in lst] for p, lst in contexts.items()}


def _want_ctx(space) -> dict:
    return {p: [tuple(g.values) for g in R9.short_contexts(space, *p)] for p in _all_pairs(space)}


# --- W-D28: tryb calibrate nie istnieje ----------------------------------------------------------------------


def test_W_D28_calibrate_function_removed():
    """I-D35 „tryb usunięty”: sterownik nie ma `calibrate_nb201`."""
    assert not hasattr(R9._script(), "calibrate_nb201")


def test_W_D28_main_refuses_calibrate(env, monkeypatch, tmp_path):
    """I-D35: `main(["calibrate"])` → odmowa (wyjątek albo kod ≠ 0), bez pomiaru; kontrola: `main(["measure"])` → 0.
    Funkcje sterownika są podmienione, więc test nie dotyka prawdziwych katalogów także przed implementacją."""
    s = env["script"]
    calls = []
    monkeypatch.setattr(s, "measure_nb201", lambda *a, **k: calls.append("measure") or [tmp_path / "x.json"])
    if hasattr(s, "calibrate_nb201"):
        fake = tmp_path / "n_kal_fake.json"
        fake.write_text(json.dumps({"n_kal": 4}), encoding="utf-8")
        monkeypatch.setattr(s, "calibrate_nb201", lambda *a, **k: calls.append("calibrate") or fake)
    assert R9._rc(s.main, ["measure"]) == 0 and calls == ["measure"]
    calls.clear()
    try:
        rc = R9._rc(s.main, ["calibrate"])
    except ValueError:
        rc = "raised"
    assert rc != 0
    assert calls == []


# --- W-D28: plik n_kal -----------------------------------------------------------------------------------------


def test_W_D28_measure_works_without_n_kal_file(measured):
    """W-D28: `measure` bez pliku `n_kal__NB201.json` tworzy oba pliki `measure__*` i żadnego pliku n_kal."""
    files = R9._files(measured["out"])
    assert {f"measure__NB201__{DATASET[s]}.json" for s in SOURCES} <= files
    assert not any("n_kal" in f for f in files)


def test_W_D28_existing_n_kal_file_not_read(env, monkeypatch):
    """I-D35 „plik zostaje jako ślad”: obecny `n_kal__NB201.json` (tu niepoprawny JSON) nie jest otwierany ani zmieniany;
    pomiar przechodzi i daje te same pliki co bez niego."""
    R9._call(env)
    without = {f: json.loads((env["out"] / f).read_text(encoding="utf-8")) for f in R9._files(env["out"])}
    for f in without:
        (env["out"] / f).unlink()
    trap = env["out"] / "n_kal__NB201.json"
    trap.write_bytes(b"{ not json")
    rec = H.OpenRecorder()
    with monkeypatch.context() as mp:
        rec.install(mp)
        R9._call(env)
    assert any("measure__NB201__" in p for p in rec.paths), "rejestr otwarć pusty — test byłby próżny"
    assert not any(p.endswith(trap.name) for p in rec.paths)
    assert trap.read_bytes() == b"{ not json"
    assert R9._files(env["out"]) == set(without) | {trap.name}
    for f, doc in without.items():
        got = json.loads((env["out"] / f).read_text(encoding="utf-8"))
        if f.startswith("measure__"):
            assert got == doc, f


# --- W-D28: c i konteksty ----------------------------------------------------------------------------------------


def _routed_c(src, k) -> float:
    return 0.25 * (1 + 2 * SOURCES.index(src) + k)


def _run_routed(env, monkeypatch, *, real_c: bool):
    """Pomiar z rejestrem `calibrate_c_quantile` i `measure_source`. Źródło i cel wywołania c rozpoznane po wartościach
    `f_rep1` na kontekstach; `real_c=False`: c = różne liczby per (źródło, cel), żeby widać było, dokąd trafiają."""
    g, mb = _graph(), R9._mb()
    real = getattr(g, "calibrate_c_quantile", None)
    assert real is not None, "brak graph.calibrate_c_quantile (I-D31)"
    real_measure = mb.measure_source
    cal, meas = [], []

    def rec_c(f_rep1, f_rep2, space, contexts, **kw):
        probes = [R9.short_contexts(space, *p)[t] for p in ((0, 1), (2, 4)) for t in range(3)]
        hit = []
        for src, k in itertools.product(SOURCES, (0, 1)):
            for a, b in ((777, 888), (888, 777)):
                r1, r2 = (R9.AtrapaNB201(DATASET[src], seed=x) for x in (a, b))
                if all(f_rep1(x) == r1.query(x)[k] and f_rep2(x) == r2.query(x)[k] for x in probes):
                    hit.append((src, k, (a, b)))
        assert len(hit) == 1, f"repliki wywołania c nierozpoznane: {hit}"
        src, k, seeds = hit[0]
        c = real(f_rep1, f_rep2, space, contexts, **kw) if real_c else _routed_c(src, k)
        cal.append({"src": src, "k": k, "seeds": seeds, "contexts": _ctx_map(contexts), "kw": dict(kw), "c": c,
                    "space": space})
        return c

    def rec_m(rep1, rep2, space, contexts, **kw):
        out = real_measure(rep1, rep2, space, contexts, **kw)
        meas.append({"contexts": _ctx_map(contexts), "kw": kw, "out": out, "space": space,
                     "datasets": (rep1.dataset, rep2.dataset), "seeds": (rep1.seed, rep2.seed)})
        return out

    R9._patch_both(monkeypatch, g, "calibrate_c_quantile", rec_c, mb, env["script"])
    R9._patch_both(monkeypatch, mb, "measure_source", rec_m, env["script"])
    R9._call(env)
    return cal, meas


@pytest.mark.parametrize("real_c", [True, False])
def test_W_D28_c_from_calibrate_c_quantile_per_source_and_objective(real_c, env, monkeypatch):
    """W-D28 / I-D35: c_k = `calibrate_c_quantile` raz na (źródło, cel), repliki 777 / 888 tego źródła i celu k; ta wartość
    trafia do `measure_source(c={0: …, 1: …})` tego źródła i do pliku. `quantile` / `step` domyślne albo 0,99 / 0,25
    (R11-A). `real_c=False`: 4 różne c, więc zamiana źródeł albo celów jest wykryta."""
    cal, meas = _run_routed(env, monkeypatch, real_c=real_c)
    got = {(x["src"], x["k"]): x["c"] for x in cal}
    assert len(cal) == 4 and set(got) == set(itertools.product(SOURCES, (0, 1)))
    for x in cal:
        assert x["seeds"] == (777, 888)
        assert x["kw"].get("quantile", 0.99) == 0.99 and x["kw"].get("step", 0.25) == 0.25
    for src in SOURCES:
        m = R9._call_for(meas, src)
        want = {k: float(got[(src, k)]) for k in (0, 1)}
        assert {int(k): float(v) for k, v in dict(m["kw"]["c"]).items()} == want
        assert m["datasets"] == (DATASET[src],) * 2 and m["seeds"] == (777, 888)
        doc = json.loads((env["out"] / f"measure__NB201__{DATASET[src]}.json").read_text(encoding="utf-8"))
        assert {int(k): float(v) for k, v in doc["c"].items()} == want


def test_W_D28_same_pair_contexts_for_c_and_d(env, monkeypatch):
    """W-D28 / I-D35, R11-B: konteksty c i D = mapa `{(i, j): pair_contexts(space, i, j)}` dla wszystkich 15 par,
    identyczna w 4 wywołaniach c i 2 wywołaniach `measure_source`; sterownik woła `graph.pair_contexts`."""
    cal, meas = _run_routed(env, monkeypatch, real_c=True)
    assert len(cal) == 4 and len(meas) == 2
    for x in (*cal, *meas):
        want = _want_ctx(x["space"])
        assert len(want) == 15
        assert x["contexts"] == want
    assert set(env["pair_calls"]) == set(_all_pairs(meas[0]["space"]))


def test_W_D28_sigma_of_c_equals_sigma_of_d(env, monkeypatch):
    """Q3-57 (a): `sigma` podane do `calibrate_c_quantile` dla (źródło, k) = σ_k z `measure_source` tego źródła (c i filtr B
    na tej samej skali σ)."""
    cal, meas = _run_routed(env, monkeypatch, real_c=True)
    for x in cal:
        sigma = R9._call_for(meas, x["src"])["out"]["sigma"][x["k"]]
        assert sigma > 0
        assert x["kw"]["sigma"] == pytest.approx(sigma, rel=1e-12)


# --- W-D28: pola c_quantile, context_seed i n_contexts --------------------------------------------------------------


def test_W_D28_file_c_quantile(measured):
    """I-D35, Q3-58 (a): `"c_quantile"` w pliku = rząd kwantyla `C_QUANTILE` = 0,99."""
    for src in SOURCES:
        doc = json.loads((measured["out"] / f"measure__NB201__{DATASET[src]}.json").read_text(encoding="utf-8"))
        assert doc["c_quantile"] == 0.99


def test_W_D28_file_context_seed_and_n_contexts(measured):
    """I-D35, I-D33, Q3-61: konteksty `pair_contexts` nie są losowane → w manifeście pliku `"context_seed"` obecne i `null`;
    `"n_contexts"` = lista `[[i, j, liczba], ...]` posortowana po (i, j), jeden wpis na każdą z 15 par, liczba = liczba
    kontekstów pary podanych do pomiaru."""
    for src in SOURCES:
        doc = json.loads((measured["out"] / f"measure__NB201__{DATASET[src]}.json").read_text(encoding="utf-8"))
        space = R9._call_for(measured["calls"], src)["space"]
        want = [[i, j, len(R9.short_contexts(space, i, j))] for i, j in sorted(_all_pairs(space))]
        assert len(want) == 15
        man = doc["manifest"]
        assert "context_seed" in man and man["context_seed"] is None
        assert man["n_contexts"] == want


# --- W-D29: n_contexts_nhb (I-D36, SP2, R11-F, R11-I) --------------------------------------------------------------

MS_PER_H = 3_600_000
COST = 417 * 2
BIG = 10**15 + 37  # wielkości, przy których iloraz liczb zmiennoprzecinkowych nie odróżnia progu od progu ± 1


def _n(total_ms, count, budget_gpu_h, **kw):
    return R9._stages().n_contexts_nhb(total_ms, count, budget_gpu_h=budget_gpu_h, **kw)


def test_W_D29_signature():
    """I-D36: `n_contexts_nhb(total_ms, count, *, budget_gpu_h, s_tr=2, per_context=417)`; SP2 „przyjmuje tylko T_ms i c”."""
    ps = inspect.signature(R9._stages().n_contexts_nhb).parameters
    assert list(ps) == ["total_ms", "count", "budget_gpu_h", "s_tr", "per_context"]
    assert all(ps[p].kind is inspect.Parameter.KEYWORD_ONLY for p in ("budget_gpu_h", "s_tr", "per_context"))
    assert ps["budget_gpu_h"].default is inspect.Parameter.empty
    assert (ps["s_tr"].default, ps["per_context"].default) == (2, 417)


def test_W_D29_n_bud_min_constant():
    """§13.22 (R11-B): `measure_base.N_BUD_MIN = 4`."""
    assert R9._mb().N_BUD_MIN == 4


@pytest.mark.parametrize("n", [4, 5, 7, 10, 64, 1000])
@pytest.mark.parametrize("scale", [1, BIG])
def test_W_D29_exact_at_threshold(n, scale):
    """Koszt równy budżetowi mieści się (SP2): T, count dobrane tak, że 417·2·T·n = B·count dokładnie → n; T większe o 1 ms
    (koszt tuż nad budżetem) → n − 1 (albo `None` poniżej 4); T mniejsze o 1 ms → n. `scale = BIG`: różnica względna ~1e-22,
    niewidoczna dla `float`."""
    total, count, budget = MS_PER_H * scale, COST * scale, n
    assert COST * total * n == budget * MS_PER_H * count  # równość progu policzona w całkowitych
    assert _n(total, count, budget) == n
    assert _n(total - 1, count, budget) == n
    assert _n(total + 1, count, budget) == (n - 1 if n > 4 else None)


@pytest.mark.parametrize("n", [4, 5, 64])
def test_W_D29_count_just_below_threshold(n):
    """Jak wyżej od strony `count`: o 1 mniej udanych treningów niż na progu → n − 1 (albo `None`)."""
    assert _n(MS_PER_H * BIG, COST * BIG, n) == n
    assert _n(MS_PER_H * BIG, COST * BIG - 1, n) == (n - 1 if n > 4 else None)


@pytest.mark.parametrize("total,count,budget", [(123_457, 8, 40), (987_654, 8, 1000), (77_777, 3, 50), (5_000_003, 16, 2000)])
def test_W_D29_n_is_exact_maximum(total, count, budget):
    """SP2 W: n_bud = dokładne maksimum: koszt n mieści się w budżecie, koszt n + 1 nie; wynik typu `int`."""
    n = _n(total, count, budget)
    assert type(n) is int and n >= 4
    assert COST * total * n <= budget * MS_PER_H * count < COST * total * (n + 1)


@pytest.mark.parametrize("n", [0, 1, 2, 3])
def test_W_D29_below_4_is_none(n):
    """R11-B, R11-I: n_bud < 4 → `None` (stop do autora), także n_bud = 0 przy budżecie 0."""
    assert _n(MS_PER_H, COST, n) is None


def test_W_D29_exactly_4_accepted():
    """R11-B: n_bud = 4 → 4."""
    assert _n(MS_PER_H, COST, 4) == 4


@pytest.mark.parametrize("total,count", [(MS_PER_H, 0), (0, COST), (0, 0)])
def test_W_D29_zero_count_or_total_is_none(total, count):
    """R11-I: `count = 0` albo `total_ms = 0` (także oba) → `None`, bez dzielenia przez zero."""
    assert _n(total, count, 1000) is None


def test_W_D29_larger_budget_never_lowers_n():
    """SP2 W: większy budżet nie obniża n; `None` tylko na początku (małe budżety). Kontrola: n rośnie na tej siatce."""
    got = [_n(MS_PER_H - 1, 8, b) for b in range(0, 2001, 7)]
    as_num = [-1 if x is None else x for x in got]
    assert as_num == sorted(as_num)
    assert as_num[0] == -1 and as_num[-1] > 4


@pytest.mark.parametrize("n", [33, 65, 10_000, 10**9])
def test_W_D29_no_upper_limit(n):
    """R11-F: bez limitu górnego (dawne n ≤ n_kal i 64 nie obowiązują)."""
    assert _n(MS_PER_H, COST, n) == n


def test_W_D29_s_tr_and_per_context_used():
    """I-D36: `s_tr` i `per_context` wchodzą do mianownika."""
    assert _n(MS_PER_H, COST, 12) == 12
    assert _n(MS_PER_H, COST, 12, s_tr=1) == 24
    assert _n(MS_PER_H, COST, 12, per_context=834) == 6
    assert _n(MS_PER_H, COST, 12, s_tr=8) is None


@pytest.mark.parametrize("budget,count,n", [(0.3, 10, 4), (2.3, 1, 22), (10.7, 7, 5)])
def test_W_D29_decimal_budget(budget, count, n):
    """Q3-60 (a): `budget_gpu_h` podany jako `float` znaczy liczbę dziesiętną z manifestu (0,3 = 3/10), a nie jej binarne
    przybliżenie; koszt równy budżetowi mieści się. T dobrane tak, że próg n wypada dokładnie."""
    from fractions import Fraction

    ms = Fraction(str(budget)) * MS_PER_H
    count = count * COST * n
    total = ms * count / (COST * n)
    assert total.denominator == 1
    assert Fraction(budget) != Fraction(str(budget))
    assert _n(int(total), count, budget) == n
