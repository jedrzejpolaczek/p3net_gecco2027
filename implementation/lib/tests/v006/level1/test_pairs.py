"""Poziom 1, sesja 2 — tabela par (lista par, ocena kontrolna, kappa, agregacja literatury).

Źródła: karta `notes/plans/v006/v006-sources/domain-graph-pairs.md` (W-P1–W-P11), protokół
`notes/plans/v006/v006-sources/domain-graph-lit-protocol.md` (§2 zmienne, §5 stany), decyzje G2-D5, G2-D8, G2-D14,
R3-N6; interfejsy `notes/plans/v006/g3/v006-interfaces.md` §6 i §10 (wersja 2: I-P1); odpowiedzi
`notes/plans/v006/g3/v006-test-answers.md` Q2-15–Q2-21; karta II-Plus D-N1, D-N5, D-N9.

Listy `Claim` przygotowane ręcznie; stan oczekiwany policzony w docstringu każdego testu.
"""

from __future__ import annotations

import importlib
import json
import os
import subprocess
import sys
from collections import defaultdict
from itertools import combinations
from math import comb
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[5]

# Karta tabeli par §2 (nazwy przestrzeni jak w tabeli; odpowiedź Q2-15 (a))
SPACES = {"NB201": 6, "JAHS-Bench-201": 10, "FCNet": 9, "NAS-HPO-Bench-II": 8, "NAS-HPO-Bench-II-Plus": 12}
N_DATASETS = {"NB201": 1, "JAHS-Bench-201": 3, "FCNet": 4, "NAS-HPO-Bench-II": 1, "NAS-HPO-Bench-II-Plus": 1}
# protokół §2 i karta P3Net v005 §2a: kolejność współrzędnych FCNet
FCNET_VARIABLES = (
    "n_units_1",
    "n_units_2",
    "activation_fn_1",
    "activation_fn_2",
    "dropout_1",
    "dropout_2",
    "init_lr",
    "lr_schedule",
    "batch_size",
)
# klucze wiersza (odpowiedź Q2-15 (b)): „(przestrzeń, zbiór, para, cel)” + kolumny z interfejsów §6
K_SPACE, K_DATASET, K_PAIR, K_OBJ = "space", "dataset", "pair", "objective"
K_DEF, K_SHARED = "definition_edge", "shared_with_nhb2"

# stany i oceny (protokół §5, G2-D8, interfejsy §6)
DEP_NL = "zależna (nieliniowo)"
DEP = "zależna"
INDEP = "niezależna"
NOSRC = "brak źródła"
AGREE = "zgodne"
CONTRA = "sprzeczne"


@pytest.fixture(scope="module")
def pairs():
    return importlib.import_module("p3net.v006.pairs")


@pytest.fixture(scope="module")
def nhb():
    return importlib.import_module("p3net.v006.benchmarks.nhb2plus")


def _by_dataset(rows):
    out = defaultdict(list)
    for r in rows:
        out[r[K_DATASET]].append(r)
    return out


def _pair_order(rows) -> list[tuple[str, str]]:
    """Pary w kolejności pierwszego wystąpienia."""
    return list(dict.fromkeys(tuple(r[K_PAIR]) for r in rows))


# ---------------------------------------------------------------------------------------------------------------
# W-P1–W-P4: lista par z definicji przestrzeni
# ---------------------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("space", list(SPACES))
def test_W_P1_pair_count_is_n_choose_2(pairs, space):
    """W-P1: „Liczba par = C(n, 2) dla każdej przestrzeni” (karta §2: NB201 15/30, JAHS 45/90 na zbiór × 3,
    FCNet 36/72 na zbiór × 4, NHB-II 28/56, II-Plus 66/132). Każda para ma wiersz f1 i f2."""
    n = SPACES[space]
    rows = pairs.pair_rows(space)
    groups = _by_dataset(rows)
    assert len(groups) == N_DATASETS[space]
    for ds_rows in groups.values():
        assert all(r[K_SPACE] == space for r in ds_rows)
        assert len(ds_rows) == 2 * comb(n, 2)
        objs = defaultdict(list)
        for r in ds_rows:
            objs[frozenset(r[K_PAIR])].append(r[K_OBJ])
        assert len(objs) == comb(n, 2)
        assert all(sorted(v) == ["f1", "f2"] for v in objs.values())


@pytest.mark.parametrize("space", list(SPACES))
def test_W_P2_pairs_follow_genotype_coordinate_order(pairs, space):
    """W-P2: „porządek deterministyczny” (karta §4: pary (i, j), i < j wg kolejności współrzędnych genotypu; f1 przed
    f2). Układ para po parze (odpowiedź Q2-15 (d)): wiersze zbioru = [(p, f1), (p, f2) dla p w combinations(nazwy)]."""
    n = SPACES[space]
    for ds_rows in _by_dataset(pairs.pair_rows(space)).values():
        order = _pair_order(ds_rows)
        first = order[0][0]
        names = [first] + [b for a, b in order if a == first]
        assert len(names) == n == len(set(names))
        assert order == list(combinations(names, 2))
        expected = [(pr, o) for pr in combinations(names, 2) for o in ("f1", "f2")]
        assert [(tuple(r[K_PAIR]), r[K_OBJ]) for r in ds_rows] == expected


