"""Testy poziomu 1 — `p3net.v006.measures` i `p3net.v006.analysis` (interfejs §7; karta grafu
D-G12–D-G16, §6, §9).

Własności: W-G13, W-G15, W-G16, W-G17. Sztuczne przebiegi wskaźników (HV rosnące, IGD+ malejące)
o policzonej ręcznie odpowiedzi.
Autor: niezależny autor testów (sesja 1), bez wglądu w implementację.
"""

from __future__ import annotations

import inspect

import pytest

from _v006_s1_support import (
    EX4_POWER_LOW,
    EX4_POWER_OK,
    H1_KG_FASTER,
    H1_NOT_REJECTED,
    H1_V0_FASTER,
    H2_KG_FASTER,
    H2_NOT_REJECTED,
    H2_RANDOM_FASTER,
    iter_keys,
    looks_like_p_value_key,
)
from p3net.v006.analysis import (
    SOURCE_ONLY_GUARD,
    filter_validation,
    h2_mode,
    h2_report,
    interpretation_sentence,
    leave_one_source_out,
)
from p3net.v006.graph import DomainGraph
from p3net.v006.measures import (
    HORIZON,
    MISSING,
    budget_to_target,
    budget_to_target_any,
    main_measure,
    prefix_values,
)


# ---------------------------------------------------------------------------
# W-G13 — miara D-G12
# ---------------------------------------------------------------------------

def test_W_G13_horizon_and_missing_constants():
    """W-G13 / D-G12: horyzont 350, brak celu = 351."""
    assert HORIZON == 350
    assert MISSING == 351


def test_W_G13_budget_to_target_first_hit_one_based():
    """W-G13 (D-G12): budżet do celu = numer (od 1) pierwszej ewaluacji, przy której wskaźnik osiąga
    cel; „osiąga” = HV ≥ cel / IGD+ ≤ cel (równość się liczy)."""
    hv = [0.1, 0.2, 0.5, 0.5, 0.7]
    assert budget_to_target(hv, 0.5, higher_is_better=True) == 3
    assert budget_to_target(hv, 0.1, higher_is_better=True) == 1
    assert budget_to_target(hv, 0.65, higher_is_better=True) == 5
    igd = [3.0, 2.5, 2.0, 2.0, 1.0]
    assert budget_to_target(igd, 2.0, higher_is_better=False) == 3
    assert budget_to_target(igd, 3.0, higher_is_better=False) == 1
    assert budget_to_target(igd, 1.5, higher_is_better=False) == 5


def test_W_G13_budget_to_target_missing_is_351():
    """W-G13: brak celu w historii = 351 (MISSING), także dla pełnego przebiegu 350 ewaluacji."""
    hv = [i / 1000 for i in range(350)]
    assert budget_to_target(hv, 0.5, higher_is_better=True) == MISSING
    igd = [1.0] * 350
    assert budget_to_target(igd, 0.99, higher_is_better=False) == MISSING
    assert budget_to_target(hv, hv[-1], higher_is_better=True) == 350


def test_W_G13_direction_matters():
    """W-G13: kierunek wskaźnika — ten sam przebieg i cel dają różny wynik dla HV i IGD+."""
    trace = [5.0, 4.0, 3.0, 2.0]
    assert budget_to_target(trace, 3.0, higher_is_better=False) == 3
    assert budget_to_target(trace, 3.0, higher_is_better=True) == 1
    assert budget_to_target(trace, 6.0, higher_is_better=True) == MISSING


def test_W_G13_hit_after_horizon_counts_as_missing():
    """W-G13 (horyzont 350; odpowiedź Q1-08): przebieg dłuższy niż horyzont jest dozwolony, liczy się
    pierwsze 350 ewaluacji; osiągnięcie celu dopiero później = 351."""
    hv = [0.0] * 360 + [1.0] * 40
    assert budget_to_target(hv, 1.0, higher_is_better=True) == MISSING
    hv2 = [0.0] * 349 + [1.0] * 51
    assert budget_to_target(hv2, 1.0, higher_is_better=True) == 350


