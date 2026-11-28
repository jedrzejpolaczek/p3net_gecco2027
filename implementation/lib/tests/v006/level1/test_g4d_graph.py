"""Testy poziomu 1 — runda G4d, część grafu (interfejs §13.1 I-D3–I-D6, §13.2 I-D8; karta grafu §14 D-G4c, D-G4d,
D-G4e, D-G15a).

Własności: W-D3 (σ), W-D4 (szum na strukturze D), W-D5 (plan kalibracji), W-D6 (wzorzec z repliki rozłącznej),
W-D8 (plik sił per fold, część graph).
Autor: niezależny autor testów (sesja 1), bez wglądu w implementację. Dane: wyłącznie funkcje syntetyczne.
"""

from __future__ import annotations

import json
import math
import random

import pytest

from _v006_s1_support import (
    all_pairs,
    base_strengths,
    close,
    d_rank_reference,
    random_table_function,
)
from p3net.problem.genotype import CategoricalDomain, Genotype, SearchSpace
from p3net.v006.graph import pair_strength, top_k_edges

# ---------------------------------------------------------------------------
# W-D3 — σ = √(½ · średnia (f_rep1 − f_rep2)²)  (I-D3, D-G4c)
# ---------------------------------------------------------------------------

_ONE_VAR = SearchSpace(domains=(CategoricalDomain(values=(0, 1, 2)),))
_CONFIGS = [Genotype(values=(v,)) for v in (0, 1, 2)]
_REP1 = {0: 1.0, 1: 2.0, 2: 3.0}
_REP2 = {0: 1.0, 1: 0.0, 2: 5.0}


def _f(table, scale=1.0, offset=0.0):
    return lambda g: scale * table[g.values[0]] + offset


def test_W_D3_sigma_estimate_hand_example():
    """W-D3 (I-D3, D-G4c: σ² = ½ · średnia (f_rep1 − f_rep2)² po ocenionych konfiguracjach). Ręcznie: różnice
    0, 2, −2 → średnia kwadratów 8/3 → σ² = 4/3, σ = √(4/3) ≈ 1,1547. Test padnie dla odchylenia standardowego
    różnic, dla wzoru bez ½ i dla średniej |Δ|."""
    from p3net.v006.graph import sigma_estimate
    assert close(sigma_estimate(_f(_REP1), _f(_REP2), _CONFIGS), math.sqrt(4 / 3), tol=1e-12)


def test_W_D3_sigma_zero_for_identical_replicas():
    """W-D3: identyczne repliki → σ = 0 (także na losowej funkcji tablicowej)."""
    from p3net.v006.graph import sigma_estimate
    assert sigma_estimate(_f(_REP1), _f(_REP1), _CONFIGS) == 0
    space = SearchSpace(domains=(CategoricalDomain(values=(0, 1, 2)), CategoricalDomain(values=(0, 1, 2, 3))))
    f = random_table_function(space, seed=20261128)
    rng = random.Random(4)
    configs = [space.sample_uniform(rng) for _ in range(20)]
    assert sigma_estimate(f, f, configs) == 0


def test_W_D3_sigma_scales_linearly_and_ignores_common_offset():
    """W-D3 („skalowanie liniowe”): σ(a·f1, a·f2) = |a|·σ(f1, f2); wspólne przesunięcie obu replik nie zmienia
    σ (wzór zależy tylko od różnic)."""
    from p3net.v006.graph import sigma_estimate
    base = sigma_estimate(_f(_REP1), _f(_REP2), _CONFIGS)
    for a in (3.0, -2.0, 0.5):
        assert close(sigma_estimate(_f(_REP1, a), _f(_REP2, a), _CONFIGS), abs(a) * base, tol=1e-12), a
    assert close(sigma_estimate(_f(_REP1, 1.0, 7.0), _f(_REP2, 1.0, 7.0), _CONFIGS), base, tol=1e-12)


# ---------------------------------------------------------------------------
# W-D4 — szum na tej samej strukturze przypadków co D (I-D4, D-G4c)
# ---------------------------------------------------------------------------
# Ręczny przykład (jak `test_graph.py`): x0 ∈ {0,1,2}, x1 ∈ {0,1}, jeden kontekst; tablica _HAND ma 3 przypadki na
# kierunek (0←1): 3 pary wartości x0 × C(2, 2) = 1 para wartości x1; zmienia się 1 z 3 → D = 1/3.

