"""Testy poziomu 1 — `p3net.v006.arms` (interfejs §3; karta grafu §2, D-G5–D-G9, D-G11).

Własności: W-G1 (przez konfigurację), W-G10, W-G11, W-G12, W-G18, W-G19, W-G20, W-G22.
Runda 2: nazwy przestrzeni i `dataset` (I-S1, Q1-01), `base_strengths` per cel (I-S2, Q1-02),
`random_graph` z liczbami krawędzi (I-S3), `DEFINITION_PAIR` (I-S12), `graph_hash` (I-S10).
Autor: niezależny autor testów (sesja 1), bez wglądu w implementację.
"""

from __future__ import annotations

import random
from fractions import Fraction

import pytest

from _v006_s1_support import (
    IIPLUS_DATASET,
    IIPLUS_SPACE_NAME,
    NB201_DATASET,
    NB201_N_VARS,
    NB201_SPACE_NAME,
    SPACES,
    all_pairs,
    base_strengths,
    history_key,
    k_reference,
    run,
    swaps_reference,
    trap_problem,
)
from p3net.v005.baselines.mo_ls import MOLS
from p3net.v006.arms import ARMS, arm_config, build_method, graph_hash, guard_no_nkg
from p3net.v006.arms import SPACES as ARMS_SPACES
from p3net.v006.elympus import P3ELyMPuSV6
from p3net.v006.graph import EMPTY_GRAPH, DomainGraph, arm_rng, perturbed_graph, random_graph, top_k_edges

Q_STAR = 50      # k = 5 przy |P⁺| = 10
Q_R_STAR = 20    # k = 3 przy |P⁺| = 10
SEED = 122
GRAPH_ARMS = ("KG", "KG-random", "weak", "bad", "oracle-KG")
ELYMPUS_ARMS = ("V0", "V0-v005-order") + GRAPH_ARMS



def _nb201_base():
    """|P⁺| = 10 z 15 par NB201 (6 krawędzi komórki), siły parami różne; 5 par z D = 0."""
    pairs = all_pairs(NB201_N_VARS)
    vals = [0.9 - 0.07 * r for r in range(10)] + [0.0] * 5
    return {p: v for p, v in zip(pairs, vals)}


def _cfg(arm, *, seed=SEED, q_star=Q_STAR, q_r_star=Q_R_STAR, base=None, space=NB201_SPACE_NAME,
         dataset=NB201_DATASET):
    b = _nb201_base() if base is None else base
    return arm_config(arm, space, dataset=dataset, q_star=q_star, q_r_star=q_r_star, seed=seed,
                      base_strengths=base_strengths(b))


def _graph_of(cfg):
    return cfg["graph"]


def _is_empty_graph(g):
    return g is None or g.is_empty()


# ---------------------------------------------------------------------------
# Lista ramion, klucze konfiguracji, budżet
# ---------------------------------------------------------------------------

def test_I_S1_spaces_constant():
    """Interfejs §10 I-S1 (odpowiedź Q1-01): `SPACES` = pięć przestrzeni toru G w ustalonej kolejności."""
    assert tuple(ARMS_SPACES) == SPACES


def test_Z4_arm_config_records_space_and_dataset():
    """Interfejs §3 / §10 I-S1: konfiguracja zapisuje instancję. Odpowiedź Q1-26 (a): klucz "space" =
    nazwa przestrzeni z wywołania, osobny klucz "dataset" = zbiór."""
    cfg = _cfg("KG")
    assert cfg["space"] == NB201_SPACE_NAME
    assert cfg["dataset"] == NB201_DATASET


def test_W_G20_arms_list_has_no_nkg():
    """W-G20 (Plan (b-1): ramiona NKG wypadają): lista ramion = 8 ramion karty §2, bez NKG. Odpowiedź Q1-47 (i) (b):
    `ARMS` bez zmian; KG-f1 / KG-f2 w osobnej stałej `EXPLORATORY_ARMS`."""
    assert tuple(ARMS) == ("V0", "V0-v005-order", "KG", "KG-random", "weak", "bad", "oracle-KG", "MO-LS")
    assert not any(a.upper().startswith("NKG") for a in ARMS)


