"""Testy poziomu 1 — runda G4d, analizy (interfejs §13.5 I-D16, I-D17, §13.8 I-D17a; rejestr G1 A1, TOST, EX4, R2-D10,
R5-A; aneks 2 §2.1 — źródło reguły TOST, na które powołuje się wpis TOST; odpowiedzi rundy 12 Q1-52–Q1-55).

Własności: W-D15 (test (B), TOST, Y, klasa mocy EX4 — przykłady liczone ręcznie z definicji rejestru), W-D16.
Autor: niezależny autor testów (sesja 1), bez wglądu w implementację. Dane: wyłącznie liczby wymyślone w teście.
"""

from __future__ import annotations

import re
from fractions import Fraction

import pytest

from _v006_s1_support import EX4_POWER_LOW, EX4_POWER_OK, close
from p3net.v006.measures import HORIZON, MISSING, budget_to_target, main_measure

# ---------------------------------------------------------------------------
# W-D16 — horyzont jako parametr (I-D17)
# ---------------------------------------------------------------------------

_TRACE = [0.0] * 149 + [1.0] * 201          # 350 ewaluacji, cel 1.0 osiągnięty w ewaluacji 150


def test_W_D16_horizon_100_missing_is_101():
    """W-D16 (I-D17: h = 100 dla EX2 / EX3 / TOST): przy `horizon=100` cel osiągnięty dopiero w ewaluacji 150
    (po horyzoncie) albo wcale → 101 (= h + 1); cel w ewaluacji ≤ 100 → ta ewaluacja."""
    assert budget_to_target(_TRACE, 1.0, higher_is_better=True, horizon=100) == 101
    assert budget_to_target([0.0] * 350, 1.0, higher_is_better=True, horizon=100) == 101
    hit100 = [0.0] * 99 + [1.0] * 251
    assert budget_to_target(hit100, 1.0, higher_is_better=True, horizon=100) == 100
    assert budget_to_target([1.0] * 350, 1.0, higher_is_better=True, horizon=100) == 1
    igd = [5.0] * 99 + [0.5] * 251
    assert budget_to_target(igd, 1.0, higher_is_better=False, horizon=100) == 100
    assert budget_to_target(igd, 0.1, higher_is_better=False, horizon=100) == 101


def test_W_D16_default_horizon_unchanged():
    """I-D17 („stała HORIZON bez zmian”): HORIZON = 350, MISSING = 351; bez `horizon` ten sam ślad daje 150, a
    `horizon=350` = wywołanie domyślne."""
    assert HORIZON == 350 and MISSING == 351
    assert budget_to_target(_TRACE, 1.0, higher_is_better=True) == 150
    assert budget_to_target(_TRACE, 1.0, higher_is_better=True, horizon=350) == 150
    assert budget_to_target([0.0] * 350, 1.0, higher_is_better=True, horizon=350) == MISSING


def test_W_D16_I_D17a_main_measure_horizon_100():
    """I-D17a (§13.8, luka §13 z odpowiedzi rundy 12): `main_measure(traces, targets, horizon=100)` — cele @50 / @75 /
    @100, brak = 101. HV = 1, 2, …, 350; cele HV 10, 80, 150 → 10, 80, 101 (150 > h) → (10 + 80 + 101)/3 = 191/3."""
    trace = [float(i + 1) for i in range(350)]
    targets = {50: {"hv": 10.0}, 75: {"hv": 80.0}, 100: {"hv": 150.0}}
    assert main_measure({"hv": trace}, targets, horizon=100) == pytest.approx(191 / 3, abs=1e-12)
    assert main_measure({"hv": trace}, {50: {"hv": 400.0}, 75: {"hv": 400.0}, 100: {"hv": 400.0}},
                        horizon=100) == pytest.approx(101.0, abs=1e-12)


def test_W_D16_I_D17a_main_measure_default_horizon_unchanged():
    """I-D17a („h = 350 bez zmian”): wywołanie z `horizon=350` = wywołanie domyślne z celami @100 / @200 / @350
    (przykład z `test_measures_analysis.py`: 50, 120, 351 → 521/3)."""
    trace = [float(i + 1) for i in range(350)]
    targets = {100: {"hv": 50.0}, 200: {"hv": 120.0}, 350: {"hv": 400.0}}
    assert main_measure({"hv": trace}, targets, horizon=350) == main_measure({"hv": trace}, targets)
    assert main_measure({"hv": trace}, targets) == pytest.approx(521 / 3, abs=1e-12)