_HAND_TABLE = {(0, 0): 0.0, (1, 0): 1.0, (2, 0): 2.0, (0, 1): 0.5, (1, 1): 3.0, (2, 1): 2.2}
_HAND_SPACE = SearchSpace(domains=(CategoricalDomain(values=(0, 1, 2)), CategoricalDomain(values=(0, 1))))
_HAND_CTX = [Genotype(values=(0, 0))]


def _e_of(f1, f2):
    return lambda g: (f1(g) - f2(g)) / math.sqrt(2.0)


def test_W_D4_calibrate_from_replicas_hand_example(caplog):
    """W-D4 / W-G7 / W-G7a przez `calibrate_from_replicas` (odpowiedź Q1-44 (iii) (a), I-D4): ręczny przykład z jedną
    parą (0, 1): f_rep1 = √2 · tablica, f_rep2 ≡ 0 → e = tablica; jedyna zmiana kolejności ma |Δ| = 1,8. Przy σ = 0,5
    próg c·2σ = c: c = 1 i c = 1,5 zostawiają D(e) > 0 (odsetek 1/1 > 0,05), c = 2 ≥ 1,8 usuwa ją → wynik 2,0.
    Bez c = 2 w siatce → None i WARNING w loggerze `p3net.v006` (D-G4a)."""
    import logging
    from p3net.v006.graph import calibrate_from_replicas
    r1 = lambda g: math.sqrt(2.0) * _HAND_TABLE[tuple(g.values)]
    r0 = lambda g: 0.0
    assert calibrate_from_replicas(r1, r0, _HAND_SPACE, _HAND_CTX, sigma=0.5, grid=(2.0, 1.0, 1.5), alpha=0.05) == 2.0
    with caplog.at_level(logging.WARNING, logger="p3net.v006"):
        assert calibrate_from_replicas(r1, r0, _HAND_SPACE, _HAND_CTX, sigma=0.5, grid=(1.0, 1.5), alpha=0.05) is None
    assert [r for r in caplog.records if r.name.startswith("p3net.v006") and r.levelno >= logging.WARNING]


def test_W_D4_noise_strength_hand_example_has_d_case_structure():
    """W-D4 (I-D4: e(x) = (f_rep1(x) − f_rep2(x)) / √2, `noise_strength = pair_strength(e, …)` tą samą procedurą
    co D). Repliki: f_rep1 = √2 · tablica, f_rep2 ≡ 0 → e = tablica → szum ma tę samą liczbę przypadków co D (3 na
    kierunek) i D(e) = 1/3. Filtr c: jedyna zmiana ma |Δ| = 1,8 → c·2σ = 1,9 usuwa ją, 1,7 nie."""
    from p3net.v006.graph import noise_strength
    r1 = lambda g: math.sqrt(2.0) * _HAND_TABLE[tuple(g.values)]
    r0 = lambda g: 0.0
    assert close(noise_strength(r1, r0, _HAND_SPACE, 0, 1, _HAND_CTX, sigma=0.0), 1 / 3, tol=1e-9)
    assert noise_strength(r1, r0, _HAND_SPACE, 0, 1, _HAND_CTX, c=1.0, sigma=0.95) == 0
    assert close(noise_strength(r1, r0, _HAND_SPACE, 0, 1, _HAND_CTX, c=1.0, sigma=0.85), 1 / 3, tol=1e-9)


def test_W_D4_noise_strength_equals_pair_strength_of_e():
    """W-D4 (I-D4): na losowych replikach (3 zmienne, liczności 3/3/2, 4 konteksty) `noise_strength` =
    `pair_strength(e, …)` = D_rank z definicji (referencja testu) dla każdej pary i kilku (c, σ)."""
    from p3net.v006.graph import noise_strength
    space = SearchSpace(domains=(CategoricalDomain(values=(0, 1, 2)), CategoricalDomain(values=(0, 1, 2)),
                                 CategoricalDomain(values=(0, 1))))
    f1 = random_table_function(space, seed=31)
    f2 = random_table_function(space, seed=32)
    e = _e_of(f1, f2)
    rng = random.Random(9)
    contexts = [space.sample_uniform(rng) for _ in range(4)]
    for c, sigma in [(None, 0.0), (0.5, 0.1), (1.0, 0.3)]:
        for i, j in all_pairs(3):
            got = noise_strength(f1, f2, space, i, j, contexts, c=c, sigma=sigma)
            assert close(got, pair_strength(e, space, i, j, contexts, c=c, sigma=sigma), tol=1e-9), (c, sigma, i, j)
            assert close(got, d_rank_reference(e, space, i, j, contexts, c=c, sigma=sigma), tol=1e-9), (c, sigma, i, j)