def test_Z4_arm_config_keys_seed_space_budget():
    """Interfejs §3 / karta §2 („wszystkie ramiona: b = 350”): konfiguracja każdego ramienia ma klucze
    arm, method, graph, value_order, seed, space, budget; budżet 350, seed i przestrzeń z wywołania."""
    for arm in ARMS:
        cfg = _cfg(arm)
        assert {"arm", "method", "graph", "value_order", "seed", "space", "budget"} <= set(cfg), arm
        assert cfg["arm"] == arm
        assert cfg["budget"] == 350
        assert cfg["seed"] == SEED


# ---------------------------------------------------------------------------
# W-G22 — ramiona różnią się tylko grafem albo porządkiem
# ---------------------------------------------------------------------------

def _diff_keys(a: dict, b: dict) -> set:
    return {k for k in set(a) | set(b) if a.get(k, object()) != b.get(k, object())}


@pytest.mark.parametrize("arm", GRAPH_ARMS)
def test_W_G22_graph_arms_differ_from_v0_only_in_graph(arm):
    """W-G22 (karta §2; interfejs §3): konfiguracja ramienia z grafem różni się od V0 wyłącznie kluczem
    "graph" (poza nazwą ramienia "arm"); graf jest niepusty."""
    v0 = _cfg("V0")
    cfg = _cfg(arm)
    assert _diff_keys(v0, cfg) - {"arm"} == {"graph"}
    assert _is_empty_graph(v0["graph"])
    assert not _is_empty_graph(cfg["graph"])


def test_W_G22_v005_order_differs_only_in_value_order():
    """W-G22 / R2-D8: V0-v005-order różni się od V0 wyłącznie kluczem "value_order" ("v005" vs
    "full"); graf pusty jak w V0."""
    v0 = _cfg("V0")
    cfg = _cfg("V0-v005-order")
    assert _diff_keys(v0, cfg) - {"arm"} == {"value_order"}
    assert v0["value_order"] == "full"
    assert cfg["value_order"] == "v005"


@pytest.mark.parametrize("arm", ELYMPUS_ARMS)
def test_W_G22_built_method_equals_direct_construction(arm):
    """W-G22: metoda zbudowana z konfiguracji ramienia = P3ELyMPuSV6 z tym samym grafem i porządkiem
    (ta sama historia przy tym samym seedzie) — ramię nie zmienia niczego poza `graph` /
    `value_order`."""
    space, f, _ = trap_problem()  # 6 zmiennych jak NB201
    cfg = _cfg(arm)
    m = build_method(cfg, space, random.Random(SEED), shadow_objective=f)  # I1-01 (→ T1): ramię eLyMPuS z shadow ≠ "off" wymaga shadow_objective
    assert type(m) is P3ELyMPuSV6
    direct = P3ELyMPuSV6(space, 350, random.Random(SEED),
                         graph=None if _is_empty_graph(cfg["graph"]) else cfg["graph"],
                         value_order=cfg["value_order"], shadow=cfg["shadow"], shadow_objective=f)
    assert history_key(run(m, f, 350)) == history_key(run(direct, f, 350))


# ---------------------------------------------------------------------------
# W-G1 przez konfigurację — brak par z D > 0 ⇒ graf pusty ⇒ KG = V0
# ---------------------------------------------------------------------------

def test_W_G1_kg_without_positive_pairs_equals_v0():
    """W-G1 + D-G7 („brak par z D > 0 dla obu celów → brak grafu”): baza z samymi D = 0 daje KG z
    pustym grafem, którego historia = historia V0 przy tym samym seedzie."""
    zero = {p: 0.0 for p in all_pairs(NB201_N_VARS)}
    kg = _cfg("KG", base=zero)
    assert _is_empty_graph(kg["graph"])
    space, f, _ = trap_problem()
    h_kg = history_key(run(build_method(kg, space, random.Random(SEED), shadow_objective=f), f, 350))  # I1-01 (→ T1): ramię eLyMPuS z shadow ≠ "off" wymaga shadow_objective
    h_v0 = history_key(run(build_method(_cfg("V0", base=zero), space, random.Random(SEED), shadow_objective=f), f, 350))
    assert h_kg == h_v0