# ---------------------------------------------------------------------------
# W-D15 — test (B) (A1)
# ---------------------------------------------------------------------------
# Ręcznie z A1 kroki 1–4, pary (a_i, b_i), S_ij = sign(b_j − a_i):
# s1 = [(1, 2), (3, 0)]: S = [[+1, −1], [−1, −1]], C = −2, δ = −1/2; U = (0, −2), W = (0, −2);
#     Φ = (2·0 + 4, 2·(−4) + 4) = (4, −4); φ = ±1; V = 2 / (2·1) = 1.
# s2 = [(0, 1), (0, 1)]: S ≡ +1, C = 4, δ = 1; U = W = (2, 2); Φ = 2·4 − 8 = 0; V = 0.
# {s1, s2}: T = (−1/2 + 1)/2 = 1/4; SE = √(1 + 0)/2 = 1/2; z = 1/2.
# s1 sam: T = −1/2, SE = 1, z = −1/2.
# s0 = [(1, 3), (3, 1)]: S = [[+1, 0], [0, −1]], C = 0, Φ = (4, −4), V = 1 > 0 → T = 0, z = 0 → każde |z*| ≥ 0
#     → c = 1 999, p = 2 000 / 2 000 = 1.
# sz = [(1, 1), (2, 2)]: S = [[0, +1], [−1, 0]], C = 0, U + W = (0, 0) → Φ = 0 → SE = 0, T = 0 → p = 1 (krok 5).
# sinf = [(0, 10), (0, 10)]: T = 1, SE = 0 → z = +∞. Zamiany: brak / obie → |z*| = ∞ (liczy się), jedna → T* = 0,
#     z* = 0 (nie liczy się) → c ~ Bin(1 999, 1/2), p ≈ 0,5 (dwustronnie; jednostronnie liczyłaby tylko połowa).

_S1 = [(1, 2), (3, 0)]
_S2 = [(0, 1), (0, 1)]


def test_W_D15_test_b_statistic_hand_example():
    """W-D15 / A1 (kroki 1–4; W A1: „T, SE i z zgodne z rachunkiem bezpośrednim”): dwie warstwy → T = 1/4,
    SE = 1/2 (SE = √ΣV / K, warstwa z V = 0 liczy się w K), z = 1/2; jedna warstwa s1 → T = −1/2, SE = 1,
    z = −1/2. Odpowiedź Q1-52 (i)–(ii) (a): wejście {warstwa: [(a_i, b_i), …]} (całkowite sumy 3m, a = KG), wyjście
    m.in. "T", "SE", "z", "p", "delta_by_stratum", "n_by_stratum"."""
    from p3net.v006.stats import test_b
    out = test_b({"s1": _S1, "s2": _S2}, alpha=0.05, seed=1)
    assert close(out["T"], 0.25) and close(out["SE"], 0.5) and close(out["z"], 0.5)
    assert close(out["delta_by_stratum"]["s1"], -0.5) and close(out["delta_by_stratum"]["s2"], 1.0)
    assert dict(out["n_by_stratum"]) == {"s1": 2, "s2": 2}
    one = test_b({"s1": _S1}, alpha=0.05, seed=1)
    assert close(one["T"], -0.5) and close(one["SE"], 1.0) and close(one["z"], -0.5)


def test_W_D15_test_b_p_one_cases():
    """W-D15 / A1 (krok 5 i krok 7): SE = 0 i T = 0 → p = 1; T = 0 przy SE > 0 → z = 0, każde |z*| ≥ 0, więc
    c = 1 999 i p = (1 + 1 999) / 2 000 = 1."""
    from p3net.v006.stats import test_b
    assert test_b({"s": [(1, 1), (2, 2)]}, alpha=0.05, seed=1)["p"] == 1
    out = test_b({"s": [(1, 3), (3, 1)]}, alpha=0.05, seed=1)
    assert out["T"] == 0 and close(out["SE"], 1.0)
    assert out["p"] == 1


def test_W_D15_test_b_infinite_z_two_sided_and_p_grid():
    """W-D15 / A1 (kroki 4, 6, 7): T = 1, SE = 0 → z = +∞; połowa zamian daje |z*| = ∞ → p ≈ 0,5 (0,4 < p < 0,6;
    odchylenie Bin(1 999, ½)/2 000 ≈ 0,011). p = (1 + c)/2 000 z całkowitym c ∈ [0, 1 999]."""
    from p3net.v006.stats import test_b
    out = test_b({"s": [(0, 10), (0, 10)]}, alpha=0.05, seed=1)
    assert out["T"] == 1 and out["SE"] == 0 and out["z"] == float("inf")
    assert 0.4 < out["p"] < 0.6
    c = out["p"] * 2000 - 1
    assert abs(c - round(c)) < 1e-9 and 0 <= round(c) <= 1999


def test_W_D15_test_b_deterministic_at_seed():
    """W-D15 („determinizm przy seedzie”; A1 krok 6: strumień `default_rng([20261122, id kontrastu])`): to samo
    wejście i seed → identyczny wynik (także p z permutacji)."""
    from p3net.v006.stats import test_b
    data = {"s1": [(1, 2), (3, 0), (2, 5)], "s2": [(4, 1), (0, 2), (3, 3)]}
    assert test_b(data, alpha=0.05, seed=7) == test_b(data, alpha=0.05, seed=7)


def test_W_D15_test_b_no_result_when_stratum_below_two():
    """W-D15 / A1 krok 9 („n_k < 2: kontrast bez wyniku”); odpowiedź Q1-52 (iv) (b): którakolwiek warstwa z n_k < 2
    → `status = "no_result"`, T / SE / z / p = None (analiza się nie przerywa)."""
    from p3net.v006.stats import test_b
    out = test_b({"s1": [(1, 2)], "s2": _S2}, alpha=0.05, seed=1)
    assert out["status"] == "no_result"
    for key in ("T", "SE", "z", "p"):
        assert out[key] is None, key