def test_W_P2_names_equal_genotype_coordinates_iiplus_and_fcnet(pairs, nhb):
    """W-P2: „Nazwy zmiennych = nazwy współrzędnych genotypu”: II-Plus — VARIABLES adaptera (D-N1); FCNet — nazwy
    i kolejność z protokołu §2 (`fcnet_genotype.py:41-51`) i karty P3Net v005 §2a."""
    assert _pair_order(pairs.pair_rows("NAS-HPO-Bench-II-Plus")) == list(combinations(nhb.VARIABLES, 2))
    for ds_rows in _by_dataset(pairs.pair_rows("FCNet")).values():
        assert _pair_order(ds_rows) == list(combinations(FCNET_VARIABLES, 2))


_DUMP_ROWS = r"""
import json, sys
import p3net.v006.pairs as P
out = {}
for s in json.loads(sys.argv[1]):
    out[s] = [[r["space"], r["dataset"], list(r["pair"]), r["objective"],
               bool(r.get("definition_edge")), bool(r.get("shared_with_nhb2"))] for r in P.pair_rows(s)]
sys.stdout.write(json.dumps(out))
"""


def test_W_P2_order_independent_of_hash_seed(pairs):
    """W-P2: porządek deterministyczny także między procesami (PYTHONHASHSEED 0 i 12345 — kolejność iteracji
    zbiorów nie może wpływać na listę)."""
    outs = []
    for seed in ("0", "12345"):
        env = dict(os.environ, PYTHONHASHSEED=seed)
        r = subprocess.run(
            [sys.executable, "-c", _DUMP_ROWS, json.dumps(list(SPACES))],
            capture_output=True,
            text=True,
            timeout=120,
            env=env,
        )
        assert r.returncode == 0, r.stderr[-2000:]
        outs.append(r.stdout)
    assert outs[0] == outs[1]


_AUDIT = r"""
import json, os, sys
HEAVY = {"torch", "xgboost", "nashpobench2api", "jahs_bench_201", "nas_201_api", "nats_bench",
         "tabular_benchmarks", "h5py", "hpobench"}
before = set(sys.modules)
import p3net.v006.pairs as P
at_import = sorted(HEAVY & (set(sys.modules) - before))
opened, spawned = [], []
CODE = (".py", ".pyc", ".pyd", ".so", ".dll")
def hook(event, args):
    if event == "open":
        path = args[0]
        if isinstance(path, bytes):
            path = path.decode(errors="replace")
        if isinstance(path, str) and not path.endswith(CODE) and ".dist-info" not in path and not os.path.isdir(path):
            opened.append(path)
    elif event in ("subprocess.Popen", "os.system", "os.posix_spawn", "os.spawn", "os.startfile"):
        spawned.append(event)
sys.addaudithook(hook)
mid = set(sys.modules)
for s in json.loads(sys.argv[1]):
    P.pair_rows(s)
at_call = sorted(HEAVY & (set(sys.modules) - mid))
sys.stdout.write(json.dumps({"opened": opened, "spawned": spawned, "at_import": at_import, "at_call": at_call}))
"""