def test_W_G13_main_measure_mean_of_three_budgets_hv():
    """W-G13 / D-G12 (I-S4): miara główna = średnia trzech budżetów do celu przy celach @100 / @200 /
    @350; tylko HV. Przebieg HV = 1, 2, …, 350; cele 50, 120, 400 → 50, 120, 351 → 521/3."""
    trace = [float(i + 1) for i in range(350)]
    got = main_measure({"hv": trace}, {100: {"hv": 50.0}, 200: {"hv": 120.0}, 350: {"hv": 400.0}})
    assert got == pytest.approx(521 / 3, abs=1e-12)


def test_W_G13a_main_measure_any_indicator():
    """W-G13a / D-G12a (I-S4): cel osiągnięty przy HV ≥ cel_HV albo IGD+ ≤ cel_IGD+ (którykolwiek).
    HV = 1…350, IGD+ = 350 − i. Cele: @100 (HV 50, IGD+ 300) → min(50, 51) = 50;
    @200 (HV 300, IGD+ 100) → min(300, 251) = 251; @350 (HV 400, IGD+ −1) → 351.
    Miara = (50 + 251 + 351)/3. Bez IGD+ w przebiegu: (50 + 300 + 351)/3."""
    hv = [float(i + 1) for i in range(350)]
    igd = [350.0 - i for i in range(350)]
    targets = {100: {"hv": 50.0, "igd+": 300.0}, 200: {"hv": 300.0, "igd+": 100.0}, 350: {"hv": 400.0, "igd+": -1.0}}
    assert main_measure({"hv": hv, "igd+": igd}, targets) == pytest.approx((50 + 251 + 351) / 3, abs=1e-12)
    hv_only = {100: {"hv": 50.0}, 200: {"hv": 300.0}, 350: {"hv": 400.0}}
    assert main_measure({"hv": hv}, hv_only) == pytest.approx((50 + 300 + 351) / 3, abs=1e-12)


def test_W_G13a_budget_to_target_any_min_of_first_hits():
    """W-G13a: budżet do celu = min(pierwsza ewaluacja z HV ≥ cel_HV, pierwsza z IGD+ ≤ cel_IGD+);
    brak obu → 351; równość się liczy."""
    hv = [0.1, 0.2, 0.3, 0.9, 0.9]
    igd = [5.0, 4.0, 1.0, 1.0, 0.5]
    tr = {"hv": hv, "igd+": igd}
    assert budget_to_target_any(tr, {"hv": 0.9, "igd+": 1.0}) == 3      # IGD+ wcześniej
    assert budget_to_target_any(tr, {"hv": 0.2, "igd+": 1.0}) == 2      # HV wcześniej
    assert budget_to_target_any(tr, {"hv": 2.0, "igd+": 0.5}) == 5      # tylko IGD+
    assert budget_to_target_any(tr, {"hv": 2.0, "igd+": 0.1}) == MISSING
    assert budget_to_target_any({"hv": hv}, {"hv": 0.3}) == 3


def test_W_G13a_main_measure_budget_keys_exact():
    """I-S4 (odpowiedź Q1-09): klucze budżetów celów dokładnie {100, 200, 350}; inne → ValueError."""
    hv = [float(i + 1) for i in range(350)]
    with pytest.raises(ValueError):
        main_measure({"hv": hv}, {50: {"hv": 1.0}, 100: {"hv": 2.0}, 200: {"hv": 3.0}})
    with pytest.raises(ValueError):
        main_measure({"hv": hv}, {100: {"hv": 1.0}, 200: {"hv": 2.0}})


def test_W_G13_prefix_values_from_b350_run():
    """W-G13 (A8-I W: „cele @50–@100 z runów b = 350 są równe celom z runów b = 100”; G1-V3:
    historia przy b = prefiks historii przy 350): wartość @b = wskaźnik po b-tej ewaluacji
    (trace[b − 1]); prefiks z runu 350 = wartości z runu skróconego do 100 ewaluacji."""
    trace = [float((i * 7919) % 1000) / 10 for i in range(350)]
    got = prefix_values(trace)
    assert set(got) == {50, 75, 100}
    assert got == {50: trace[49], 75: trace[74], 100: trace[99]}
    assert prefix_values(trace[:100]) == got
    assert prefix_values(trace, budgets=(50, 100, 200)) == {50: trace[49], 100: trace[99], 200: trace[199]}