def test_W_D15_test_b_only_two_sided_and_reject_is_p_le_alpha():
    """Odpowiedź Q1-52 (ii), (iv) (R2-D9: tylko dwustronnie): `two_sided=False` → `ValueError`; `reject` = p ≤ α
    (p = 1 → False przy α = 0,05 i przy α = 0,999; p = 1 ≤ 1 → True przy α = 1)."""
    from p3net.v006.stats import test_b
    with pytest.raises(ValueError):
        test_b({"s": _S1}, alpha=0.05, two_sided=False, seed=1)
    data = {"s": [(1, 3), (3, 1)]}                        # p = 1 (z = 0)
    assert test_b(data, alpha=0.05, seed=1)["reject"] is False
    assert test_b(data, alpha=0.999, seed=1)["reject"] is False
    assert test_b(data, alpha=1.0, seed=1)["reject"] is True


def test_W_D15_test_b_contrast_selects_stream():
    """W-D15 (§13.13, I1-14 (a): `test_b(..., seed, contrast: str | None = None)`; podany → `default_rng([seed,
    CONTRAST_IDS[contrast]])`, `None` → `default_rng([seed])`): na danych, gdzie permutacja ma znaczenie (z = +∞,
    c ~ Bin(1 999, ½), test `test_W_D15_test_b_infinite_z_two_sided_and_p_grid`), p zależy od strumienia.
    P(ten sam c przy dwóch niezależnych strumieniach) ≈ 1/√(π·1 999) ≈ 0,013 [MÓJ RACHUNEK, przybliżenie normalne
    Bin(1 999, ½)]; dlatego porównanie po seedach 1–5 („co najmniej jeden różny”, P(wszystkie równe) ≈ 4·10⁻¹⁰).
    Sprawdzane: `contrast="H1'"` ≠ `None`, `"H1'"` ≠ `"H2'"`, `"H2'"` ≠ `"TOST"`; T, SE, z nie zależą od
    strumienia; ten sam `contrast` i seed → ten sam wynik."""
    from p3net.v006.stats import test_b
    data = {"s": [(0, 10), (0, 10)]}

    def p(seed, contrast):
        return test_b(data, alpha=0.05, seed=seed, contrast=contrast)["p"]

    seeds = range(1, 6)
    assert any(p(s, "H1'") != p(s, None) for s in seeds)
    assert any(p(s, "H1'") != p(s, "H2'") for s in seeds)
    assert any(p(s, "H2'") != p(s, "TOST") for s in seeds)
    a = test_b(data, alpha=0.05, seed=3, contrast="H1'")
    assert a == test_b(data, alpha=0.05, seed=3, contrast="H1'")
    b = test_b(data, alpha=0.05, seed=3)
    assert (a["T"], a["SE"], a["z"]) == (b["T"], b["SE"], b["z"])


def test_W_D15_contrast_ids():
    """Odpowiedź Q1-52 (iii), §13.8: `CONTRAST_IDS = {"H1'": 1, "H2'": 2, "TOST": 3}` (id kontrastu w
    `default_rng([20261122, id])`)."""
    from p3net.v006.stats import CONTRAST_IDS
    assert dict(CONTRAST_IDS) == {"H1'": 1, "H2'": 2, "TOST": 3}


# ---------------------------------------------------------------------------
# W-D15 — TOST (rejestr TOST; aneks 2 §2.1)
# ---------------------------------------------------------------------------
# Werdykt bazowy (aneks 2 §2.1 p. 1): „equivalent”, gdy −m < lo i hi < m; „different”, gdy lo > 0 lub hi < 0;
# inaczej „inconclusive”. Etykieta tylko przy „equivalent” (p. 2): c_k = liczba par z identyczną miarą,
# B̄ = (1/K) Σ (1 − (c_k/n_k)²) w ułamkach dokładnych; B̄ < 0,147 → mechanically equivalent;
# 0,147 ≤ B̄ ≤ 0,2775 → equivalent, low information; B̄ > 0,2775 → equivalent.
#
# Konstrukcja warstwy (n = 60, wartości całkowite v_i = 10·i — Q1-52 (i): sumy 3m są całkowite): pary identyczne
# (v_i, v_i); pozostałe (v_i, v_i ± 1) na przemian. Dla i ≠ j sign(b_j − a_i) = sign(v_j − v_i) (odstęp ≥ 10 > 1), więc porównania krzyżowe znoszą się
# parami także w każdej próbie bootstrapu (te same indeksy dla obu ramion); zostają tylko S_ii = ±1 → |δ*| ≤
# Σ m_i² / 3 600, czyli bardzo blisko 0 → werdykt „equivalent” przy m = 0,147.
#   c_k = 51: B̄ = 1 − (51/60)² = 111/400 = 0,2775 dokładnie (w float 0,2775000000000001) → low information.
#   c_k = 56: B̄ = 1 − (56/60)² = 29/225 ≈ 0,129 → mechanically equivalent.
#   c_k = 40: B̄ = 1 − (40/60)² = 5/9 ≈ 0,556 → equivalent.
# „different”: 10 warstw [(0, 10), (0, 10)] → δ* ≡ 1, CI = [1, 1], lo > 0.
# „inconclusive”: 10 warstw [(0, 10), (10, 0)]: S_11 = +1, S_22 = −1, S_12 = S_21 = 0 → δ = 0; δ*_k ∈ {−1, 0, 1}
#   z p = ¼, ½, ¼ → T* ma odchylenie √(0,5/10) ≈ 0,22 → 90 % CI ≈ ±0,37 obejmuje 0 i wychodzi poza ±0,147.