# ---------------------------------------------------------------------------
# W-G10 — KG przy q*, KG-losowy przy q_r*
# ---------------------------------------------------------------------------

def test_W_G10_kg_graph_is_top_k_at_q_star():
    """W-G10 / D-G5 / D-G8: graf KG = top q* par bazy, osobno dla f1 i f2 (tu te same siły); nie zależy
    od q_r*. Oracle KG: ta sama procedura przy q* (G1-O10)."""
    base = _nb201_base()
    expected = top_k_edges(base, Q_STAR)
    assert len(expected) == k_reference(Q_STAR, 10)
    for arm in ("KG", "oracle-KG"):
        g = _graph_of(_cfg(arm))
        assert g.edges_f1 == expected and g.edges_f2 == expected, arm
        assert _graph_of(_cfg(arm, q_r_star=75)) == g


def test_W_G10_random_graph_density_from_q_r_star():
    """W-G10 / W-G12 (R2-D20: gęstość KG-losowego z q_r*): liczba krawędzi KG-losowego per cel =
    k(q_r*) i nie zależy od q*."""
    for q_r in (5, 20, 75):
        g = _graph_of(_cfg("KG-random", q_r_star=q_r))
        assert len(g.edges_f1) == k_reference(q_r, 10), q_r
        assert len(g.edges_f2) == k_reference(q_r, 10), q_r
        g2 = _graph_of(_cfg("KG-random", q_r_star=q_r, q_star=10))
        assert len(g2.edges_f1) == k_reference(q_r, 10)


# ---------------------------------------------------------------------------
# W-G11 — słaba i zła
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("arm,frac", [("weak", Fraction(1, 10)), ("bad", Fraction(1, 2))])
def test_W_G11_weak_bad_density_and_swaps(arm, frac):
    """W-G11 (Plan (b-1), G1-V7, R2-D12): słaba / zła = KG przy q* z 10 % / 50 % zamian krawędź ↔ para
    nieznana; gęstość stała; liczba zamian s = min(round_half_up(f·|E|), |E|, |nie-E|) (≥ 1)."""
    kg = _graph_of(_cfg("KG"))
    n_pairs = len(all_pairs(NB201_N_VARS))
    for seed in range(122, 127):
        g = _graph_of(_cfg(arm, seed=seed))
        for before, after in ((kg.edges_f1, g.edges_f1), (kg.edges_f2, g.edges_f2)):
            s = swaps_reference(frac, len(before), n_pairs - len(before))
            assert len(after) == len(before)
            assert len(before - after) == s
            assert len(after - before) == s


@pytest.mark.parametrize("arm", ["weak", "bad"])
def test_W_G11_weak_bad_per_run_stream(arm):
    """W-G11 (strumień seed + 10⁶, per run): ten sam seed → ten sam graf; różne seedy runów dają
    różne grafy (co najmniej jeden z 10 seedów różni się od seeda 122)."""
    a = _graph_of(_cfg(arm, seed=122))
    assert _graph_of(_cfg(arm, seed=122)) == a
    assert any(_graph_of(_cfg(arm, seed=s)) != a for s in range(123, 133))


@pytest.mark.parametrize("arm,frac", [("weak", 0.1), ("bad", 0.5)])
def test_W_G11_weak_bad_reproducible_from_public_functions(arm, frac):
    """W-G11: graf słabej / złej = `perturbed_graph(graf KG, f, n_vars, arm_rng(seed))` — jedno
    wywołanie, jeden strumień, kolejność f1 potem f2 (odpowiedź Q1-07)."""
    for seed in (122, 140, 181):
        kg = _graph_of(_cfg("KG", seed=seed))
        expected = perturbed_graph(kg, frac, NB201_N_VARS, arm_rng(seed))
        assert _graph_of(_cfg(arm, seed=seed)) == expected


# ---------------------------------------------------------------------------
# W-G12 — KG-losowy
# ---------------------------------------------------------------------------

def test_W_G12_random_arm_per_run_stream():
    """W-G12 (R2-D20: graf per run ze strumienia seed + 10⁶): ten sam seed → ten sam graf; różne seedy
    → różne grafy."""
    a = _graph_of(_cfg("KG-random", seed=122))
    assert _graph_of(_cfg("KG-random", seed=122)) == a
    assert any(_graph_of(_cfg("KG-random", seed=s)) != a for s in range(123, 133))