# ---------------------------------------------------------------------------
# W-G15 — H2′ potwierdzająco tylko po odrzuceniu H1′ na korzyść KG
# ---------------------------------------------------------------------------

def test_W_G15_h2_mode_truth_table():
    """W-G15 (D-G14, procedura sekwencyjna): H2′ potwierdzająco ⇔ H1′ odrzucona i kierunek na
    korzyść KG; każdy inny układ → opisowo."""
    assert h2_mode(True, True) == "confirmatory"
    assert h2_mode(True, False) == "descriptive"
    assert h2_mode(False, True) == "descriptive"
    assert h2_mode(False, False) == "descriptive"


# ---------------------------------------------------------------------------
# W-G16 — zdanie interpretacji wyłącznie z H1′, H2′, EX4
# ---------------------------------------------------------------------------

_ROWS = {
    (H1_KG_FASTER, H2_KG_FASTER):
        "Przeniesiona struktura zależności zmniejsza budżet do celu względem V0, a efekt zależy od treści "
        "grafu, nie tylko od jego gęstości.",
    (H1_KG_FASTER, H2_NOT_REJECTED):
        "KG jest szybszy od V0; nie wykazano, że decyduje treść grafu — efekt może pochodzić z samej "
        "obecności krawędzi lub z wyłączenia reguły „VIG pusty”.",
    (H1_KG_FASTER, H2_RANDOM_FASTER):
        "KG jest szybszy od V0, ale graf losowy o tej samej gęstości jest szybszy od KG: korzyść nie "
        "wynika z treści przeniesionej struktury.",
    (H1_NOT_REJECTED, None):
        "Nie wykazano różnicy między KG a V0 przy horyzoncie 350. Brak istotności nie oznacza "
        "równoważności; o równoważności przy horyzoncie 100 mówi osobno TOST.",
    (H1_V0_FASTER, None):
        "Przeniesiona struktura zależności spowalnia P3-eLyMPuS względem V0 na badanych przestrzeniach.",
}


def test_W_G16_signature_has_exactly_three_inputs():
    """W-G16 („wyłącznie z werdyktów H1′, H2′ i klasy EX4”): funkcja ma dokładnie trzy parametry
    (h1_verdict, h2_verdict, ex4_class) i nie przyjmuje innych danych (brak *args / **kwargs)."""
    params = inspect.signature(interpretation_sentence).parameters
    assert list(params) == ["h1_verdict", "h2_verdict", "ex4_class"]
    assert all(p.kind not in (p.VAR_POSITIONAL, p.VAR_KEYWORD) for p in params.values())


_ROW_KEYS = dict(zip(_ROWS, ["row1", "row2", "row3", "row4", "row5"]))


@pytest.mark.parametrize("key", list(_ROWS))
def test_W_G16_sentence_from_table_section_9(key):
    """W-G16 (karta §9; I-S5, odpowiedź Q1-10): przy EX4 „power_ok” wynik = (klucz wiersza §9, zdanie
    polskie dosłownie z karty)."""
    h1, h2 = key
    assert interpretation_sentence(h1, h2, EX4_POWER_OK) == (_ROW_KEYS[key], _ROWS[key])


@pytest.mark.parametrize("key", list(_ROWS))
def test_W_G16_low_power_prefix_and_suffix(key):
    """W-G16 (karta §9, EX4 „moc < 0,8”; odpowiedź Q1-10 (c)): tekst = „Eksploracyjnie: ” + zdanie
    wiersza + „ Nie wykazano mocy 0,8.”; klucz wiersza bez zmian."""
    h1, h2 = key
    row, text = interpretation_sentence(h1, h2, EX4_POWER_LOW)
    assert row == _ROW_KEYS[key]
    assert text == "Eksploracyjnie: " + _ROWS[key] + " Nie wykazano mocy 0,8."