def _stratum(n_identical, n=60):
    out = []
    sign = 1
    for i in range(n):
        if i < n_identical:
            out.append((10 * i, 10 * i))
        else:
            out.append((10 * i, 10 * i + sign))
            sign = -sign
    return out


def _strata(n_identical):
    return {f"k{k}": _stratum(n_identical) for k in range(10)}


@pytest.mark.parametrize("n_identical,label,b_bar", [
    (51, "equivalent, low information", Fraction(111, 400)),
    (56, "mechanically equivalent", Fraction(29, 225)),
    (40, "equivalent", Fraction(5, 9)),
])
def test_W_D15_tost_label_from_exact_b_bar(n_identical, label, b_bar):
    """W-D15 / TOST (W: „10 warstw z c = 51/60 daje »low information«, a z c = 56/60 »mechanically equivalent«”;
    etykieta wg B̄ w ułamkach dokładnych): werdykt „equivalent”, B̄ dokładnie jak w rachunku ręcznym, etykieta wg
    progów. Przy c = 51 test padnie, jeśli B̄ liczone jest we float (0,2775000000000001 > 0,2775). Odpowiedź
    Q1-53 (i) (a): `tost(runs_by_stratum, *, margin, n_boot, seed, histories_by_stratum=None)` → m.in. "verdict",
    "label", "B_bar"."""
    from p3net.v006.stats import tost
    out = tost(_strata(n_identical), seed=20261122)
    assert out["verdict"] == "equivalent"
    assert Fraction(out["B_bar"]) == b_bar
    assert out["label"] == label


def test_W_D15_tost_different_and_inconclusive_without_label():
    """W-D15 / TOST (werdykt bazowy aneksu 2 §2.1; W: „etykieta tylko przy »equivalent«”): δ ≡ 1 → „different”,
    zgodne ułożenie ±1 → „inconclusive”; w obu przypadkach brak etykiety."""
    from p3net.v006.stats import tost
    diff = tost({f"k{k}": [(0, 10), (0, 10)] for k in range(10)}, seed=20261122)
    assert diff["verdict"] == "different"
    assert diff.get("label") is None
    inc = tost({f"k{k}": [(0, 10), (10, 0)] for k in range(10)}, seed=20261122)
    assert inc["verdict"] == "inconclusive"
    assert inc.get("label") is None


def test_W_D15_tost_deterministic_at_seed():
    """W-D15 („determinizm przy seedzie”; TOST: bootstrap 4 000, seed jawny): to samo wejście i seed → ten sam
    wynik."""
    from p3net.v006.stats import tost
    data = _strata(51)
    assert tost(data, seed=20261122) == tost(data, seed=20261122)


def test_W_D15_tost_n_b_and_b_bar_mixed_strata():
    """W-D15 / TOST + M1 (odpowiedź Q1-53 (ii): B_k = 1 − s_k², s_k = c_k / n_k, N_B = #{k : B_k < 0,147}): 5 warstw z
    c = 56 (B_k = 29/225 < 0,147) i 5 z c = 40 (B_k = 5/9) → N_B = 5, B̄ = (29/225 + 125/225)/2 = 77/225 ≈ 0,342 >
    0,2775 → „equivalent”. Jednorodne: c = 56 → N_B = 10; c = 51 → N_B = 0 (B_k = 0,2775 ≥ 0,147)."""
    from p3net.v006.stats import tost
    mixed = {f"k{k}": _stratum(56 if k < 5 else 40) for k in range(10)}
    out = tost(mixed, seed=20261122)
    assert out["N_B"] == 5
    assert Fraction(out["B_bar"]) == Fraction(77, 225)
    assert out["verdict"] == "equivalent" and out["label"] == "equivalent"
    assert tost(_strata(56), seed=20261122)["N_B"] == 10
    assert tost(_strata(51), seed=20261122)["N_B"] == 0


def _histories(n_identical_hist, n=60):
    """Historie (KG, V0) per seed: identyczne dla pierwszych `n_identical_hist` seedów (≤ par z identyczną miarą)."""
    return [(f"h{i}", f"h{i}") if i < n_identical_hist else (f"kg{i}", f"v0{i}") for i in range(n)]