def test_W_D4_identical_replicas_no_noise_pairs_so_smallest_c():
    """W-D4 („przy identycznych replikach kalibracja daje najmniejsze c siatki”): e ≡ 0 → D(e) = 0 dla każdej pary i
    każdego c siatki, więc odsetek par z D(e) > 0 = 0 ≤ 0,05 już przy najmniejszym c. Odpowiedź Q1-44 (iii) (a):
    `calibrate_from_replicas(f_rep1, f_rep2, space, contexts, *, sigma, grid, alpha)`; σ = 0 → `min(grid)`."""
    from p3net.v006.graph import calibrate_from_replicas, noise_strength
    space = SearchSpace(domains=(CategoricalDomain(values=(0, 1, 2)), CategoricalDomain(values=(0, 1, 2)),
                                 CategoricalDomain(values=(0, 1))))
    f = random_table_function(space, seed=33)
    rng = random.Random(10)
    contexts = [space.sample_uniform(rng) for _ in range(4)]
    grid = (0.5, 1.0, 2.0, 4.0)
    for c in grid:
        for i, j in all_pairs(3):
            assert noise_strength(f, f, space, i, j, contexts, c=c, sigma=0.0) == 0
    assert calibrate_from_replicas(f, f, space, contexts, sigma=0.0, grid=(4.0, 2.0, 0.5, 1.0), alpha=0.05) == 0.5


# ---------------------------------------------------------------------------
# W-D5 — plan kalibracji po D-G4d / D-G4e (I-D5)
# ---------------------------------------------------------------------------

_FCNET = ["FCNet/protein", "FCNet/slice", "FCNet/naval", "FCNet/parkinsons"]
_NB201_T = "NB201/cifar10-valid"
_NB201_SOURCES = ["NB201/cifar100", "NB201/ImageNet16-120"]


def _fold_entries(plan):
    return [e for e in plan if "fold" in e]


def test_W_D5_fcnet_entry_per_fold_pair_on_remaining_sources():
    """W-D5 — D-G4e (karta §14, decyzja autora 2026-11-28); I-D5: FCNet — jeden wpis na każdy fold (T, S), T ≠ S
    (4 × 3 = 12); kalibracja i walidacja na dwóch źródłach \\ {S, T} (na jednym kalibracja, na drugim walidacja),
    szum połówek A (0, 1) vs B (2, 3). Odpowiedź Q1-45 (i) (a): `{"target": T, "fold": (T, S), "calibrate_on",
    "validate_on", "seeds"}`, kolejność źródeł protein, slice, naval, parkinsons, pierwsze z pozostałych = kalibracja."""
    from p3net.v006.graph import calibration_plan
    fc = [e for e in _fold_entries(calibration_plan()) if str(tuple(e["fold"])[0]).startswith("FCNet/")]
    folds = [tuple(e["fold"]) for e in fc]
    assert sorted(folds) == sorted((t, s) for t in _FCNET for s in _FCNET if s != t)
    for e in fc:
        t, s = tuple(e["fold"])
        rest = [x for x in _FCNET if x not in (t, s)]
        assert e["target"] == t, (t, s)
        assert (e["calibrate_on"], e["validate_on"]) == (rest[0], rest[1]), (t, s)
        assert [tuple(h) for h in e["seeds"]] == [(0, 1), (2, 3)], (t, s)


def test_W_D5_fcnet_fold_entries_never_use_s_or_t():
    """W-D5 (D-G4e: „c liczone na źródłach \\ {S, T}”): w żadnym wpisie foldu FCNet kalibracja ani walidacja nie
    jest celem T ani źródłem selekcji S. Działa przy dowolnej kolejności źródeł (Q1-45 (i))."""
    from p3net.v006.graph import calibration_plan
    fc = [e for e in _fold_entries(calibration_plan()) if str(tuple(e["fold"])[0]).startswith("FCNet/")]
    assert len(fc) == 12
    for e in fc:
        t, s = tuple(e["fold"])
        assert {e["calibrate_on"], e["validate_on"]} == set(_FCNET) - {t, s}, (t, s)