def test_W_G16_deterministic_and_distinct_rows():
    """W-G16: wynik jest funkcją tylko trzech wejść — powtórne wywołanie daje to samo; pięć wierszy
    tabeli daje pięć różnych kluczy i zdań."""
    outs = []
    for (h1, h2) in _ROWS:
        a = interpretation_sentence(h1, h2, EX4_POWER_OK)
        assert a == interpretation_sentence(h1, h2, EX4_POWER_OK)
        outs.append(a)
    assert len({o[0] for o in outs}) == 5 and len({o[1] for o in outs}) == 5


@pytest.mark.parametrize("h2", [H2_KG_FASTER, H2_NOT_REJECTED, H2_RANDOM_FASTER])
def test_W_G16_h1_not_rejected_with_h2_raises(h2):
    """W-G16 / W-G15 (odpowiedź Q1-10 (d)): H1′ nieodrzucona i h2_verdict ≠ None → ValueError (H2′ nie
    jest testowana)."""
    with pytest.raises(ValueError):
        interpretation_sentence(H1_NOT_REJECTED, h2, EX4_POWER_OK)


@pytest.mark.parametrize("h1,h2,ex4", [
    (H1_V0_FASTER, H2_KG_FASTER, EX4_POWER_OK),     # H2′ nie testowana przy V0 szybszym (§9 w. 5)
    (H1_KG_FASTER, None, EX4_POWER_OK),             # H2′ musi mieć werdykt po odrzuceniu H1′ na korzyść KG
    ("unknown", None, EX4_POWER_OK),
    (H1_KG_FASTER, H2_KG_FASTER, "unknown"),
])
def test_W_G16_other_inconsistent_inputs_raise(h1, h2, ex4):
    """I-S5 („niespójne wejście → ValueError”). Odpowiedź Q1-31 (a): niespójne są też V0 szybszy z
    h2 ≠ None, KG szybszy z h2 = None i wartości spoza słownika Q1-10."""
    with pytest.raises(ValueError):
        interpretation_sentence(h1, h2, ex4)


# ---------------------------------------------------------------------------
# W-G17 — walidacje D-G15 / D-G16 tylko na źródłach, bez p-value
# ---------------------------------------------------------------------------

def _g(e1, e2):
    return DomainGraph(edges_f1=frozenset(e1), edges_f2=frozenset(e2))


# Q1-11 (odpowiedź: formaty potwierdzone, I-S6): wejścia `DomainGraph`; wyjście `filter_validation`:
# {"f1": {"with_b": {...}, "without_b": {...}}, "f2": ...} z kluczami "jaccard", "false", "missing".
_REF = _g({(0, 1), (0, 2), (1, 2), (3, 4)}, {(0, 1)})
_WITH_B = _g({(0, 1), (0, 2), (1, 2)}, {(0, 1)})          # f1: 1 brakująca, 0 fałszywych
_WITHOUT_B = _g({(0, 1), (0, 2), (2, 5), (4, 5)}, {(0, 1), (1, 3)})   # f1: 2 fałszywe, 2 brakujące


def test_W_G17_filter_validation_values_and_no_p_value():
    """W-G17 / D-G15 (G2-D2a po b-1): Jaccard i liczby krawędzi fałszywych i brakujących względem
    wzorca, per cel, dla grafu z filtrem B i bez; opisowo, bez p-value.
    f1 z B: |∩| = 3, |∪| = 4 → J = 3/4, fałszywe 0, brakujące 1;
    f1 bez B: |∩| = 2, |∪| = 6 → J = 1/3, fałszywe 2, brakujące 2;
    f2 z B: J = 1; f2 bez B: J = 1/2, fałszywe 1, brakujące 0."""
    out = filter_validation(_WITH_B, _WITHOUT_B, _REF)
    assert not any(looks_like_p_value_key(k) for k in iter_keys(out))
    f1, f2 = out["f1"], out["f2"]
    assert f1["with_b"]["jaccard"] == pytest.approx(3 / 4)
    assert f1["with_b"]["false"] == 0 and f1["with_b"]["missing"] == 1
    assert f1["without_b"]["jaccard"] == pytest.approx(1 / 3)
    assert f1["without_b"]["false"] == 2 and f1["without_b"]["missing"] == 2
    assert f2["with_b"]["jaccard"] == pytest.approx(1.0)
    assert f2["without_b"]["jaccard"] == pytest.approx(1 / 2)
    assert f2["without_b"]["false"] == 1 and f2["without_b"]["missing"] == 0