def test_W_D1_W_G12_kg_random_at_q_r_star_equal_q_star_is_random_not_kg():
    """W-D1 / W-G12 (poprawione) — R2-D20a (decyzja autora 2026-11-28, zastępuje zdanie R2-D20 „liczone raz”);
    interfejs §13.1 I-D1: KG-losowy przy q_r* = q* NIE jest KG. Graf ma dokładnie k(q_r*) krawędzi na cel,
    pochodzi ze strumienia seed + 10⁶ (= `random_graph(n, k, k, arm_rng(seed))`, jak przy q_r* ≠ q*), a przy
    ustalonym seedzie różni się od grafu KG. Test padnie przy dawnej regule „= KG”."""
    k = k_reference(30, 10)                       # = 3 przy |P⁺| = 10
    kg = _cfg("KG", q_star=30, q_r_star=30)
    for seed in (SEED, 140, 181):
        g = _graph_of(_cfg("KG-random", q_star=30, q_r_star=30, seed=seed))
        assert len(g.edges_f1) == k and len(g.edges_f2) == k, seed
        assert g == random_graph(NB201_N_VARS, k, k, arm_rng(seed)), seed
    assert _graph_of(_cfg("KG-random", q_star=30, q_r_star=30, seed=SEED)) != _graph_of(kg)


def test_W_G12_random_arm_reproducible_from_public_functions():
    """W-G12 (odpowiedź Q1-06, I-S3): graf KG-losowego = `random_graph(n_vars, k_f1(q_r*), k_f2(q_r*),
    arm_rng(seed))`, k_c z D-G5 (liczby krawędzi)."""
    k = k_reference(Q_R_STAR, 10)
    for seed in (122, 181):
        expected = random_graph(NB201_N_VARS, k, k, arm_rng(seed))
        assert _graph_of(_cfg("KG-random", seed=seed)) == expected


# ---------------------------------------------------------------------------
# W-G18 — II-Plus: krawędź momentum–optymalizator
# ---------------------------------------------------------------------------

def _iiplus_layout():
    from p3net.v006.benchmarks.nhb2plus import DEFINITION_PAIR, NHB2_SHARED_PAIRS, VARIABLES
    names = list(VARIABLES)
    io, im = names.index("optimizer"), names.index("momentum")      # I-S12 (odpowiedź Q1-18)
    def_pair = (min(io, im), max(io, im))
    assert tuple(DEFINITION_PAIR) == def_pair
    shared = sorted((min(names.index(a), names.index(b)), max(names.index(a), names.index(b)))
                    for a, b in NHB2_SHARED_PAIRS)
    assert len(shared) == 28
    return len(names), def_pair, shared


def _iiplus_cfg(arm, *, seed=SEED, q_star=Q_STAR, q_r_star=Q_R_STAR, extra=True):
    n, def_pair, shared = _iiplus_layout()
    base = {p: 0.95 - 0.01 * r for r, p in enumerate(shared)}   # |P⁺| = 28
    if extra:
        base[def_pair] = 1.0                                     # nie wchodzi do P⁺ ani k (R3-N6)
        other = next(p for p in all_pairs(n) if p not in base)
        base[other] = 0.999                                      # para z nowym HP: „nieznana” (D-G9)
    return arm_config(arm, IIPLUS_SPACE_NAME, dataset=IIPLUS_DATASET, q_star=q_star, q_r_star=q_r_star, seed=seed,
                      base_strengths=base_strengths(base)), def_pair, shared


def test_W_G18_definition_edge_in_graph_arms_not_in_v0():
    """W-G18 (R3-N6, D-G9): na II-Plus krawędź momentum–optymalizator jest w definition_edges KG,
    KG-losowego i oracle KG; V0 ma graf pusty (bez tej krawędzi)."""
    for arm in ("KG", "KG-random", "oracle-KG"):
        cfg, def_pair, _ = _iiplus_cfg(arm)
        g = cfg["graph"]
        assert def_pair in g.definition_edges, arm
        assert def_pair in g.edges(0) and def_pair in g.edges(1), arm
    v0, def_pair, _ = _iiplus_cfg("V0")
    assert _is_empty_graph(v0["graph"])