def test_W_D5_nb201_fold_takes_c_from_selection_source_with_flag():
    """W-D5 — D-G4e („NB201 — zostaje jedno źródło, więc c z S, z jawnym zastrzeżeniem”); I-D5: w foldzie NB201
    (T, S), S ∈ {cifar100, ImageNet16-120}, c pochodzi z S i wpis ma `"from_selection_source": True`.
    Odpowiedź Q1-45 (iii) (a): `{"target": T, "fold": (T, S), "c_from": ("NB201", <zbiór S>),
    "from_selection_source": True}`, bez jednostek kalibracji."""
    from p3net.v006.graph import calibration_plan
    nb = [e for e in _fold_entries(calibration_plan()) if tuple(e["fold"])[0] == _NB201_T]
    assert sorted(tuple(e["fold"]) for e in nb) == sorted((_NB201_T, s) for s in _NB201_SOURCES)
    for e in nb:
        s = tuple(e["fold"])[1]
        assert e["from_selection_source"] is True, s
        assert e["target"] == _NB201_T, s
        assert tuple(e["c_from"]) == ("NB201", s.split("/", 1)[1]), s
        assert "calibrate_on" not in e and "seeds" not in e, s


def test_W_D5_nb201_each_source_calibrated_on_itself():
    """W-D5 — D-G4d („każde źródło ma swoje c”: D z cifar100 filtrowane przez c_A z cifar100, D z ImageNet16-120
    przez c_B z ImageNet16-120; walidacja krzyżowa G2-D12 D1). Wpisy NB201 z jednostkami (bez foldu selekcji):
    dokładnie po jednym z kalibracją na każdym źródle, walidacja na drugim. Odpowiedź Q1-45 (iv) (a): zbiór
    `calibrate_on` = zbiór, którego D filtruje to c (bez osobnego klucza); wpisy liczone bez klucza "fold"."""
    from p3net.v006.graph import calibration_plan
    nb = [e for e in calibration_plan() if "fold" not in e and str(e.get("calibrate_on", "")).startswith("NB201/")]
    assert sorted((e["calibrate_on"], e["validate_on"]) for e in nb) == sorted(
        [("NB201/cifar100", "NB201/ImageNet16-120"), ("NB201/ImageNet16-120", "NB201/cifar100")])


def test_W_D5_calibration_plan_has_22_entries_by_kind():
    """W-D5 (odpowiedź Q1-45, §13.8: „22 wpisy”): NB201 2 (bez foldu) + NB201 foldy 2 + FCNet per T 4 (D-G4b, runy
    główne, bez foldu) + FCNet per (T, S) 12 + NHB 2 (`c_from`)."""
    from p3net.v006.graph import calibration_plan
    plan = calibration_plan()
    assert len(plan) == 22
    no_fold = [e for e in plan if "fold" not in e]
    fold = [e for e in plan if "fold" in e]
    assert len([e for e in no_fold if str(e.get("calibrate_on", "")).startswith("NB201/")]) == 2
    assert len([e for e in no_fold if str(e["target"]).startswith("FCNet/")]) == 4
    assert len([e for e in no_fold if str(e["target"]).startswith("NAS-HPO-Bench-II")]) == 2
    assert len([e for e in fold if tuple(e["fold"])[0] == _NB201_T]) == 2
    assert len([e for e in fold if str(tuple(e["fold"])[0]).startswith("FCNet/")]) == 12


# ---------------------------------------------------------------------------
# W-D6 — wzorzec walidacji D-G15 z repliki rozłącznej (I-D6, D-G15a)
# ---------------------------------------------------------------------------

def _strengths(seed):
    rng = random.Random(seed)
    pairs = all_pairs(6)
    return base_strengths({p: rng.random() for p in pairs}, {p: rng.random() for p in pairs})


def test_W_D6_reference_from_disjoint_replica():
    """W-D6 — D-G15a (karta §14, decyzja autora 2026-11-28): wzorzec walidacji z repliki rozłącznej z badanym
    grafem (NB201: graf z 777, wzorzec z 888; FCNet: graf z A, wzorzec z B). Odpowiedź Q1-46 (a):
    `reference_graph(strengths_by_replica, q, *, graph_replica)` = top q par repliki innej niż `graph_replica`,
    osobno dla f1 i f2."""
    from p3net.v006.graph import reference_graph
    by_rep = {777: _strengths(1), 888: _strengths(2)}
    g = reference_graph(by_rep, 30, graph_replica=777)
    assert g.edges_f1 == top_k_edges(by_rep[888][0], 30)
    assert g.edges_f2 == top_k_edges(by_rep[888][1], 30)
    h = reference_graph(by_rep, 30, graph_replica=888)
    assert h.edges_f1 == top_k_edges(by_rep[777][0], 30)