_NB201_TARGET = "NB201/cifar10-valid"


def test_W_G17_leave_one_source_out_values_and_no_p_value():
    """W-G17 / D-G16 (G2-D2b po b-1; §10 runda 3: `leave_one_source_out(edges_by_source, target)`): odsetek
    krawędzi top q* jednego źródła, które są krawędziami top q* odłożonego źródła (i odwrotnie), per cel,
    z liczbą krawędzi; bez p-value. f1: A = {01, 02, 12}, B = {01, 12, 34, 45} → A→B 2/3, B→A 2/4."""
    a = _g({(0, 1), (0, 2), (1, 2)}, {(0, 1)})
    b = _g({(0, 1), (1, 2), (3, 4), (4, 5)}, {(2, 3)})
    out = leave_one_source_out({"NB201/cifar100": a, "NB201/ImageNet16-120": b}, target=_NB201_TARGET)
    assert not any(looks_like_p_value_key(k) for k in iter_keys(out))
    f1 = out["f1"]
    assert f1[("NB201/cifar100", "NB201/ImageNet16-120")]["fraction"] == pytest.approx(2 / 3)
    assert f1[("NB201/cifar100", "NB201/ImageNet16-120")]["n_edges"] == 3
    assert f1[("NB201/ImageNet16-120", "NB201/cifar100")]["fraction"] == pytest.approx(2 / 4)
    assert out["f2"][("NB201/cifar100", "NB201/ImageNet16-120")]["fraction"] == pytest.approx(0.0)


@pytest.mark.parametrize("target", [_NB201_TARGET, "NAS-HPO-Bench-II/cifar10", "NAS-HPO-Bench-II-Plus/cifar10",
                                    "JAHS-Bench-201/cifar10", "FCNet/protein"])
def test_W_G17_source_only_guard_refuses_fold_target(target):
    """W-G17 (G1-T6, D-G2; karta §14 Q1-32, I-S7): `SOURCE_ONLY_GUARD(name, target)` odmawia
    (ValueError), gdy `name` jest celem foldu."""
    with pytest.raises(ValueError):
        SOURCE_ONLY_GUARD(target, target)


@pytest.mark.parametrize("name", ["NB201/cifar10", "NAS-HPO-Bench-II/cifar10", "NAS-HPO-Bench-II-Plus/cifar10"])
@pytest.mark.parametrize("target", [_NB201_TARGET, "JAHS-Bench-201/cifar10", "FCNet/protein"])
def test_W_G17_source_only_guard_excluded_everywhere(name, target):
    """W-G17 (rejestr G1 `:186`, „Wykluczone wszędzie”: NB201 cifar10 — te same obrazy co cel; tablica
    NHB-II; surogat II-Plus; odpowiedź Q1-34, §10 I-S7 runda 3): te instancje są odrzucane przy każdym celu
    foldu, nie tylko jako cel własnego foldu."""
    with pytest.raises(ValueError):
        SOURCE_ONLY_GUARD(name, target)


@pytest.mark.parametrize("name", ["NB201/cifar100", "NB201/ImageNet16-120"])
def test_W_G17_source_only_guard_accepts_nb201_sources(name):
    """W-G17 (D-G10: źródła NB201 = cifar100 + ImageNet16-120): przy celu NB201/cifar10-valid strażnik
    przepuszcza źródła."""
    SOURCE_ONLY_GUARD(name, _NB201_TARGET)


@pytest.mark.parametrize("target", ["NAS-HPO-Bench-II/cifar10", "NAS-HPO-Bench-II-Plus/cifar10"])
def test_W_G17_source_only_guard_accepts_g1_15_slice_for_nhb(target):
    """W-G17 (D-G10 / G1-15: źródło NHB i II-Plus = własny wycinek CIFAR-100; odpowiedź Q1-34, I-S7 runda 3):
    `"G1-15/cifar100"` jest przepuszczane jako źródło dla celów NHB-II i II-Plus."""
    SOURCE_ONLY_GUARD("G1-15/cifar100", target)