def test_W_G18_definition_edge_outside_p_plus_and_k():
    """W-G18 (R3-N6: „nie wchodzi do P⁺ ani do k”; D-G9 / R2-P20: k od P⁺ wśród 28 par wspólnych;
    38 par z nowymi HP „nieznana”): krawędzie bazy KG = top q* wśród 28 par wspólnych; ani para
    z definicji, ani para z nowym HP nie trafiają do edges_f1/edges_f2, mimo najwyższego D."""
    cfg, def_pair, shared = _iiplus_cfg("KG")
    g = cfg["graph"]
    k = k_reference(Q_STAR, 28)
    assert len(g.edges_f1) == k and len(g.edges_f2) == k
    assert g.edges_f1 <= set(shared)
    assert def_pair not in g.edges_f1 and def_pair not in g.edges_f2
    expected = top_k_edges({p: 0.95 - 0.01 * r for r, p in enumerate(shared)}, Q_STAR)
    assert g.edges_f1 == expected


def test_W_G18_definition_edge_outside_random_draw():
    """W-G18 (R3-N6: „zepsucie i losowanie jej nie dotyczą”): w KG-losowym na II-Plus krawędź z
    definicji nie jest losowana — nie występuje w edges_f1/edges_f2, liczba krawędzi losowych = k(q_r*)
    od |P⁺| = 28, a definition_edges zawiera ją w każdym runie."""
    for seed in range(122, 132):
        cfg, def_pair, _ = _iiplus_cfg("KG-random", seed=seed)
        g = cfg["graph"]
        assert def_pair not in g.edges_f1 and def_pair not in g.edges_f2
        assert len(g.edges_f1) == k_reference(Q_R_STAR, 28)
        assert g.definition_edges == frozenset({def_pair})


@pytest.mark.parametrize("arm", ["V0-v005-order", "weak", "bad"])
def test_W_G18_arms_not_run_on_iiplus_refused(arm):
    """Karta §2 (Plan (b-1): na II-Plus tylko V0, KG, KG-losowy, oracle KG + MO-LS): ramiona z 9
    przestrzeni (V0-v005-order, słaba, zła) nie mają konfiguracji na II-Plus — ValueError
    (odpowiedź Q1-22)."""
    _iiplus_cfg("KG")  # kontrola: poprawne wywołanie działa
    with pytest.raises(ValueError):
        _iiplus_cfg(arm)


# ---------------------------------------------------------------------------
# W-G19 — MO-LS z v005 bez zmian
# ---------------------------------------------------------------------------

def test_W_G19_mols_config_v005_except_seed_space_budget():
    """W-G19 (G2-D1 W (i)): konfiguracja MO-LS różni się między seedami tylko kluczem "seed"; metoda
    to dokładnie klasa v005 `MOLS` i jej `config()` = `config()` MOLS v005."""
    a = _cfg("MO-LS", seed=122)
    b = _cfg("MO-LS", seed=181)
    assert _diff_keys(a, b) == {"seed"}
    assert _is_empty_graph(a["graph"])
    space, f, _ = trap_problem()
    m = build_method(a, space, random.Random(122))
    assert type(m) is MOLS
    ref = MOLS(space, 350, random.Random(122))
    assert m.config() == ref.config()


@pytest.mark.parametrize("seed", [122, 150])
def test_W_G19_mols_history_identical_to_v005(seed):
    """W-G19 (R2-D17: kod v005 bez zmian): MO-LS zbudowany z konfiguracji ramienia ma historię
    identyczną z v005 `MOLS(space, 350, Random(seed))`."""
    space, f, _ = trap_problem()
    m = build_method(_cfg("MO-LS", seed=seed), space, random.Random(seed))
    ref = MOLS(space, 350, random.Random(seed))
    assert history_key(run(m, f, 350)) == history_key(run(ref, f, 350))


# ---------------------------------------------------------------------------
# W-G20 — strażnik NKG
# ---------------------------------------------------------------------------