def test_W_P3_pair_list_opens_no_table_or_surrogate(pairs):
    """W-P3: „Skrypt nie otwiera żadnej tablicy ani surogatu” (karta §4: tylko definicje przestrzeni). W osobnym
    procesie z hakiem audytu (`sys.addaudithook`): `pair_rows` dla wszystkich przestrzeni nie otwiera żadnego pliku
    poza kodem Pythona, nie uruchamia procesów (most II-Plus / JAHS) i nie importuje bibliotek benchmarków."""
    r = subprocess.run(
        [sys.executable, "-c", _AUDIT, json.dumps(list(SPACES))],
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert r.returncode == 0, r.stderr[-2000:]
    rep = json.loads(r.stdout)
    assert rep["opened"] == [], f"otwarte pliki: {rep['opened'][:10]}"
    assert rep["spawned"] == []
    assert rep["at_import"] == [] and rep["at_call"] == []


def test_W_P4_iiplus_single_definition_edge_momentum_optimizer(pairs, nhb):
    """W-P4: „Na II-Plus dokładnie jedna krawędź z definicji (momentum–optymalizator)” (R3-N6, D-N5). Para
    = `nhb2plus.DEFINITION_PAIR` (interfejsy §10 I-S12: zmienne `"optimizer"`, `"momentum"`); oznaczona w wierszu f1
    i f2 (odpowiedź Q2-21). Inne przestrzenie: brak krawędzi z definicji."""
    i, j = nhb.DEFINITION_PAIR
    mom, opt = nhb.VARIABLES[i], nhb.VARIABLES[j]
    assert {mom, opt} == {"optimizer", "momentum"}
    rows = pairs.pair_rows("NAS-HPO-Bench-II-Plus")
    flagged = [r for r in rows if r.get(K_DEF)]
    assert {frozenset(r[K_PAIR]) for r in flagged} == {frozenset({mom, opt})}
    assert sorted(r[K_OBJ] for r in flagged) == ["f1", "f2"]
    for space in SPACES:
        if space != "NAS-HPO-Bench-II-Plus":
            assert not any(r.get(K_DEF) for r in pairs.pair_rows(space))


def test_W_P4_iiplus_28_pairs_marked_shared_with_nhb2(pairs, nhb):
    """W-P4: „28 par oznaczonych »wspólna z NHB-II«” (D-N9) = `NHB2_SHARED_PAIRS` adaptera; w obu celach. Inne
    przestrzenie nie mają tego oznaczenia."""
    rows = pairs.pair_rows("NAS-HPO-Bench-II-Plus")
    shared = [r for r in rows if r.get(K_SHARED)]
    assert {frozenset(r[K_PAIR]) for r in shared} == {frozenset(p) for p in nhb.NHB2_SHARED_PAIRS}
    assert len(shared) == 56
    for space in SPACES:
        if space != "NAS-HPO-Bench-II-Plus":
            assert not any(r.get(K_SHARED) for r in pairs.pair_rows(space))


# ---------------------------------------------------------------------------------------------------------------
# W-P5: wiersze instancji docelowej
# ---------------------------------------------------------------------------------------------------------------


def _row(space, dataset, pair, obj, D, N, edge=True):
    return {K_SPACE: space, K_DATASET: dataset, K_PAIR: pair, K_OBJ: obj, "D": D, "N": N, "edge_in_base": edge}


def test_W_P5_target_rows_have_empty_measurement_columns(pairs):
    """W-P5: „Wiersze instancji docelowej mają puste kolumny pomiaru” (karta §3: D, N tylko ze źródeł; G1-T6).
    Odpowiedź Q2-16 / §10: kolumny pomiaru `"D"`, `"N"`, `"edge_in_base"` → `None` w wierszach celu (przestrzeń,
    zbiór); pozostałe wiersze i klucze bez zmian; funkcja zwraca kopię (wejście niezmienione)."""
    rows = [
        _row("NB201", "cifar10-valid", ("e0", "e1"), "f1", 0.4, 0.1),
        _row("NB201", "cifar10-valid", ("e0", "e1"), "f2", 0.2, 0.05),
        _row("NB201", "cifar100", ("e0", "e1"), "f1", 0.3, 0.1),
        _row("NB201", "ImageNet16-120", ("e0", "e1"), "f2", 0.25, 0.02),
    ]
    snapshot = [dict(r) for r in rows]
    out = pairs.mark_target_rows(rows, ("NB201", "cifar10-valid"))
    assert len(out) == len(snapshot)
    for before, after in zip(snapshot, out):
        for k in (K_SPACE, K_DATASET, K_PAIR, K_OBJ):
            assert after[k] == before[k]
        if before[K_DATASET] == "cifar10-valid":
            assert after["D"] is None and after["N"] is None and after["edge_in_base"] is None
        else:
            assert after == before
    assert rows == snapshot, "mark_target_rows zmieniło wejście (ma zwracać kopię)"


# ---------------------------------------------------------------------------------------------------------------
# W-P6: ocena kontrolna
# ---------------------------------------------------------------------------------------------------------------

_ASSESS = [
    # (D, N, stan literatury, ocena) — G2-D8 i dopowiedzenie karty §3
    (0.30, 0.10, DEP_NL, AGREE),
    (0.30, 0.10, DEP, AGREE),
    (0.10, 0.30, DEP_NL, CONTRA),
    (0.10, 0.30, DEP, CONTRA),
    (0.20, 0.20, DEP, CONTRA),  # D ≤ N (równość) → sprzeczne
    (0.20, 0.20, DEP_NL, CONTRA),
    (0.10, 0.30, INDEP, AGREE),
    (0.20, 0.20, INDEP, AGREE),  # D ≤ N (równość) → zgodne
    (0.30, 0.10, INDEP, CONTRA),
    (0.30, 0.10, NOSRC, NOSRC),
    (None, 0.10, DEP, NOSRC),  # brak D → brak źródła
    (None, 0.10, INDEP, NOSRC),
    (0.0, 0.0, INDEP, AGREE),
    (0.30, None, DEP, NOSRC),  # D podane, N = None → brak źródła (odpowiedź Q2-17 (b))
    (0.30, None, INDEP, NOSRC),
]


@pytest.mark.parametrize("D,N,lit,expected", _ASSESS)
def test_W_P6_assessment_follows_g2_d8(pairs, D, N, lit, expected):
    """W-P6: „Ocena wynika deterministycznie z D, N i stanu literatury wg G2-D8”: „zależna*” i D > N → zgodne,
    D ≤ N → sprzeczne; „niezależna” i D ≤ N → zgodne, D > N → sprzeczne; brak źródła / brak D → brak źródła
    (interfejsy §6); N = None → brak źródła (Q2-17 (b)); napisy polskie (Q2-17 (a)). Wywołanie dwukrotne daje to samo."""
    assert pairs.literature_assessment(D, N, lit) == expected
    assert pairs.literature_assessment(D, N, lit) == expected


# ---------------------------------------------------------------------------------------------------------------
# W-P7: kappa Cohena
# ---------------------------------------------------------------------------------------------------------------


def test_W_P7_kappa_known_values(pairs):
    """W-P7: kappa na kodowaniach A i B. Przykłady liczone ręcznie:
    (1) A = [t, t, n, n], B = [t, n, n, n]: p_o = 3/4, p_e = 0,5·0,25 + 0,5·0,75 = 0,5 → κ = 0,5;
    (2) 50 pozycji: (t,t) 20, (t,n) 5, (n,t) 10, (n,n) 15: p_o = 0,7, p_e = 0,5·0,6 + 0,5·0,4 = 0,5 → κ = 0,4;
    (3) pełna zgodność przy dwóch kategoriach → κ = 1."""
    assert pairs.cohen_kappa(["t", "t", "n", "n"], ["t", "n", "n", "n"]) == pytest.approx(0.5, abs=1e-12)
    a = ["t"] * 25 + ["n"] * 25
    b = ["t"] * 20 + ["n"] * 5 + ["t"] * 10 + ["n"] * 15
    assert pairs.cohen_kappa(a, b) == pytest.approx(0.4, abs=1e-12)
    assert pairs.cohen_kappa(["x", "y", "x", "y"], ["x", "y", "x", "y"]) == pytest.approx(1.0, abs=1e-12)


def test_W_P7_kappa_matches_sklearn_and_is_symmetric(pairs):
    """W-P7: zgodność z `sklearn.metrics.cohen_kappa_score` na 50 losowych parach kodowań (3 kategorie,
    seed 20261126); symetria κ(A, B) = κ(B, A); niezależność od kolejności pozycji."""
    import random

    from sklearn.metrics import cohen_kappa_score

    rng = random.Random(20261126)
    cats = [AGREE, CONTRA, NOSRC]
    for _ in range(50):
        n = rng.randint(5, 40)
        a = [rng.choice(cats) for _ in range(n)]
        b = [x if rng.random() < 0.6 else rng.choice(cats) for x in a]
        if len(set(a) | set(b)) < 2:
            continue
        expected = cohen_kappa_score(a, b)
        assert pairs.cohen_kappa(a, b) == pytest.approx(expected, abs=1e-12)
        assert pairs.cohen_kappa(b, a) == pytest.approx(expected, abs=1e-12)
        idx = list(range(n))
        rng.shuffle(idx)
        assert pairs.cohen_kappa([a[i] for i in idx], [b[i] for i in idx]) == pytest.approx(expected, abs=1e-12)


def test_W_P7_kappa_unequal_lengths_raise(pairs):
    """W-P7, interfejsy §10 (odpowiedź Q2-20): kodowania różnej długości → `ValueError`."""
    with pytest.raises(ValueError):
        pairs.cohen_kappa([AGREE, CONTRA], [AGREE])


def test_W_P7_kappa_single_category_full_agreement_is_one(pairs):
    """W-P7, interfejsy §10 (odpowiedź Q2-20): p_e = 1 przy pełnej zgodności → 1.0 (obie osoby jedną kategorią)."""
    assert pairs.cohen_kappa([NOSRC] * 4, [NOSRC] * 4) == 1.0


def test_W_P7_kappa_depends_only_on_pre_discussion_codings(pairs):
    """W-P7: „Kappa liczona na kodowaniach A i B przed dyskusją; wynik po dyskusji nie zmienia kappy” (G2-D5):
    funkcja przyjmuje tylko dwa kodowania (brak wejścia na wynik po dyskusji) i nie modyfikuje wejścia."""
    import inspect

    params = [
        p
        for p in inspect.signature(pairs.cohen_kappa).parameters.values()
        if p.default is inspect.Parameter.empty and p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD)
    ]
    assert len(params) == 2
    a, b = [AGREE, CONTRA, AGREE, NOSRC], [AGREE, AGREE, AGREE, NOSRC]
    a0, b0 = list(a), list(b)
    k1 = pairs.cohen_kappa(a, b)
    assert (a, b) == (a0, b0)
    assert pairs.cohen_kappa(a, b) == k1