def test_W_D6_reference_independent_of_graph_replica_values():
    """W-D6 („nigdy z tej samej”): zmiana sił repliki badanego grafu nie zmienia wzorca; brak repliki rozłącznej
    (tylko replika grafu) albo `graph_replica` spoza mapy → `ValueError` (odpowiedź Q1-46), nigdy wzorzec z tej
    samej repliki."""
    from p3net.v006.graph import reference_graph
    a = reference_graph({777: _strengths(1), 888: _strengths(2)}, 30, graph_replica=777)
    b = reference_graph({777: _strengths(99), 888: _strengths(2)}, 30, graph_replica=777)
    assert a == b
    with pytest.raises(ValueError):
        reference_graph({777: _strengths(1)}, 30, graph_replica=777)
    with pytest.raises(ValueError):
        reference_graph({777: _strengths(1), 888: _strengths(2)}, 30, graph_replica=999)


# ---------------------------------------------------------------------------
# W-D8 — plik sił per fold (I-D8), część biblioteki
# ---------------------------------------------------------------------------

_T, _S = "FCNet/protein", "FCNet/slice"
_REST = ["FCNet/naval", "FCNet/parkinsons"]


def _save_fold(tmp_path, *, fold=(_T, _S), sources=_REST):
    from p3net.v006.graph import save_base_strengths
    path = tmp_path / "fold.json"        # nazwa pliku (`base_strengths_path`) — skrypt potoku, zakres autora testów 3 (Q1-48 (i))
    save_base_strengths(_strengths(5), path, target=_S, sources=list(sources), q_star=20, q_r_star=10, fold=fold)
    return path


def test_W_D8_fold_file_has_fold_target(tmp_path):
    """I-D8 (odpowiedź Q1-48 (ii)–(iii) (a)): `save_base_strengths(..., target=S, fold=(T, S))` zapisuje w pliku
    `"fold_target" = T`. Nazwa pliku (`base_strengths_path`, `FCNet__protein__FCNet__slice__fold.json`) jest w skrypcie
    potoku — test autora testów 3."""
    path = _save_fold(tmp_path)
    assert json.loads(path.read_text(encoding="utf-8"))["fold_target"] == _T


def test_W_D8_load_fold_file_requires_matching_fold(tmp_path):
    """W-D8 (I-D8; odpowiedź Q1-48 (ii), (iv) (a): `target = S`): plik sił foldu (T, S) — odczyt bez `fold` (run
    selekcji nie podał foldu) → `ValueError`;
    `fold` niezgodny z plikiem (inny T) → `ValueError`; zgodny → siły jak zapisane (kontrola)."""
    from p3net.v006.graph import load_base_strengths
    path = _save_fold(tmp_path)
    with pytest.raises(ValueError):
        load_base_strengths(path, target=_S)
    with pytest.raises(ValueError):
        load_base_strengths(path, target=_S, fold=("FCNet/naval", _S))
    out = load_base_strengths(path, target=_S, fold=(_T, _S))
    assert out["base_strengths"] == _strengths(5)


def test_W_D8_load_refuses_fold_target_among_sources(tmp_path):
    """W-D8 (I-D8: `ValueError`, gdy `fold_target ∈ sources`): plik foldu, w którym lista źródeł zawiera cel foldu
    T (dopisany po zapisie; `strengths_hash` nie obejmuje `sources`, §11.6), jest odrzucany przy odczycie. Zapis
    takiego pliku też jest odrzucany."""
    from p3net.v006.graph import load_base_strengths
    path = _save_fold(tmp_path)
    data = json.loads(path.read_text(encoding="utf-8"))
    data["sources"] = list(data["sources"]) + [_T]
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(ValueError):
        load_base_strengths(path, target=_S, fold=(_T, _S))
    other = tmp_path / "x"
    other.mkdir()
    with pytest.raises(ValueError):
        _save_fold(other, sources=_REST + [_T])