def test_W_D15_tost_per_stratum_h_s_b():
    """W-D15 / TOST (odpowiedź Q1-53 (ii): h_k = odsetek seedów z identyczną historią KG i V0, s_k = c_k / n_k,
    B_k = 1 − s_k²; aneks 1 tabela raportu; Q1-58 (i) (a), (ii) (a) + `c_k`, `n_k`, §13.9:
    `histories_by_stratum = {warstwa: [(hist_KG, hist_V0), …]}` w kolejności `runs_by_stratum`, `per_stratum =
    {warstwa: {"h_k", "s_k", "B_k", "delta_k", "c_k", "n_k"}}`). Warstwa: 51 par z identyczną miarą, z nich 30 z
    identyczną historią → h_k = 1/2, s_k = 17/20, B_k = 111/400, c_k = 51, n_k = 60; h_k ≤ s_k i |δ̂_k| ≤ B_k
    (W TOST). Bez historii → h_k = None."""
    from p3net.v006.stats import tost
    hist = {f"k{k}": _histories(30) for k in range(10)}
    out = tost(_strata(51), seed=20261122, histories_by_stratum=hist)
    assert set(out["per_stratum"]) == {f"k{k}" for k in range(10)}
    for k in range(10):
        row = out["per_stratum"][f"k{k}"]
        assert {"h_k", "s_k", "B_k", "delta_k", "c_k", "n_k"} <= set(row)
        assert Fraction(row["h_k"]) == Fraction(1, 2)
        assert Fraction(row["s_k"]) == Fraction(17, 20)
        assert Fraction(row["B_k"]) == Fraction(111, 400)
        assert row["c_k"] == 51 and row["n_k"] == 60
        assert row["h_k"] <= row["s_k"]
        assert abs(row["delta_k"]) <= row["B_k"]
    bare = tost(_strata(51), seed=20261122)
    assert all(bare["per_stratum"][f"k{k}"]["h_k"] is None for k in range(10))


def _continuous_strata():
    """10 warstw × 30 par, sumy całkowite 0–300 z `random.Random(20261128)` (liczby wymyślone, seed rozwojowy testu):
    pary o różnych sumach, więc T* ma rozkład prawie ciągły."""
    import random
    r = random.Random(20261128)
    return {f"k{k}": [(r.randint(0, 300), r.randint(0, 300)) for _ in range(30)] for k in range(10)}


def test_W_D15_tost_default_seed_is_tost_seed_v006():
    """W-D15 (Q1-58 (iii), §13.9: `seed: int = TOST_SEED_V006`; rejestr G1: `TOST_SEED_V006 = 20261122`
    [`g1/v006-g1-decisions.md:571`]; §13.13, I1-16: poprawka danych): wywołanie bez `seed` = wywołanie z
    `seed=20261122`; seedy 1, 2, 3 dają każdy inny `"ci"` (strumień `default_rng([seed, CONTRAST_IDS["TOST"]])`).

    Dane: poprzednie warstwy [(0, 10), (10, 0)] dawały δ*_k ∈ {−1, 0, 1}, więc kwantyle T* prawie nie zależały od
    seeda (I1-16 [MÓJ RACHUNEK implementującego]: 195 / 200 seedów → ten sam `"ci"`). Teraz `_continuous_strata`.
    [MÓJ RACHUNEK, bootstrap referencyjny z losowaniem par w warstwie, 4 000 prób, kwantyle 5 % / 95 %,
    `default_rng([seed, 3])`; skrypt `_v006_s1_i1_16_reference.py` w tym katalogu, ~2,5 min, nie jest testem]: 2 954 różne wartości T* na 4 000 prób;
    przy 60 parach na warstwę 3 483 / 4 000 i 0 z 40 seedów (1–40) z tym samym CI co 20261122; przy 30 parach 0 z 10.
    Krok siatki T* = 1/9 000, odchylenie estymatora kwantyla rzędu 10⁻² → P(ten sam koniec przedziału) ≲ 10⁻²
    na koniec, oba końce naraz rzędu 10⁻⁴ na seed [SZACUNEK]; dla trzech seedów łącznie < 10⁻³."""
    from p3net.v006.stats import tost
    data = _continuous_strata()
    ref = tost(data, seed=20261122)
    assert tost(data) == ref
    for s in (1, 2, 3):
        assert tost(data, seed=s)["ci"] != ref["ci"], s


# ---------------------------------------------------------------------------
# W-D15 — klasa mocy EX4 (rejestr EX4)
# ---------------------------------------------------------------------------
# Moc(q) = Φ((T_q − 1,282·SE_p) / SE_d − 1,96), SE_p = √(ΣV)/2, SE_d = √(średnia V · (n_pilot / 60) / 10);
# n_pilot = n_EX4 = 15 (R5-A, rejestr EX4 po poprawce).
# V = (0,1; 0,1): SE_p = √0,2 / 2 ≈ 0,22361 (1,282·SE_p ≈ 0,28666).
#   n_pilot = 15: SE_d = √(0,1 · 0,25 / 10) = 0,05.
#     T = 0,45: (0,45 − 0,28666)/0,05 − 1,96 ≈ 1,3067 → Moc ≈ 0,9043 ≥ 0,8.
#     T = 0,40: (0,40 − 0,28666)/0,05 − 1,96 ≈ 0,3067 → Moc ≈ 0,6205 < 0,8.
#   n_pilot = 30 (dawny wzór): SE_d = √0,005 ≈ 0,070711; T = 0,45 → Moc ≈ 0,6368 < 0,8 — ten sam wynik T
#     zmienia klasę, więc test wykrywa wzór bez n_pilot / ze stałym 30.
# „moc ≥ 0,8” tylko gdy oba q mają Moc ≥ 0,8; SE_d = 0 i s nieokreślone → „< 0,8”.