_NKG_SPELLINGS = ["NKG", "nkg", "Nkg", "NKG-1/x", "NKG-zamknięty", "NKG-closed", "nkg_closed", "NKG1x"]


@pytest.mark.parametrize("name", _NKG_SPELLINGS)
def test_W_G20_guard_refuses_nkg_any_spelling(name):
    """W-G20 (interfejs §3: ValueError dla ramienia NKG, dowolna pisownia „NKG*”)."""
    with pytest.raises(ValueError):
        guard_no_nkg({"arm": name, "space": NB201_SPACE_NAME, "seed": SEED, "budget": 350})


def test_W_G20_guard_accepts_all_listed_arms():
    """W-G20: strażnik przepuszcza konfiguracje wszystkich 8 ramion karty (w tym „KG”, „oracle-KG”,
    które zawierają „KG”, ale nie zaczynają się od „NKG”)."""
    for arm in ARMS:
        guard_no_nkg(_cfg(arm))


@pytest.mark.parametrize("name", ["NKG", "NKG-1/x", "nkg_closed"])
def test_W_G20_arm_config_refuses_nkg(name):
    """W-G20 („brak ramion NKG w konfiguracji G6a i G6b”): `arm_config` nie buduje ramienia NKG —
    ValueError (kontrola: to samo wywołanie z „KG” działa, więc błąd nie wynika z innych argumentów)."""
    _cfg("KG")
    with pytest.raises(ValueError):
        _cfg(name)


# ---------------------------------------------------------------------------
# graph_hash (interfejs §10 I-S10; §8 rekord runu)
# ---------------------------------------------------------------------------

def _dg(e1, e2, d=()):
    return DomainGraph(edges_f1=frozenset(e1), edges_f2=frozenset(e2), definition_edges=frozenset(d))


def test_I_S10_graph_hash_sha256_and_deterministic():
    """I-S10: `graph_hash` = SHA-256 kanonicznej postaci grafu (64 znaki szesnastkowe); ten sam graf
    zbudowany w innej kolejności krawędzi → ten sam hash; None (V0) = hash `EMPTY_GRAPH`."""
    a = _dg([(0, 1), (2, 3), (1, 4)], [(0, 2)])
    b = _dg([(1, 4), (0, 1), (2, 3)], [(0, 2)])
    h = graph_hash(a)
    assert isinstance(h, str) and len(h) == 64 and all(ch in "0123456789abcdef" for ch in h.lower())
    assert graph_hash(b) == h
    assert graph_hash(None) == graph_hash(EMPTY_GRAPH)


def test_I_S10_graph_hash_distinguishes_objectives_and_definition_edges():
    """I-S10: hash rozróżnia krawędź w f1 od tej samej w f2, krawędź bazy od krawędzi z definicji
    i grafy różniące się jedną krawędzią."""
    base = _dg([(0, 1)], [(2, 3)])
    variants = [_dg([(2, 3)], [(0, 1)]), _dg([(0, 1)], [(2, 3)], [(4, 5)]), _dg([(0, 1), (1, 2)], [(2, 3)]),
                _dg([], [(2, 3)], [(0, 1)]), EMPTY_GRAPH]
    hashes = {graph_hash(base)} | {graph_hash(v) for v in variants}
    assert len(hashes) == 1 + len(variants)


# ---------------------------------------------------------------------------
# Pomiar cieniowy w konfiguracji ramienia (I-S8)
# ---------------------------------------------------------------------------

def test_W_G14_arm_shadow_mode_by_space():
    """W-G14 (R2-D11 po b-1) + I-S8: tryb pomiaru cieniowego w konfiguracji ramienia eLyMPuS.
    Odpowiedź Q1-27 (a): `arm_config` ustawia "shadow" wg przestrzeni — JAHS-Bench-201 →
    "first100", pozostałe → "all"; MO-LS → "off" (brak pamięci eLyMPuS; I-S8 runda 2);
    `build_method(..., shadow_objective=f)` przekazuje funkcję."""
    assert _cfg("KG")["shadow"] == "all"
    assert _cfg("V0")["shadow"] == "all"
    assert _cfg("MO-LS")["shadow"] == "off"
    jahs = arm_config("KG", "JAHS-Bench-201", dataset="cifar10", q_star=Q_STAR, q_r_star=Q_R_STAR, seed=SEED,
                      base_strengths=base_strengths(_nb201_base()))
    assert jahs["shadow"] == "first100"
    space, f, _ = trap_problem()
    m = build_method(_cfg("KG"), space, random.Random(SEED), shadow_objective=f)
    assert m.config()["shadow"] == "all"