# ---------------------------------------------------------------------------------------------------------------
# W-P8–W-P11: stan literatury pary (agregacja twierdzeń)
# ---------------------------------------------------------------------------------------------------------------

PAIR = ("learning_rate", "batch_size")


def _claim(pairs, paper, state, type_="measurement", *, r6=False, llm=False):
    return pairs.Claim(paper=paper, pair=PAIR, objective="f1", type=type_, state=state, r6=r6, llm_only=llm)


_RULE_STATE = [
    ("measurement", "dependent", DEP_NL),  # R-1
    ("measurement", "dependent_nonlinear", DEP_NL),
    ("both", "dependent", DEP_NL),
    ("both", "dependent_nonlinear", DEP_NL),
    ("analytic_rule", "dependent", DEP),  # R-2
    ("analytic_rule", "dependent_nonlinear", DEP),
    ("measurement", "independent", INDEP),  # R-3
    ("analytic_rule", "independent", INDEP),  # R-3 analityczna (G2-D14)
    ("both", "independent", INDEP),
    ("measurement", "unclear", None),
    ("analytic_rule", "unclear", None),
    ("both", "unclear", None),
]


@pytest.mark.parametrize("type_,state,expected", _RULE_STATE)
def test_W_P11_claim_rule_state(pairs, type_, state, expected):
    """W-P11: „pomiar zależności → »zależna (nieliniowo)« (R-1), reguła analityczna → »zależna« (R-2), pomiar albo
    reguła niezależności → »niezależna« (R-3, R-3 analityczna)” (G2-D8, G2-D14; interfejsy §6: measurement/both +
    dependent* → zależna (nieliniowo); analytic_rule + dependent* → zależna; independent → niezależna;
    unclear → None)."""
    assert pairs.claim_rule_state(_claim(pairs, "P", state, type_)) == expected