_OK, _LOW = EX4_POWER_OK, EX4_POWER_LOW     # słownik ex4_class z odpowiedzi Q1-10


def _q(T, V=(0.1, 0.1), s=0.3):
    return {"T": T, "V": V, "s": s}


def test_W_D15_power_class_hand_example_both_q_required():
    """W-D15 / EX4 („Wynik »moc ≥ 0,8«, gdy Moc(q) ≥ 0,8 dla obu q”; R5-A: n_pilot = 15): T = 0,45 przy obu q →
    Moc ≈ 0,904 → ok; jedno q z T = 0,40 (Moc ≈ 0,620) → low. Odpowiedź Q1-54 + R5-A:
    `power_class({q: {"T", "V", "s"}}, *, n_pilot)`."""
    from p3net.v006.stats import power_class
    assert power_class({10: _q(0.45), 30: _q(0.45)}, n_pilot=15) == _OK
    assert power_class({10: _q(0.45), 30: _q(0.40)}, n_pilot=15) == _LOW
    assert power_class({10: _q(0.40), 30: _q(0.45)}, n_pilot=15) == _LOW


def test_W_D15_power_class_uses_n_pilot():
    """R5-A (W: „power_class z jawnym n pilotażu”): te same T = 0,45 i V dają ok przy n_pilot = 15 (Moc ≈ 0,904), a
    low przy n_pilot = 30 (Moc ≈ 0,637)."""
    from p3net.v006.stats import power_class
    data = {10: _q(0.45), 30: _q(0.45)}
    assert power_class(data, n_pilot=15) == _OK
    assert power_class(data, n_pilot=30) == _LOW


def test_W_D15_power_class_degenerate_cases_low():
    """W-D15 / EX4 (W: „s nieokreślone i SE_d = 0 dają »< 0,8«”): V = (0, 0) → SE_d = 0 → low, nawet przy T = 1;
    s = None przy jednym q → low."""
    from p3net.v006.stats import power_class
    assert power_class({10: _q(1.0, V=(0.0, 0.0)), 30: _q(0.45)}, n_pilot=15) == _LOW
    assert power_class({10: _q(0.45, s=None), 30: _q(0.45)}, n_pilot=15) == _LOW


# ---------------------------------------------------------------------------
# W-D15 — Y (R2-D10 po decyzji autora 2026-11-28; odpowiedź Q1-55)
# ---------------------------------------------------------------------------
# Reguła: k = 0…100; model A: m′_j = (100 − k)/100 · m_j dla każdego j (także 101); model B: tak samo tylko dla
# m_j ≤ 100, m_j = 101 bez zmian; ułamki dokładne, bez zaokrąglenia. δ(k) = średnia po warstwach δ_k = C / n_k²
# (A1 kroki 1–2), a = suma przekształcona, b = suma oryginalna, S_ij = sign(b_j − a_i). Y = najmniejsze k z δ ≥ m.
#
# Warstwa u: run1 = (10, 101, 101) (suma 212), run2 = (101, 101, 101) (suma 303).
#   A: a = (212·(1−r), 303·(1−r)), b = (212, 303). Dla k ≥ 1: S_11 = +1, S_12 = +1, S_22 = +1;
#      S_21 = sign(212 − 303·(1−r)) = −1 dla k ≤ 30 (303·0,70 = 212,1 > 212), +1 dla k ≥ 31 (303·0,69 = 209,07).
#      δ_u = 2/4 = 1/2 dla 1 ≤ k ≤ 30, 4/4 = 1 dla k ≥ 31; δ_u(0) = (0 + 1 − 1 + 0)/4 = 0.
#   B: run1 → (10·(1−r), 101, 101), suma 212 − 10r; run2 bez zmian (303). Dla k ≥ 1: S_11 = +1, S_12 = +1,
#      S_21 = sign(212 − 303) = −1, S_22 = 0 → δ_u = 1/4.
# Warstwa w: dwa runy (101, 101, 101): A: wszystkie S_ij = sign(303 − 303(1−r)) = +1 dla k ≥ 1 → δ_w = 1;
#   B: bez zmian → δ_w = 0.
# Średnia: A: δ(0) = 0, δ(1…30) = 3/4, δ(31…100) = 1; B: δ(0) = 0, δ(1…100) = 1/8.
# m = 0,147: Y_A = 1, Y_B = None (1/8 < 0,147). m = 4/5: Y_A = 31. m = 3/4 (porównanie dokładne): Y_A = 1.