# ---------------------------------------------------------------------------
# Plan kalibracji c i konfiguracja selekcji q (I-S11; W-G7, W-G10)
# ---------------------------------------------------------------------------

_EXCLUDED_EVERYWHERE = {"NB201/cifar10", "NAS-HPO-Bench-II/cifar10", "NAS-HPO-Bench-II-Plus/cifar10"}


def _measured(plan):
    """Wpisy z kalibracją na jednostkach (zbiór, seed) — I-L3: klucze target, calibrate_on, validate_on, seeds."""
    return [e for e in plan if "calibrate_on" in e]


def test_W_G7_calibration_plan_cross_validation_nb201():
    """W-G7 (G2-D12 D1, odpowiedź Q1-16; D-G4b: NB201 bez zmian; I-L3: wpisy per fold z kluczem target):
    c kalibrowane na szumie NB201/cifar100 (seedy 777/888), walidacja na NB201/ImageNet16-120, i odwrotnie;
    oba wpisy należą do foldu z celem NB201/cifar10-valid. Moduł `p3net.v006.graph` (odpowiedź Q1-28). Odpowiedź Q1-45:
    wpisy liczone bez klucza "fold" (wpisy foldów selekcji NB201 mają `c_from`, nie jednostki)."""
    from p3net.v006.graph import calibration_plan
    nb = [e for e in _measured(calibration_plan()) if "fold" not in e and str(e["calibrate_on"]).startswith("NB201/")]
    pairs = {(e["calibrate_on"], e["validate_on"]) for e in nb}
    assert pairs == {("NB201/cifar100", "NB201/ImageNet16-120"), ("NB201/ImageNet16-120", "NB201/cifar100")}
    assert len(nb) == 2
    for e in nb:
        assert e["target"] == "NB201/cifar10-valid"
        assert set(e["seeds"]) == {777, 888}


def test_W_G7_calibration_units_disjoint_in_every_entry():
    """W-G7 (karta §14 Q1-29: rozłączność jednostek (zbiór, seed)); D-G4b / I-L3 (kalibracja per fold, wyłącznie
    na źródłach foldu): każdy wpis to albo kalibracja na jednostkach (target, calibrate_on, validate_on, seeds),
    albo przeniesienie (target, c_from). We wpisach z jednostkami: kalibracja i walidacja rozłączne, żaden zbiór
    nie jest celem foldu ani instancją „Wykluczone wszędzie”."""
    from p3net.v006.graph import calibration_plan
    plan = calibration_plan()
    assert plan
    for e in plan:
        assert "target" in e, e
        has_units = {"calibrate_on", "validate_on", "seeds"} <= set(e)
        has_from = "c_from" in e
        assert has_units != has_from, e          # dokładnie jeden rodzaj wpisu
        if has_units:
            assert len(list(e["seeds"])) >= 1
            cal = {(e["calibrate_on"], s) for s in e["seeds"]}
            val = {(e["validate_on"], s) for s in e["seeds"]}
            assert not (cal & val), e
            for name in (e["calibrate_on"], e["validate_on"]):
                assert name != e["target"], e
                assert name not in _EXCLUDED_EVERYWHERE, e


_FCNET = ["FCNet/protein", "FCNet/slice", "FCNet/naval", "FCNet/parkinsons"]