def test_W_P8_votes_counted_per_paper_not_per_claim(pairs):
    """W-P8: „głosy liczone po pracach, nie po twierdzeniach”. Praca A: 3 twierdzenia „zależna” (pomiar); prace B, C:
    po jednym „niezależna”. Po twierdzeniach 3 : 2 dla zależnej; po pracach 1 : 2 → stan „niezależna”."""
    claims = [_claim(pairs, "A", "dependent") for _ in range(3)] + [
        _claim(pairs, "B", "independent"),
        _claim(pairs, "C", "independent"),
    ]
    res = pairs.aggregate_literature(claims)
    assert res["n_dependent"] == 1 and res["n_independent"] == 2
    assert res["state"] == INDEP


def test_W_P8_one_paper_with_two_claim_types_is_one_vote(pairs):
    """W-P8: praca A z twierdzeniem pomiarowym i regułą (oba „zależna”) to jeden głos; praca B „niezależna” →
    1 : 1 → remis → „brak źródła” (W-P9)."""
    claims = [
        _claim(pairs, "A", "dependent", "measurement"),
        _claim(pairs, "A", "dependent", "analytic_rule"),
        _claim(pairs, "B", "independent"),
    ]
    res = pairs.aggregate_literature(claims)
    assert res["n_dependent"] == 1 and res["n_independent"] == 1
    assert res["state"] == NOSRC


def test_W_P8_majority_with_conflict_flag(pairs):
    """W-P8: „Stan = stan większości prac; ≥ 1 praca przeciwna → flaga »źródła sprzeczne (k z n)« z listą prac”.
    Odpowiedź Q2-18 (d), (e) / I-P1: flaga = napis „źródła sprzeczne (k z n)”, lista w `"flag_papers"`, `papers` =
    prace głosujące. P1–P3 zależna (pomiar), P4 niezależna → 3 : 1 → „zależna (nieliniowo)”, flaga
    „źródła sprzeczne (1 z 4)” (odpowiedź Q2-25 (A): k = prace mniejszości, n = prace głosujące)."""
    claims = [_claim(pairs, p, "dependent") for p in ("P1", "P2", "P3")] + [_claim(pairs, "P4", "independent")]
    res = pairs.aggregate_literature(claims)
    assert res["state"] == DEP_NL
    assert (res["n_dependent"], res["n_independent"]) == (3, 1)
    assert res["flag"] == "źródła sprzeczne (1 z 4)"
    assert set(res["papers"]) == {"P1", "P2", "P3", "P4"}
    assert "flag_papers" in res


def test_W_P8_flag_papers_lists_opposing_papers(pairs):
    """W-P8 + §10 I-P1 (odpowiedź Q2-26 (A)): `flag_papers` = prace przeciwne stanowi większości (k z napisu flagi).
    P1–P3 zależna, P4 niezależna → `flag_papers` = {P4}."""
    claims = [_claim(pairs, p, "dependent") for p in ("P1", "P2", "P3")] + [_claim(pairs, "P4", "independent")]
    res = pairs.aggregate_literature(claims)
    assert set(res["flag_papers"]) == {"P4"}


def test_W_P8_no_conflict_flag_is_none_and_flag_papers_empty(pairs):
    """W-P8, odpowiedź Q2-18 (d): brak sprzeczności → flaga `None`; `flag_papers` bez prac."""
    res = pairs.aggregate_literature([_claim(pairs, "A", "dependent"), _claim(pairs, "B", "dependent")])
    assert res["flag"] is None
    assert not res["flag_papers"]


def test_W_P8_tie_sets_flag(pairs):
    """W-P8 + W-P9, odpowiedź Q2-18 (d): przy remisie stan „brak źródła”, flaga ustawiona: 2 : 2 →
    „źródła sprzeczne (2 z 4)” (k = 2 po każdej stronie, wszystkie prace głosują)."""
    claims = [_claim(pairs, f"D{i}", "dependent") for i in range(2)] + [
        _claim(pairs, f"I{i}", "independent") for i in range(2)
    ]
    res = pairs.aggregate_literature(claims)
    assert res["state"] == NOSRC
    assert res["flag"] == "źródła sprzeczne (2 z 4)"
    # odpowiedź Q2-26 (A): przy remisie flag_papers = wszystkie prace głosujące
    assert set(res["flag_papers"]) == {"D0", "D1", "I0", "I1"}