@pytest.mark.parametrize("name,target", [
    ("JAHS-Bench-201/fashion", "JAHS-Bench-201/cifar10"),
    ("JAHS-Bench-201/colorectal", "JAHS-Bench-201/cifar10"),
    ("JAHS-Bench-201/cifar10", "JAHS-Bench-201/fashion"),
    ("FCNet/naval", "FCNet/protein"),
    ("FCNet/parkinsons", "FCNet/protein"),
    ("FCNet/protein", "FCNet/slice"),
])
def test_W_G17_source_only_guard_rotation_jahs_fcnet(name, target):
    """W-G17 (rotacja G1-10; karta §14 Q1-32; nazwy zbiorów z rejestru `:178-182`, odpowiedź Q1-36): ten sam
    zbiór jest przepuszczany jako źródło w cudzym foldzie i odrzucany jako cel własnego foldu."""
    SOURCE_ONLY_GUARD(name, target)
    with pytest.raises(ValueError):
        SOURCE_ONLY_GUARD(name, name)


@pytest.mark.parametrize("name", ["JAHS-Bench-201/fashion_mnist", "FCNet/protein_structure", "NB201/cifar-100",
                                  "nb201/cifar100", "cifar100", "G1-15/cifar10", ""])
def test_W_G17_source_only_guard_refuses_unknown_names(name):
    """W-G17 (odpowiedź Q1-36, §10 I-S7 runda 3: „nazwy spoza listy instancji” → ValueError; porównanie
    dokładnych nazw): literówka, inna pisownia albo nazwa bez przestrzeni nie jest przepuszczana."""
    with pytest.raises(ValueError):
        SOURCE_ONLY_GUARD(name, _NB201_TARGET)


def test_W_G17_leave_one_source_out_refuses_target_source():
    """W-G17 („czytają tylko źródła, nigdy instancji docelowej”; odpowiedź Q1-35: funkcja woła
    `SOURCE_ONLY_GUARD(klucz, target)` dla każdego klucza): graf nazwany jak cel foldu, NB201/cifar10 albo
    nieznana instancja → ValueError; w rotacji JAHS ten sam zbiór przechodzi jako źródło przy innym celu."""
    a = _g({(0, 1)}, {(0, 1)})
    with pytest.raises(ValueError):
        leave_one_source_out({"NB201/cifar100": a, _NB201_TARGET: a}, target=_NB201_TARGET)
    with pytest.raises(ValueError):
        leave_one_source_out({"NB201/cifar100": a, "NB201/cifar10": a}, target=_NB201_TARGET)
    with pytest.raises(ValueError):
        leave_one_source_out({"JAHS-Bench-201/fashion": a, "JAHS-Bench-201/colorectal": a},
                             target="JAHS-Bench-201/fashion")
    leave_one_source_out({"JAHS-Bench-201/fashion": a, "JAHS-Bench-201/colorectal": a},
                         target="JAHS-Bench-201/cifar10")


# ---------------------------------------------------------------------------
# W-G15 — h2_report (interfejs §10 I-S10; runda 3: klucze `contrast`, `"mode"`)
# ---------------------------------------------------------------------------

def _contrast():
    """Odpowiedź Q1-37: wynik testu KG vs KG-random — δ Cliffa, różnica median (ewaluacje), IQR obu ramion,
    liczba runów i runów z wynikiem, p-value."""
    return {"delta": 0.12, "raw_diff": -8.5, "iqr_kg": (3.0, 11.0), "iqr_random": (4.0, 13.5), "n_runs": 60,
            "n_ok": 58, "p_value": 0.031}