_U = [(10, 101, 101), (101, 101, 101)]
_W = [(101, 101, 101), (101, 101, 101)]


def test_W_D15_y_pilot_hand_example_both_models():
    """W-D15 / R2-D10 (reguła przekształcenia z decyzji autora 2026-11-28; odpowiedź Q1-55): ręczny przykład z dwiema
    warstwami — δ_A i δ_B dokładnie jak w rachunku nad testem; Y_A = 1, Y_B = None („nieokreślone”) przy m = 0,147.
    Test padnie przy zaokrąglaniu przekształconych wartości, przy B skracającym 101 i przy δ liczonym bez S_ii."""
    from p3net.v006.stats import y_pilot
    out = y_pilot({"u": _U, "w": _W})
    dA, dB = out["delta_by_r"]["A"], out["delta_by_r"]["B"]
    assert set(dA) == set(dB) == set(range(101))
    assert dA[0] == 0 and dB[0] == 0
    assert all(Fraction(dA[k]) == Fraction(3, 4) for k in range(1, 31))
    assert all(Fraction(dA[k]) == 1 for k in range(31, 101))
    assert all(Fraction(dB[k]) == Fraction(1, 8) for k in range(1, 101))
    assert out["Y_A"] == 1
    assert out["Y_B"] is None


def test_W_D15_y_pilot_margin_exact_comparison():
    """R2-D10 („Y_model = najmniejsze k z δ ≥ margin, porównanie dokładne”): m = 4/5 → Y_A = 31; m = 3/4 → Y_A = 1
    (δ = 3/4 ≥ 3/4, równość się liczy); Y_B = None w obu."""
    from p3net.v006.stats import y_pilot
    out = y_pilot({"u": _U, "w": _W}, margin=Fraction(4, 5))
    assert out["Y_A"] == 31 and out["Y_B"] is None
    out = y_pilot({"u": _U, "w": _W}, margin=Fraction(3, 4))
    assert out["Y_A"] == 1 and out["Y_B"] is None


def test_W_D15_y_pilot_delta_zero_at_r0_and_nondecreasing():
    """W R2-D10 („oba modele zwracają δ = 0 przy r = 0 i δ niemalejące z r”) na danych pseudolosowych: 2 warstwy po
    15 runów (R5-A), budżety do celów z {1, …, 101} (z brakami 101); deterministycznie (dwa wywołania = to samo)."""
    import random
    from p3net.v006.stats import y_pilot
    rng = random.Random(20261128)
    data = {s: [tuple(rng.choice([rng.randint(1, 100), 101]) for _ in range(3)) for _ in range(15)]
            for s in ("NB201/cifar100", "NB201/ImageNet16-120")}
    out = y_pilot(data)
    for model in ("A", "B"):
        d = [Fraction(out["delta_by_r"][model][k]) for k in range(101)]
        assert d[0] == 0, model
        assert d == sorted(d), model
    assert y_pilot(data) == out



# ---------------------------------------------------------------------------
# R8-A — wejście testu (B) i TOST: tylko liczby całkowite (§13.16, runda 23)
# ---------------------------------------------------------------------------
# Regresja z R8-A (`g1/v006-g1-decisions.md:664`): miara = średnia trzech budżetów (ułamki); obcięcie do int64
# odwracało znak δ (+0,111 bez obcięcia → −0,111 po obcięciu [MÓJ RACHUNEK autora kart]). Po R8-A do `test_b` / `tost`
# idzie suma trzech budżetów (całkowita); niecałkowita wartość → `ValueError`, bez obcinania.

_R8A_PAIRS = [(100.4, 100.6), (117.33, 117.67), (120.67, 119.33)] * 3


def _bad_at(value, index=4, n=6):
    pairs = [(3 * i, 3 * i + 1) for i in range(n)]
    pairs[index] = (value, pairs[index][1])
    return pairs


@pytest.mark.parametrize("fn", ["test_b", "tost"])
def test_R8_A_regression_fractional_means_raise(fn):
    """R8-A / §13.16 (przykład regresji z rejestru: pary (100,4; 100,6), (117,33; 117,67), (120,67; 119,33) × 3 —
    dawniej po cichu obcinane do int64): `ValueError`, nie wynik. TOST: te same pary w 10 warstwach."""
    from p3net.v006 import stats
    data = {"s": _R8A_PAIRS} if fn == "test_b" else {f"k{k}": list(_R8A_PAIRS) for k in range(10)}
    kw = {"alpha": 0.05, "seed": 1} if fn == "test_b" else {"seed": 20261122}
    with pytest.raises(ValueError):
        getattr(stats, fn)(data, **kw)