def test_W_P8_paper_votes_its_prevailing_state(pairs):
    """W-P8 (karta, dopisek 2026-11-26): praca ze sprzecznymi twierdzeniami głosuje stanem przeważającym wśród swoich
    twierdzeń. A: 2 × zależna, 1 × niezależna → głos „zależna”; B, C niezależna → 1 : 2 → „niezależna”."""
    claims = [
        _claim(pairs, "A", "dependent"),
        _claim(pairs, "A", "dependent"),
        _claim(pairs, "A", "independent"),
        _claim(pairs, "B", "independent"),
        _claim(pairs, "C", "independent"),
    ]
    res = pairs.aggregate_literature(claims)
    assert (res["n_dependent"], res["n_independent"]) == (1, 2)
    assert res["state"] == INDEP
    assert set(res["papers"]) == {"A", "B", "C"}


def test_W_P8_paper_with_internal_tie_abstains(pairs):
    """W-P8 (karta, dopisek 2026-11-26; G2-D5): praca z remisem własnych twierdzeń **nie głosuje** i nie należy do
    `papers` (odpowiedź Q2-18 (e)). A: 1 × zależna, 1 × niezależna → wstrzymana; B zależna → 1 : 0 →
    „zależna (nieliniowo)”, bez flagi."""
    claims = [_claim(pairs, "A", "dependent"), _claim(pairs, "A", "independent"), _claim(pairs, "B", "dependent")]
    res = pairs.aggregate_literature(claims)
    assert (res["n_dependent"], res["n_independent"]) == (1, 0)
    assert res["state"] == DEP_NL
    assert set(res["papers"]) == {"B"}
    assert res["flag"] is None


def test_W_P8_abstaining_paper_does_not_break_tie(pairs):
    """W-P8 + W-P9: A wstrzymana (1 : 1 wewnątrz), B zależna, C niezależna → 1 : 1 → „brak źródła”; A poza `papers`;
    flaga „źródła sprzeczne (1 z 2)” — n liczy tylko prace głosujące, k = n/2 przy remisie (odpowiedź Q2-25 (A));
    `flag_papers` = {B, C} (Q2-26 (A))."""
    claims = [
        _claim(pairs, "A", "dependent"),
        _claim(pairs, "A", "independent"),
        _claim(pairs, "B", "dependent"),
        _claim(pairs, "C", "independent"),
    ]
    res = pairs.aggregate_literature(claims)
    assert (res["n_dependent"], res["n_independent"]) == (1, 1)
    assert res["state"] == NOSRC
    assert set(res["papers"]) == {"B", "C"}
    assert res["flag"] == "źródła sprzeczne (1 z 2)"
    assert set(res["flag_papers"]) == {"B", "C"}


def test_W_P8_mixed_type_paper_typed_by_claim_majority(pairs):
    """W-P8 + W-P11, odpowiedź Q2-28 (B), §10 I-P1: praca „zależna” jest pomiarowa, gdy jej twierdzeń pomiarowych
    (`measurement` / `both`) ≥ analitycznych (remis → pomiarowa).
    (1) G1, G2: po 2 reguły + 1 pomiar (→ analityczne), M1: pomiar, X niezależna → 3 : 1; pomiarowe 1 < analityczne 2
    → „zależna” (przy typowaniu „choć jeden pomiar” byłoby „zależna (nieliniowo)”).
    (2) T1: 1 pomiar + 1 reguła (remis → pomiarowa), G1: reguła, X niezależna → 2 : 1; 1 ≥ 1 → „zależna (nieliniowo)”
    (przy remisie → analityczna byłoby „zależna”).
    (3) B1: 1 `both` + 1 reguła (remis, `both` liczone jako pomiar → pomiarowa), G1: reguła, X niezależna →
    „zależna (nieliniowo)”."""
    c1 = []
    for g in ("G1", "G2"):
        c1 += [
            _claim(pairs, g, "dependent", "analytic_rule"),
            _claim(pairs, g, "dependent", "analytic_rule"),
            _claim(pairs, g, "dependent", "measurement"),
        ]
    c1 += [_claim(pairs, "M1", "dependent", "measurement"), _claim(pairs, "X", "independent")]
    assert pairs.aggregate_literature(c1)["state"] == DEP
    c2 = [
        _claim(pairs, "T1", "dependent", "measurement"),
        _claim(pairs, "T1", "dependent", "analytic_rule"),
        _claim(pairs, "G1", "dependent", "analytic_rule"),
        _claim(pairs, "X", "independent"),
    ]
    assert pairs.aggregate_literature(c2)["state"] == DEP_NL
    c3 = [
        _claim(pairs, "B1", "dependent", "both"),
        _claim(pairs, "B1", "dependent", "analytic_rule"),
        _claim(pairs, "G1", "dependent", "analytic_rule"),
        _claim(pairs, "X", "independent"),
    ]
    assert pairs.aggregate_literature(c3)["state"] == DEP_NL