def test_D_G4b_calibration_plan_fcnet_per_fold():
    """D-G4b (karta §14, poprawka 2026-11-28, decyzja autora; I-L3): FCNet — 4 wpisy, po jednym na fold
    (cel ∈ protein, slice, naval, parkinsons); c kalibrowane na szumie połówek A (seedy 0, 1) vs B (seedy 2, 3),
    jak G1-V6 (v) i NB201 777 vs 888 — wpis używa wszystkich czterech seedów treningu FCNet; kalibracja na pierwszym
    źródle foldu, walidacja na drugim, kolejność źródeł protein, slice, naval, parkinsons bez celu. Odpowiedź Q1-45 (ii)
    (a): wpisy per T (runy główne) zostają obok 12 wpisów per (T, S); tu liczone bez klucza "fold"."""
    from p3net.v006.graph import calibration_plan
    fc = [e for e in _measured(calibration_plan()) if "fold" not in e and str(e["target"]).startswith("FCNet/")]
    assert len(fc) == 4
    by_target = {e["target"]: e for e in fc}
    assert set(by_target) == set(_FCNET)
    for t, e in by_target.items():
        sources = [s for s in _FCNET if s != t]
        assert (e["calibrate_on"], e["validate_on"]) == (sources[0], sources[1]), t
        flat = set()
        for s in e["seeds"]:
            flat |= set(s) if isinstance(s, (tuple, list)) else {s}
        assert flat == {0, 1, 2, 3}, t            # obie połówki, nie same seedy (2, 3)


def test_D_G4b_calibration_plan_fcnet_seed_halves_format():
    """D-G4b (poprawka 2026-11-28): szum = połówka A vs połówka B. Odpowiedź Q1-43 (a): `seeds` = dwie połówki
    porównywane jak dwa seedy NB201, `((0, 1), (2, 3))` — pierwsza A, druga B."""
    from p3net.v006.graph import calibration_plan
    fc = [e for e in _measured(calibration_plan()) if "fold" not in e and str(e["target"]).startswith("FCNet/")]
    assert len(fc) == 4
    for e in fc:
        assert [tuple(h) for h in e["seeds"]] == [(0, 1), (2, 3)], e["target"]


def test_W_D5_calibration_plan_nhb_takes_c_A():
    """W-D5 — D-G4d (karta §14, decyzja autora 2026-11-28; zastępuje `c_from = "NB201/cifar10-valid"` z D-G4b);
    interfejs §13.1 I-D5: NHB-II i II-Plus (wycinek G1-15 = treningi CIFAR-100) biorą c_A, czyli c skalibrowane na
    NB201 cifar100: po jednym wpisie z `c_from = ("NB201", "cifar100")`, bez własnych jednostek kalibracji."""
    from p3net.v006.graph import calibration_plan
    plan = calibration_plan()
    for t in ("NAS-HPO-Bench-II/cifar10", "NAS-HPO-Bench-II-Plus/cifar10"):
        entries = [e for e in plan if e.get("target") == t]
        assert len(entries) == 1, t
        assert tuple(entries[0]["c_from"]) == ("NB201", "cifar100"), t
        assert "calibrate_on" not in entries[0] and "seeds" not in entries[0]


def test_D_G4b_calibration_plan_has_no_jahs_entry():
    """D-G4b („JAHS: N = 0, filtr nie zmienia D”). Odpowiedź Q1-41 (a): plan nie ma wpisów dla celów JAHS
    (kalibracja zbędna)."""
    from p3net.v006.graph import calibration_plan
    assert not [e for e in calibration_plan() if str(e.get("target", "")).startswith("JAHS-Bench-201/")]


@pytest.mark.parametrize("which,arm", [("q_star", "KG"), ("q_r_star", "KG-random")])
def test_W_G10_selection_config(which, arm):
    """W-G10 (D-G8, G1-V5, R2-D13): selekcja q* na KG, q_r* na KG-losowym, b = 350, seedy 1–30, źródła =
    źródła \\ {S, T}, bez celu foldu. Odpowiedź Q1-30 (a): fold NB201 = (T, S) =
    ("NB201/cifar10-valid", "NB201/cifar100") → źródła bazy = ["NB201/ImageNet16-120"]. Moduł `p3net.v006.arms` (odpowiedź Q1-28)."""
    from p3net.v006.arms import selection_config
    cfg = selection_config(("NB201/cifar10-valid", "NB201/cifar100"), 20, which)
    assert cfg["arm"] == arm
    assert cfg["budget"] == 350
    assert sorted(cfg["seeds"]) == list(range(1, 31))
    assert list(cfg["sources"]) == ["NB201/ImageNet16-120"]
    assert "NB201/cifar10-valid" not in cfg["sources"]