@pytest.mark.parametrize("fn", ["test_b", "tost"])
@pytest.mark.parametrize("value", [117.33, 351.5, 0.1, -2.25])
def test_R8_A_non_integer_value_raises_with_stratum_name(fn, value):
    """§13.16: wartość niecałkowita w parze → `ValueError` z nazwą warstwy i indeksem pary od 0 w kolejności wejścia
    (Q1-66, §13.16: np. `stratum 'k3', pair 5: non-integer value 117.33`). Zła wartość na pozycji 4 (piąta para) →
    komunikat zawiera nazwę warstwy i „pair 4”, nie „pair 5”. Pozostałe warstwy całkowite."""
    from p3net.v006 import stats
    data = {f"k{k}": [(3 * i, 3 * i + 1) for i in range(6)] for k in range(9)}
    data["warstwa_zla"] = _bad_at(value)
    kw = {"alpha": 0.05, "seed": 1} if fn == "test_b" else {"seed": 20261122}
    with pytest.raises(ValueError, match="warstwa_zla") as exc:
        getattr(stats, fn)(data, **kw)
    msg = str(exc.value)
    assert re.search(r"\bpair 4\b", msg), msg
    assert not re.search(r"\bpair 5\b", msg), msg


def test_R8_A_test_b_integral_floats_equal_int_input():
    """§13.16: `float` o wartości całkowitej (np. 351.0) przyjęty; wynik = wynik dla tych samych liczb jako `int`
    (ten sam seed, także p z permutacji). Dane z sumami do 351 (= 3 × 117, brak celu przy h = 350 → 351)."""
    from p3net.v006.stats import test_b
    ints = {"s1": [(351, 300), (120, 351), (51, 60), (300, 299)], "s2": [(3, 9), (351, 351), (90, 30)]}
    floats = {k: [(float(a), float(b)) for a, b in v] for k, v in ints.items()}
    assert test_b(floats, alpha=0.05, seed=7) == test_b(ints, alpha=0.05, seed=7)
    assert test_b(floats, alpha=0.05, seed=7, contrast="H1'") == test_b(ints, alpha=0.05, seed=7, contrast="H1'")


def test_R8_A_tost_integral_floats_equal_int_input():
    """§13.16 (jak wyżej, TOST): warstwy `_strata(51)` (wartości 10·i, 10·i ± 1) jako `float` → wynik równy wejściu
    `int`, w tym werdykt, etykieta, B̄, CI i `per_stratum`."""
    from p3net.v006.stats import tost
    ints = _strata(51)
    floats = {k: [(float(a), float(b)) for a, b in v] for k, v in ints.items()}
    assert tost(floats, seed=20261122) == tost(ints, seed=20261122)


# ---------------------------------------------------------------------------
# §13.16 — main_measure_sum (suma trzech budżetów do celu)
# ---------------------------------------------------------------------------

def test_R8_A_main_measure_sum_horizon_350_and_100():
    """§13.16: `main_measure_sum(traces, targets, *, horizon=HORIZON) -> int` = suma tych samych trzech budżetów co
    `main_measure`; `main_measure = main_measure_sum / 3`; brak celu = h + 1. Przykłady jak w testach W-D16:
    h = 350, cele HV 50 / 120 / 400 → 50 + 120 + 351 = 521; h = 100, cele 10 / 80 / 150 → 10 + 80 + 101 = 191;
    wszystkie cele nieosiągalne → 3·(h + 1) = 1 053 i 303. Wynik typu `int` (nie float, nie bool)."""
    from p3net.v006.measures import main_measure_sum
    trace = {"hv": [float(i + 1) for i in range(350)]}
    cases = [
        ({100: {"hv": 50.0}, 200: {"hv": 120.0}, 350: {"hv": 400.0}}, {}, 521),
        ({100: {"hv": 50.0}, 200: {"hv": 120.0}, 350: {"hv": 400.0}}, {"horizon": 350}, 521),
        ({50: {"hv": 10.0}, 75: {"hv": 80.0}, 100: {"hv": 150.0}}, {"horizon": 100}, 191),
        ({100: {"hv": 999.0}, 200: {"hv": 999.0}, 350: {"hv": 999.0}}, {}, 1053),
        ({50: {"hv": 999.0}, 75: {"hv": 999.0}, 100: {"hv": 999.0}}, {"horizon": 100}, 303),
    ]
    for targets, kw, expected in cases:
        got = main_measure_sum(trace, targets, **kw)
        assert type(got) is int, (kw, type(got))
        assert got == expected, (kw, got)
        assert main_measure(trace, targets, **kw) == pytest.approx(got / 3, abs=1e-12)


def test_R8_A_main_measure_sum_igd_lower_is_better():
    """§13.16 (te same trzy budżety co `main_measure`, także dla IGD+ — mniej = lepiej): IGD+ = 350 − i (i = 0…349),
    cele @100 / @200 / @350 = 300, 160, −1 → pierwsze ewaluacje ze śladem ≤ cel: 51, 191, brak (351) → 593;
    `main_measure` = 593 / 3."""
    from p3net.v006.measures import main_measure_sum
    trace = {"igd+": [350.0 - i for i in range(350)]}
    targets = {100: {"igd+": 300.0}, 200: {"igd+": 160.0}, 350: {"igd+": -1.0}}
    assert main_measure_sum(trace, targets) == 593
    assert main_measure(trace, targets) == pytest.approx(593 / 3, abs=1e-12)