@pytest.mark.parametrize("h1_rejected,kg_better", [(True, False), (False, True), (False, False)])
def test_W_G15_h2_report_descriptive_has_no_p_value(h1_rejected, kg_better):
    """W-G15 (D-G14: „inaczej opisowo bez p-value”; odpowiedź Q1-37): gdy H2′ nie jest potwierdzająca,
    raport ma `"mode" = "descriptive"`, nie ma żadnego klucza p-value, a pozostałe pola kontrastu są bez
    zmian (efekt, surowa różnica, IQR, liczby runów — `CLAUDE.md` §2)."""
    assert h2_mode(h1_rejected, kg_better) == "descriptive"
    c = _contrast()
    out = h2_report(h1_rejected, kg_better, c)
    assert out["mode"] == "descriptive"
    assert not any(looks_like_p_value_key(k) for k in iter_keys(out))
    for k in ("delta", "raw_diff", "iqr_kg", "iqr_random", "n_runs", "n_ok"):
        assert out[k] == c[k], k


def test_W_G15_h2_report_confirmatory_keeps_everything():
    """W-G15 (odpowiedź Q1-37: tryb potwierdzający — wszystko zostaje, także `"p_value"`): przy odrzuceniu
    H1′ na korzyść KG raport ma `"mode" = "confirmatory"` i wszystkie pola kontrastu z tymi samymi
    wartościami — kontrola czułości: test nie przechodzi dla implementacji, która zawsze usuwa p-value."""
    c = _contrast()
    out = h2_report(True, True, c)
    assert out["mode"] == "confirmatory"
    for k, v in c.items():
        assert out[k] == v, k


# ---------------------------------------------------------------------------
# I-L4 — przypadki brzegowe walidacji D-G15 / D-G16 (§11.5; I1-08)
# ---------------------------------------------------------------------------

def test_I_L4_filter_validation_jaccard_of_two_empty_sets_is_one():
    """§11.5 I-L4: Jaccard(∅, ∅) = 1,0. f2: wzorzec, graf z B i bez B puste → J = 1,0, 0 fałszywych, 0 brakujących;
    f1 niepusty pozostaje liczony zwykle (kontrola: z B J = 1, bez B J = 1/2)."""
    ref = _g({(0, 1), (1, 2)}, set())
    with_b = _g({(0, 1), (1, 2)}, set())
    without_b = _g({(0, 1)}, set())
    out = filter_validation(with_b, without_b, ref)
    for variant in ("with_b", "without_b"):
        assert out["f2"][variant]["jaccard"] == 1.0
        assert out["f2"][variant]["false"] == 0 and out["f2"][variant]["missing"] == 0
    assert out["f1"]["with_b"]["jaccard"] == pytest.approx(1.0)
    assert out["f1"]["without_b"]["jaccard"] == pytest.approx(1 / 2)


def test_I_L4_filter_validation_empty_vs_nonempty_is_zero():
    """§11.5 I-L4 (kontrola granicy konwencji): Jaccard(∅, B) przy B ≠ ∅ = 0 — wartość 1,0 dotyczy tylko dwóch
    pustych zbiorów."""
    out = filter_validation(_g(set(), set()), _g(set(), set()), _g({(0, 1)}, {(2, 3)}))
    for c in ("f1", "f2"):
        assert out[c]["with_b"]["jaccard"] == 0.0
        assert out[c]["with_b"]["missing"] == 1 and out[c]["with_b"]["false"] == 0


def test_I_L4_leave_one_source_out_fraction_none_for_empty_source():
    """§11.5 I-L4: odsetek krawędzi źródła A potwierdzonych na B przy |E_A| = 0 → None (nie 0 ani 1); kierunek
    B → A przy |E_B| > 0 liczony zwykle (0,0, bo A nie ma krawędzi); liczba krawędzi A = 0."""
    a = _g(set(), {(0, 1)})
    b = _g({(0, 1), (2, 3)}, {(0, 1)})
    out = leave_one_source_out({"NB201/cifar100": a, "NB201/ImageNet16-120": b}, target="NB201/cifar10-valid")
    ab = ("NB201/cifar100", "NB201/ImageNet16-120")
    ba = ("NB201/ImageNet16-120", "NB201/cifar100")
    assert out["f1"][ab]["fraction"] is None
    assert out["f1"][ab]["n_edges"] == 0
    assert out["f1"][ba]["fraction"] == 0.0
    assert out["f2"][ab]["fraction"] == pytest.approx(1.0)