def test_W_P8_paper_type_counts_only_its_dependent_claims(pairs):
    """W-P8 + W-P11, odpowiedź Q2-30 (A), §10 I-P1 runda 3: typ pracy głosującej „zależna” liczony tylko z jej
    twierdzeń „zależna” (twierdzenia „niezależna” pomijane).
    Praca P: 3 × zależna (reguła), 1 × zależna (pomiar), 2 × niezależna (pomiar) → głos „zależna” (4 : 2);
    typ z twierdzeń „zależna”: pomiarowe 1 < analityczne 3 → analityczna (przy liczeniu wszystkich twierdzeń:
    3 ≥ 3 → pomiarowa).
    (1) sama P → 1 : 0 → „zależna”.
    (2) P, G (reguła, zależna), Y (niezależna) → 2 : 1; prace pomiarowe 0 < analityczne 2 → „zależna”
    (przy liczeniu wszystkich twierdzeń P byłaby pomiarowa: 1 ≥ 1 → „zależna (nieliniowo)”)."""
    p_claims = (
        [_claim(pairs, "P", "dependent", "analytic_rule") for _ in range(3)]
        + [_claim(pairs, "P", "dependent", "measurement")]
        + [_claim(pairs, "P", "independent", "measurement") for _ in range(2)]
    )
    res1 = pairs.aggregate_literature(p_claims)
    assert (res1["n_dependent"], res1["n_independent"]) == (1, 0)
    assert res1["state"] == DEP
    res2 = pairs.aggregate_literature(
        p_claims + [_claim(pairs, "G", "dependent", "analytic_rule"), _claim(pairs, "Y", "independent")]
    )
    assert (res2["n_dependent"], res2["n_independent"]) == (2, 1)
    assert res2["state"] == DEP


def test_W_P8_unclear_only_paper_does_not_vote(pairs):
    """W-P8, odpowiedź Q2-18 (e): praca wyłącznie z twierdzeniami `unclear` nie głosuje i nie należy do `papers`."""
    claims = [_claim(pairs, "U", "unclear"), _claim(pairs, "B", "independent")]
    res = pairs.aggregate_literature(claims)
    assert (res["n_dependent"], res["n_independent"]) == (0, 1)
    assert res["state"] == INDEP
    assert set(res["papers"]) == {"B"}


def test_W_P8_mixed_dependent_majority_label(pairs):
    """W-P8 + W-P11, odpowiedź Q2-18 (c): większość „zależna” mieszana — „zależna (nieliniowo)”, gdy prac pomiarowych
    ≥ analitycznych, inaczej „zależna”. (1) M1 pomiar, G1 reguła, X niezależna → 1 ≥ 1 → „zależna (nieliniowo)”;
    (2) M1 pomiar, G1, G2 reguła, X niezależna → 1 < 2 → „zależna”."""
    c1 = [
        _claim(pairs, "M1", "dependent", "measurement"),
        _claim(pairs, "G1", "dependent", "analytic_rule"),
        _claim(pairs, "X", "independent"),
    ]
    assert pairs.aggregate_literature(c1)["state"] == DEP_NL
    c2 = [
        _claim(pairs, "M1", "dependent", "measurement"),
        _claim(pairs, "G1", "dependent", "analytic_rule"),
        _claim(pairs, "G2", "dependent", "analytic_rule"),
        _claim(pairs, "X", "independent"),
    ]
    assert pairs.aggregate_literature(c2)["state"] == DEP


@pytest.mark.parametrize(
    "states,expected",
    [
        (["dependent", "dependent"], DEP_NL),
        (["independent", "independent", "independent"], INDEP),
    ],
)
def test_W_P8_unanimous_papers_no_conflict_flag(pairs, states, expected):
    """W-P8: brak pracy przeciwnej → flaga `None` (Q2-18 (d)); stan = stan wszystkich prac (pomiar → R-1 / R-3)."""
    claims = [_claim(pairs, f"P{i}", s) for i, s in enumerate(states)]
    res = pairs.aggregate_literature(claims)
    assert res["state"] == expected
    assert res["flag"] is None


def test_W_P8_analytic_majority_gives_dependent(pairs):
    """W-P8 + W-P11: większość prac z regułą analityczną zależności (R-2) → „zależna”; flaga 1 z 3."""
    claims = [
        _claim(pairs, "G1", "dependent", "analytic_rule"),
        _claim(pairs, "G2", "dependent", "analytic_rule"),
        _claim(pairs, "M1", "independent"),
    ]
    res = pairs.aggregate_literature(claims)
    assert res["state"] == DEP
    assert res["flag"] == "źródła sprzeczne (1 z 3)"


@pytest.mark.parametrize("n_each", [1, 2, 3])
def test_W_P9_tie_gives_no_source_never_independent(pairs, n_each):
    """W-P9: „Remis głosów »zależna« vs »niezależna« → »brak źródła«, nigdy »niezależna«” (G2-D14, G2-D5)."""
    claims = [_claim(pairs, f"D{i}", "dependent") for i in range(n_each)] + [
        _claim(pairs, f"I{i}", "independent") for i in range(n_each)
    ]
    res = pairs.aggregate_literature(claims)
    assert res["state"] == NOSRC
    assert res["n_dependent"] == res["n_independent"] == n_each


def test_W_P9_no_papers_gives_no_source(pairs):
    """W-P9 / R-5: brak twierdzeń → „brak źródła” (0 : 0 to także remis)."""
    res = pairs.aggregate_literature([])
    assert res["state"] == NOSRC
    assert res["n_dependent"] == res["n_independent"] == 0


def test_W_P10_r6_claims_do_not_change_state(pairs):
    """W-P10: „Twierdzenie oznaczone R-6 nie zmienia stanu pary; jest widoczne w kolumnie kontekstu” (G2-D14).
    Baza: 2 prace zależna, 1 niezależna → „zależna (nieliniowo)”. Dodanie 3 prac R-6 „niezależna” (po prace
    zwykłe dałyby 2 : 4) nie zmienia stanu ani liczników; prace R-6 w `r6_papers`."""
    base = [_claim(pairs, "A", "dependent"), _claim(pairs, "B", "dependent"), _claim(pairs, "C", "independent")]
    r6 = [_claim(pairs, f"R{i}", "independent", r6=True) for i in range(3)]
    res0 = pairs.aggregate_literature(base)
    res1 = pairs.aggregate_literature(base + r6)
    assert res1["state"] == res0["state"] == DEP_NL
    assert (res1["n_dependent"], res1["n_independent"]) == (2, 1)
    assert set(res1["r6_papers"]) == {"R0", "R1", "R2"}
    assert not set(res0["r6_papers"])
    assert set(res1["papers"]) == {"A", "B", "C"}, "prace R-6 w papers (odpowiedź Q2-18 (e))"


def test_W_P10_r6_claim_does_not_break_tie(pairs):
    """W-P10 + W-P9: remis 1 : 1 z dodatkową pracą R-6 „zależna” pozostaje „brak źródła”."""
    claims = [
        _claim(pairs, "A", "dependent"),
        _claim(pairs, "B", "independent"),
        _claim(pairs, "R", "dependent", r6=True),
    ]
    res = pairs.aggregate_literature(claims)
    assert res["state"] == NOSRC
    assert set(res["r6_papers"]) == {"R"}


def test_W_P11_llm_only_papers_count_and_state_without_llm(pairs):
    """W-P11: „stan bez prac tylko-LLM liczony obok i różni się tylko usunięciem tych prac” (G2-D14: wchodzą do
    stanu z flagą). A zależna (nie-LLM); L1, L2 niezależna (tylko LLM) → stan „niezależna” (1 : 2), stan bez LLM
    „zależna (nieliniowo)” (1 : 0); `llm_papers` = {L1, L2}; stan bez LLM = stan agregacji bez tych prac."""
    claims = [
        _claim(pairs, "A", "dependent"),
        _claim(pairs, "L1", "independent", llm=True),
        _claim(pairs, "L2", "independent", llm=True),
    ]
    res = pairs.aggregate_literature(claims)
    assert res["state"] == INDEP
    assert set(res["llm_papers"]) == {"L1", "L2"}
    assert res["state_without_llm"] == DEP_NL
    assert res["state_without_llm"] == pairs.aggregate_literature([c for c in claims if not c.llm_only])["state"]


def test_W_P11_paper_is_llm_only_only_if_all_claims_llm(pairs):
    """W-P11, odpowiedź Q2-18 (f): praca liczona jako tylko-LLM, gdy wszystkie jej twierdzenia są tylko-LLM.
    A: jedno twierdzenie LLM i jedno nie-LLM (oba niezależna) → nie jest tylko-LLM; L: tylko LLM (zależna);
    B zależna. Stan 2 : 1 „zależna (nieliniowo)”; bez LLM (usunięta tylko L): 1 : 1 → „brak źródła”."""
    claims = [
        _claim(pairs, "A", "independent", llm=True),
        _claim(pairs, "A", "independent", llm=False),
        _claim(pairs, "L", "dependent", llm=True),
        _claim(pairs, "B", "dependent"),
    ]
    res = pairs.aggregate_literature(claims)
    assert set(res["llm_papers"]) == {"L"}
    assert res["state"] == DEP_NL
    assert res["state_without_llm"] == NOSRC


@pytest.mark.parametrize(
    "spec",
    [
        [("A", "dependent", False), ("B", "dependent", True), ("C", "independent", False)],
        [("A", "independent", True), ("B", "dependent", False), ("C", "independent", False), ("D", "dependent", True)],
        [("A", "dependent", True)],
        [("A", "dependent", False), ("B", "independent", False)],
    ],
)
def test_W_P11_state_without_llm_equals_aggregation_without_llm_papers(pairs, spec):
    """W-P11: dla różnych układów stan bez LLM = `aggregate_literature` na twierdzeniach bez prac tylko-LLM
    (jedyna różnica = usunięcie tych prac); bez prac LLM oba stany równe."""
    claims = [_claim(pairs, p, s, llm=only_llm) for p, s, only_llm in spec]
    res = pairs.aggregate_literature(claims)
    without = pairs.aggregate_literature([c for c in claims if not c.llm_only])
    assert res["state_without_llm"] == without["state"]
    if not any(c.llm_only for c in claims):
        assert res["state_without_llm"] == res["state"]
