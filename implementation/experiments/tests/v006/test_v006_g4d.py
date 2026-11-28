"""Testy poziomu 1: G4d, część autora testów 3 (W-D2, W-D7 w planie, W-D8 potok, W-D9–W-D11, W-D17–W-D19).

Źródła: `notes/plans/v006/g3/v006-interfaces.md` §13 (zatwierdzony 2026-11-28: I-D2, I-D7, I-D8, I-D9–I-D12,
I-D20–I-D22; tabela 13.7) i §13.8 (runda 12); rejestr G1 (`notes/plans/v006/g1/v006-g1-decisions.md`): A11, A11a
(po R5-A), A4, A10, EX4, N-4, R4 (S20, S22, S23), R5 (R5-A: EX2 31–45 / 150, EX3 z runów V0 EX2, EX4 46–60 / 150);
odpowiedzi `notes/plans/v006/g4/v006-g4-answers.md` „Runda 12” (Q3-28–Q3-36, Q1-48).

Dane: wyłącznie atrapy (substrat `FakeSubstrate` z `test_v006_harness.py`, syntetyczne manifesty i pliki sił,
tymczasowe repozytorium git, atrapa czytnika parquet z syntetyczną tablicą). Żadnych danych instancji docelowych.
Kod implementacji nie był czytany.
"""

from __future__ import annotations

import copy
import hashlib
import importlib
import json
import os
import subprocess
from pathlib import Path

import pytest
import yaml

import test_v006_harness as H

EXPERIMENTS = Path(__file__).resolve().parents[2]
REPO_ROOT = EXPERIMENTS.parents[1]
CONFIGS = EXPERIMENTS / "configs"
PIPE = CONFIGS / "pipeline"

NB201_TARGET = "NB201/cifar10-valid"
NB201_SRC = ("NB201/cifar100", "NB201/ImageNet16-120")
JAHS = ("JAHS-Bench-201/cifar10", "JAHS-Bench-201/colorectal", "JAHS-Bench-201/fashion")
FCNET = ("FCNet/protein", "FCNet/slice", "FCNet/naval", "FCNet/parkinsons")
ARMS8 = ("V0", "V0-v005-order", "KG", "KG-random", "weak", "bad", "oracle-KG", "MO-LS")


def _stages():
    return importlib.import_module("p3net.v006.stages")


def _load(p: Path) -> dict:
    with open(p, encoding="utf-8") as f:
        return yaml.safe_load(f)


def _nb201_space():
    from p3net.problem.genotype import CategoricalDomain, SearchSpace

    return SearchSpace(domains=tuple(CategoricalDomain(values=tuple(range(5))) for _ in range(6)))


def _bridge(arm: str, strengths_file):
    from methods.v006_adapter import build_v006_method

    cfg = H._method_cfg_for(arm)
    return build_v006_method(cfg["method"], cfg["params"], search_space=_nb201_space(), budget=350, seed=122,
                             instance=NB201_TARGET, base_strengths_file=strengths_file,
                             shadow_objective=H.fake_objectives)


def _with_oracle_flag(path: Path, flag: bool = True) -> Path:
    """Dopisuje `"oracle": true` do pliku sił (I-B6). `strengths_hash` obejmuje tylko siły, q* i q_r* (Q1-48), więc
    plik pozostaje spójny; flaga oznacza bazę z `p3net.v006.oracle` (Q-G4b-2, Q3-28)."""
    doc = json.loads(path.read_text(encoding="utf-8"))
    doc["oracle"] = flag
    path.write_text(json.dumps(doc), encoding="utf-8")
    return path


# --- W-D2: oracle-KG bez pliku oracle; flaga symetryczna ---------------------------------------------


def test_W_D2_oracle_without_oracle_file_refused_before_first_evaluation(tmp_path):
    """W-D2 (§13.1 I-D2; Q3-28): `run_single_v006` dla `oracle-KG` bez pliku oracle → `ValueError` przed pierwszą
    ewaluacją — także gdy pod `base_strengths_path(instance)` leży poprawny plik sił KG bez `"oracle": true`."""
    base = tmp_path / "base"
    H._save_strengths(H._strengths_path(base, NB201_TARGET))
    sub = H.FakeSubstrate()
    with pytest.raises(ValueError):
        H._run(H._method_cfg_for("oracle-KG"), H._space_cfg_for(NB201_TARGET), H.BUDGET, H.SEED, sub, base)
    assert sub.f1_calls == 0, f"{sub.f1_calls} ewaluacji przed odmową"


def test_W_D2_oracle_bridge_without_file_refused():
    """W-D2 (I-D2): most `build_v006_method` dla `oracle-KG` przy `base_strengths_file=None` → `ValueError`."""
    with pytest.raises(ValueError):
        _bridge("oracle-KG", None)


def test_W_D2_oracle_bridge_refuses_plain_kg_strengths_file(tmp_path):
    """W-D2 (I-D2; Q3-28 (a)): most dla `oracle-KG` z plikiem sił KG bez `"oracle": true` → `ValueError`."""
    p = tmp_path / "kg.json"
    H._save_strengths(p)
    with pytest.raises(ValueError):
        _bridge("oracle-KG", p)


@pytest.mark.parametrize("arm", ["KG", "KG-random", "weak", "bad"])
def test_W_D2_graph_arms_refuse_oracle_file_in_bridge(tmp_path, arm):
    """W-D2 (Q3-28, odmowa symetryczna; §13.8): ramiona inne niż `oracle-KG` odmawiają pliku z `"oracle": true`
    (baza z instancji docelowej nie może trafić do ramienia transferu)."""
    p = tmp_path / "oracle.json"
    H._save_strengths(p)
    _with_oracle_flag(p)
    with pytest.raises(ValueError):
        _bridge(arm, p)


def test_W_D2_kg_refuses_oracle_file_before_first_evaluation(tmp_path):
    """W-D2 (Q3-28, symetrycznie w `run_single_v006`): KG z plikiem `"oracle": true` pod
    `base_strengths_path(instance)` → `ValueError` przed pierwszą ewaluacją."""
    base = tmp_path / "base"
    p = H._strengths_path(base, NB201_TARGET)
    H._save_strengths(p)
    _with_oracle_flag(p)
    sub = H.FakeSubstrate()
    with pytest.raises(ValueError):
        H._run(H._method_cfg_for("KG"), H._space_cfg_for(NB201_TARGET), H.BUDGET, H.SEED, sub, base)
    assert sub.f1_calls == 0


def test_W_D2_kg_accepts_file_with_oracle_false(tmp_path):
    """W-D2, kontrola: plik sił z `"oracle": false` jest dla KG zwykłym plikiem bazy — most go przyjmuje (odmowa
    wyżej wynika z flagi, nie z obecności pola)."""
    p = tmp_path / "kg.json"
    H._save_strengths(p)
    _with_oracle_flag(p, False)
    assert _bridge("KG", p).config()["arm"] == "KG"


# --- W-D8 (część potoku): fold tylko przy EX1 ------------------------------------------------------------

FOLD_T, FOLD_S = NB201_TARGET, "NB201/cifar100"  # run selekcji na S, baza = źródła T \ {S} (Q1-48 (ii))


def _selection_space_cfg(*, item="EX1", fold=None) -> dict:
    cfg = dict(H._r5().load_search_space_config("nas_bench_201_v005"))
    cfg.update({"substrate": "nb201_source", "dataset": "cifar100", "source_seed": 777, "instance": FOLD_S,
                "item": item})
    if fold is not None:
        cfg["fold"] = list(fold)
    return cfg


def _save_fold_strengths(base: Path) -> Path:
    from p3net.v006.graph import save_base_strengths

    p = H._rx().base_strengths_path(FOLD_S, fold=(FOLD_T, FOLD_S), root=base)
    p.parent.mkdir(parents=True, exist_ok=True)
    save_base_strengths(H.STRENGTHS, p, target=FOLD_S, sources=("NB201/ImageNet16-120",), q_star=H.Q_STAR,
                        q_r_star=H.Q_R_STAR, fold=(FOLD_T, FOLD_S))
    return p


@pytest.mark.parametrize("arm", ["KG", "KG-random"])
def test_W_D8_selection_run_without_fold_refused_before_first_evaluation(arm, tmp_path):
    """W-D8, część potoku (I-D8; Q3-29 (a)): konfiguracja z `item: "EX1"` bez `fold` → `ValueError` przed pierwszą
    ewaluacją, także gdy istnieją pliki sił: zwykły (bez foldu) i per fold."""
    base = tmp_path / "base"
    H._save_strengths(H._strengths_path(base, FOLD_S), target=FOLD_S, sources=("NB201/ImageNet16-120",))
    _save_fold_strengths(base)
    sub = H.FakeSubstrate()
    with pytest.raises(ValueError):
        H._run(H._method_cfg_for(arm), _selection_space_cfg(fold=None), 350, 1, sub, base)
    assert sub.f1_calls == 0


@pytest.mark.parametrize("item", ["EX2", "EX4", "EX5"])
def test_W_D8_fold_outside_ex1_refused(item, tmp_path):
    """W-D8 (Q3-29: „`item == "EX1"` wymaga `fold`, inne pozycje go nie przyjmują”): `fold` przy innej pozycji →
    `ValueError` przed pierwszą ewaluacją."""
    base = tmp_path / "base"
    _save_fold_strengths(base)
    sub = H.FakeSubstrate()
    with pytest.raises(ValueError):
        H._run(H._method_cfg_for("KG"), _selection_space_cfg(item=item, fold=(FOLD_T, FOLD_S)), 350, 1, sub, base)
    assert sub.f1_calls == 0


def test_W_D8_selection_run_with_fold_reads_fold_file(tmp_path):
    """W-D8, kontrola: run EX1 z `fold = [T, S]` i plikiem sił per fold (`target = S`, `fold = (T, S)`, Q1-48) biegnie
    — odmowy wyżej nie są odmową wszystkiego."""
    base = tmp_path / "base"
    _save_fold_strengths(base)
    sub = H.FakeSubstrate()
    res = H._run(H._method_cfg_for("KG"), _selection_space_cfg(fold=(FOLD_T, FOLD_S)), 350, 1, sub, base)
    assert sub.f1_calls > 0 and res.state.evaluations_used > 0


def test_W_D8_fold_path_naming():
    """§13.2 I-D8; Q1-48 (i): `base_strengths_path(instance, *, fold=(T, S), root)` — kodowanie §12.1 każdej
    instancji (`<przestrzeń>__<zbiór>`): `FCNet__protein__FCNet__slice__fold.json`; bez foldu — jak §12.1."""
    rx = H._rx()
    root = Path("X:/r")
    p = rx.base_strengths_path("FCNet/slice", fold=("FCNet/protein", "FCNet/slice"), root=root)
    assert p == root / "FCNet__protein__FCNet__slice__fold.json"
    assert rx.base_strengths_path("FCNet/slice", root=root) == root / "FCNet__slice.json"


# --- W-D9: check_manifest wg A11a (po R5-A) -----------------------------------------------------------

CODE_HASH = "0" * 40
SEEDS = {"EX1": range(1, 31), "EX2": range(31, 46), "EX3": range(31, 46), "EX4": range(46, 61),
         "EX5": range(31, 41), "EX6": range(31, 33)}
STAGE_OF = {"EX1": "between_G6a_G6b", "EX2": "pre_G6a", "EX3": "pre_G6a", "EX4": "pre_G6a", "EX5": "G6a",
            "EX6": "between_G6a_G6b"}
ARMS_OF = {
    "EX1": ["KG", "KG-random"],
    "EX2": ["V0", "KG", "KG-random"],
    "EX3": ["V0"],
    "EX4": ["V0", "KG", "KG-random"],
    "EX5": list(ARMS8),
    "EX6": [a for a in ARMS8 if a != "oracle-KG"],
}
B_OF = {"EX1": 350, "EX2": 100, "EX3": 100, "EX4": 350, "EX5": 350, "EX6": 350}
RUNS_OF = {"EX1": 7200, "EX2": 150, "EX3": 0, "EX4": 150, "EX5": 160, "EX6": 42}
RUN_ITEMS = ("EX1", "EX2", "EX4", "EX5", "EX6")  # EX3 bez manifestu runu (R5-A)
EX4_RECORDED, EX4_CREATED = "2026-11-24T12:00:00+01:00", "2026-11-29T09:00:00+01:00"


def valid_manifest(item: str) -> dict:
    """Manifest dokładnie wg pozycji A11a (pola A11; EX1 / EX6: `run_instance`, `base_source`, `fold_target`; EX4:
    `b_class`, `b_class_recorded_at`, `created_at` — Q3-30)."""
    m = {"item": item, "arms": list(ARMS_OF[item]), "seeds": list(SEEDS[item]), "b": B_OF[item],
         "stage": STAGE_OF[item], "code_hash": CODE_HASH}
    if item == "EX1":  # fold (T = FCNet/protein, S = FCNet/slice): run na S, baza = źródła T \ {S}
        m.update({"instances": ["FCNet/slice"], "run_instance": "FCNet/slice",
                  "base_source": ["FCNet/naval", "FCNet/parkinsons"], "fold_target": "FCNet/protein"})
    elif item == "EX6":  # JAHS i = 0: baza (i + 1) mod 3, fold (i + 2) mod 3 (A11 EX6)
        m.update({"instances": [JAHS[0]], "run_instance": JAHS[0], "base_source": [JAHS[1]],
                  "fold_target": JAHS[2]})
    else:
        m["instances"] = list(NB201_SRC)
    if item == "EX4":
        m.update({"b_class": "b-1", "b_class_recorded_at": EX4_RECORDED, "created_at": EX4_CREATED})
    return m


def test_W_D9_stages_constant():
    """§13.3 I-D9: `STAGES = ("pre_G6a", "G6a", "between_G6a_G6b", "G6b", "G7")`."""
    assert tuple(_stages().STAGES) == ("pre_G6a", "G6a", "between_G6a_G6b", "G6b", "G7")


def test_W_D9_items_equal_a11a_table():
    """W-D9 (A11a po R5-A; Q3-30): `ITEMS` = tabela A11a — EX1–EX6: ramiona, seedy, b, moment, liczba runów; EX2
    seedy 31–45 / 150 runów; EX3 0 runów z `"from": "EX2"`; EX4 seedy 46–60 / 150 runów."""
    items = _stages().ITEMS
    assert set(items) == set(SEEDS)
    for k, it in items.items():
        assert set(it["arms"]) == set(ARMS_OF[k]), k
        assert set(it["seeds"]) == set(SEEDS[k]), k
        assert it["b"] == B_OF[k], k
        assert it["stage"] == STAGE_OF[k], k
        assert it["runs"] == RUNS_OF[k], k
    assert items["EX3"]["from"] == "EX2"
    assert not set(items["EX2"]["seeds"]) & set(items["EX4"]["seeds"]), "EX2 i EX4 na rozłącznych seedach (R5 W)"


@pytest.mark.parametrize("item", RUN_ITEMS)
def test_W_D9_exact_a11a_item_accepted(item):
    """W-D9 (A11a W: „akceptacja dokładnie pozycji A11a”): manifest zgodny z pozycją przechodzi na jej etapie."""
    _stages().check_manifest(valid_manifest(item), STAGE_OF[item])


def test_W_D9_ex3_run_manifest_refused():
    """W-D9 (R5-A; R5 W „EX3 bez manifestu runu”): manifest runu z `item == "EX3"` → `ValueError` (Y liczone z runów
    V0 EX2, bez nowych runów)."""
    m = valid_manifest("EX2")
    m.update({"item": "EX3", "arms": ["V0"]})
    with pytest.raises(ValueError):
        _stages().check_manifest(m, "pre_G6a")


def _mutations(item: str):
    m = valid_manifest(item)
    out = []

    def mut(name, f):
        x = copy.deepcopy(m)
        f(x)
        out.append((name, x))

    mut("extra_arm", lambda x: x["arms"].append("oracle-KG" if "oracle-KG" not in x["arms"] else "KG-f1"))
    mut("extra_arm_nkg", lambda x: x["arms"].append("NKG"))
    mut("target_instance", lambda x: x["instances"].append(NB201_TARGET))
    mut("iiplus_instance", lambda x: x["instances"].append("NAS-HPO-Bench-II-Plus/cifar10"))
    mut("test_seed", lambda x: x["seeds"].append(122))
    mut("v005_seed", lambda x: x["seeds"].append(62))
    mut("seed_outside_item", lambda x: x["seeds"].append(max(SEEDS[item]) + 1))
    mut("wrong_b", lambda x: x.update(b=100 if x["b"] == 350 else 350))
    mut("unknown_item", lambda x: x.update(item="EX7"))
    mut("no_item", lambda x: x.pop("item"))
    mut("no_code_hash", lambda x: x.pop("code_hash"))
    mut("wrong_stage_field", lambda x: x.update(stage="G7"))
    return out


@pytest.mark.parametrize("item", RUN_ITEMS)
def test_W_D9_any_field_outside_a11a_refused(item):
    """W-D9 (A11 / A11a W): każda pojedyncza zmiana manifestu poza pozycję A11a → `ValueError` (EX2: seed 46 należy
    do EX4 — także odmowa)."""
    st = _stages()
    for name, m in _mutations(item):
        with pytest.raises(ValueError):
            st.check_manifest(m, STAGE_OF[item])
            pytest.fail(f"{item}: mutacja {name} przyjęta")


@pytest.mark.parametrize("item", RUN_ITEMS)
def test_W_D9_item_outside_its_stage_refused(item):
    """W-D9 (I-D9: odmowa etapu spoza pozycji): poprawny manifest na innym etapie niż moment A11a → `ValueError`."""
    st = _stages()
    for stage in st.STAGES:
        if stage == STAGE_OF[item]:
            continue
        m = valid_manifest(item)
        m["stage"] = stage
        with pytest.raises(ValueError):
            st.check_manifest(m, stage)


@pytest.mark.parametrize("bad", ["base_is_run", "base_has_fold_target", "fold_target_is_run", "wrong_rotation"])
def test_W_D9_fold_layout_refused(bad):
    """W-D9 (A11 EX1 / EX6; A11a EX1 „baza ze źródeł \\ {S, T}”): układ foldu spoza pozycji → `ValueError`."""
    item = "EX6" if bad == "wrong_rotation" else "EX1"
    m = valid_manifest(item)
    if bad == "base_is_run":
        m["base_source"] = m["base_source"] + [m["run_instance"]]
    elif bad == "base_has_fold_target":
        m["base_source"] = m["base_source"] + [m["fold_target"]]
    elif bad == "fold_target_is_run":
        m["fold_target"] = m["run_instance"]
    else:
        m["base_source"], m["fold_target"] = [JAHS[2]], JAHS[1]
    with pytest.raises(ValueError):
        _stages().check_manifest(m, STAGE_OF[item])


def test_W_D9_ex6_all_rotations_accepted():
    """W-D9 (A11 EX6), kontrola: trzy rotacje JAHS (baza (i + 1) mod 3, fold (i + 2) mod 3) są przyjmowane."""
    st = _stages()
    for i in range(3):
        m = valid_manifest("EX6")
        m.update({"instances": [JAHS[i]], "run_instance": JAHS[i], "base_source": [JAHS[(i + 1) % 3]],
                  "fold_target": JAHS[(i + 2) % 3]})
        st.check_manifest(m, "between_G6a_G6b")


# --- W-D10: A4 -----------------------------------------------------------------------------------------


@pytest.mark.parametrize("instance", [JAHS[0], JAHS[2], FCNET[0], FCNET[3]])
def test_W_D10_jahs_fcnet_measurement_before_g6a_refused(instance):
    """W-D10 (A4; Q3-31 (a)): odczyt JAHS / FCNet bez hashu G6a albo z czasem wcześniejszym niż hash G6a →
    `ValueError`; po hashu — przyjęty."""
    st = _stages()
    with pytest.raises(ValueError):
        st.check_base_measurement({"instances": [instance], "measured_at": "2026-11-29T10:00:00+01:00",
                                   "g6a_hash_at": None})
    with pytest.raises(ValueError):
        st.check_base_measurement({"instances": [instance], "measured_at": "2026-11-29T10:00:00+01:00",
                                   "g6a_hash_at": "2026-11-30T10:00:00+01:00"})
    st.check_base_measurement({"instances": [instance], "measured_at": "2026-12-01T10:00:00+01:00",
                               "g6a_hash_at": "2026-11-30T10:00:00+01:00"})


def test_W_D10_nb201_sources_before_g6a_allowed_target_never():
    """W-D10 (A4: „przed G6a tylko NB201 cifar100 i ImageNet16-120”; Q3-31): pomiar źródeł NB201 przed hashem G6a
    przechodzi; instancja docelowa — odmowa zawsze."""
    st = _stages()
    st.check_base_measurement({"instances": list(NB201_SRC), "measured_at": "2026-11-29T10:00:00+01:00",
                               "g6a_hash_at": None})
    with pytest.raises(ValueError):
        st.check_base_measurement({"instances": [NB201_TARGET], "measured_at": "2026-12-01T10:00:00+01:00",
                                   "g6a_hash_at": "2026-11-30T10:00:00+01:00"})


@pytest.mark.parametrize("instance", ["NB201/cifar100-valid", "FCNet/Protein", "JAHS/cifar10", "unknown"])
def test_W_D10_unknown_instance_refused(instance):
    """W-D10 (Q3-31: domyślna odmowa nieznanej instancji, jak Q1-38): literówka nie przepuszcza odczytu."""
    with pytest.raises(ValueError):
        _stages().check_base_measurement({"instances": [instance], "measured_at": "2026-12-01T10:00:00+01:00",
                                          "g6a_hash_at": "2026-11-30T10:00:00+01:00"})


# --- W-D11: logi zamknięte i EX4 -------------------------------------------------------------------------

REPORT_FIELDS = {
    "EX1": {"q_star", "q_r_star", "failures"},                                       # A11 EX1
    "EX2": {"item", "zones", "B_bar_star", "runs", "failures"},                      # A10 po b-1 (Q3-32)
    "EX4": {"item", "runs", "failures", "power_class"},                               # EX4
    "EX6": {"item", "runs", "failures", "worker_seconds_total"},                      # A11 EX6
    "N-4": {"item", "runs", "failures", "pilot_seconds", "grid_forecast_seconds", "fits_limit"},  # N-4
}
LEAKY = {"s": 0.31, "s_random": 0.12, "power_by_q": {"10": 0.9}, "per_source": {"NB201/cifar100": 1},
         "hv": 0.5, "objectives": [1.0, 2.0], "theta_hat": 0.6, "zone_by_q": {"10": "W"}, "B_bar_by_q": {"10": "1/2"}}


def _report_values(item: str) -> dict:
    v = {k: 1 for k in REPORT_FIELDS[item]} | {"item": item}
    if item == "EX2":
        v.update({"zones": {"KG-V0": "P", "KG-KG-random": "undetermined"}, "B_bar_star": "3/40"})
    return v | LEAKY


@pytest.mark.parametrize("item", sorted(REPORT_FIELDS))
def test_W_D11_report_has_only_registry_fields(item, tmp_path):
    """W-D11 (I-D11; Q3-32; A10 po b-1, A11 EX1 / EX6, EX4, N-4): wyjście `closed_report` ma wyłącznie pola rejestru;
    pełne wartości (s, moc per q, strefy per q, per źródło, cele) trafiają tylko do zamkniętego logu."""
    out = _stages().closed_report(item, _report_values(item), log_path=tmp_path / f"{item}.log.json")
    assert set(out) == REPORT_FIELDS[item]
    assert (tmp_path / f"{item}.log.json").exists(), "brak zamkniętego logu"


def test_W_D11_a10_report_zones_and_b_bar(tmp_path):
    """W-D11 (A10 po b-1; Q3-32): `zones` ma dokładnie kontrasty `KG-V0` i `KG-KG-random` ze strefą ∈ {W, P, N, A,
    undetermined}; `B_bar_star` to ułamek zapisany tekstem (bez etykiety q); wartości per q nie wychodzą."""
    from fractions import Fraction

    out = _stages().closed_report("EX2", _report_values("EX2"), log_path=tmp_path / "a10.log.json")
    assert set(out["zones"]) == {"KG-V0", "KG-KG-random"}
    assert set(out["zones"].values()) <= {"W", "P", "N", "A", "undetermined"}
    assert isinstance(out["B_bar_star"], str) and Fraction(out["B_bar_star"]) == Fraction(3, 40)
    assert "zone_by_q" not in out and "B_bar_by_q" not in out


@pytest.mark.parametrize("b_class", ["b-2", "tak", None, "brak odpowiedzi"])
def test_W_D11_ex4_only_with_b1(b_class):
    """W-D11 (EX4; Q3-30): manifest EX4 z inną klasą albo bez klasy → `ValueError`."""
    m = valid_manifest("EX4")
    if b_class is None:
        m.pop("b_class")
    else:
        m["b_class"] = b_class
    with pytest.raises(ValueError):
        _stages().check_manifest(m, "pre_G6a")


def test_W_D11_ex4_b_class_dates():
    """W-D11 (EX4 W; Q3-30: `b_class_recorded_at` < `created_at` manifestu i, gdy podane, < `g6a_hash_at`): brak
    daty, data po utworzeniu manifestu albo po hashu G6a → `ValueError`; hash G6a po zapisie klasy → przyjęte."""
    st = _stages()
    m = valid_manifest("EX4")
    m.pop("b_class_recorded_at")
    with pytest.raises(ValueError):
        st.check_manifest(m, "pre_G6a")
    m = valid_manifest("EX4")
    m["b_class_recorded_at"] = "2026-11-30T09:00:00+01:00"  # po created_at
    with pytest.raises(ValueError):
        st.check_manifest(m, "pre_G6a")
    with pytest.raises(ValueError):
        st.check_manifest(valid_manifest("EX4"), "pre_G6a", g6a_hash_at="2026-11-23T09:00:00+01:00")
    st.check_manifest(valid_manifest("EX4"), "pre_G6a", g6a_hash_at="2026-11-30T09:00:00+01:00")


# --- W-D7 / W-D17: plany YAML -------------------------------------------------------------------------


def _points(plan_path: Path):
    from scripts import run_pipeline

    plan = run_pipeline.load_plan(plan_path)
    by_stage = {}
    for st in plan["stages"]:
        if st.get("kind", "grid") == "grid":
            by_stage[st["name"]] = {(p.method, p.search_space, p.budget, p.seed)
                                    for p in run_pipeline.expand_stage(st)}
    return plan, by_stage


def _instance(space: str) -> str:
    return _load(CONFIGS / "search_spaces" / f"{space}.yaml")["instance"]


def _git_show(rel: str) -> str:
    return subprocess.run(["git", "-C", str(REPO_ROOT), "show", f"c674c91e:{rel}"], capture_output=True,
                          text=True, encoding="utf-8", check=True).stdout


def _arm(method: str) -> str:
    cfg = _load(CONFIGS / "methods" / f"{method}.yaml")
    if cfg == yaml.safe_load(_git_show("implementation/experiments/configs/methods/v005_mo_ls.yaml")):
        return "MO-LS"
    return (cfg.get("params") or {}).get("arm")


def test_W_D7_kg_f1_f2_only_on_nb201_target_120_runs():
    """W-D7 (I-D7, R4 S22): `v006.yaml` ma `KG-f1` i `KG-f2` tylko na `NB201/cifar10-valid`, seedy 122–181,
    b = 350: 2 × 60 = 120 runów; łącznie 4 740 runów głównych."""
    _, by_stage = _points(PIPE / "v006.yaml")
    pts = set().union(*by_stage.values())
    assert len(pts) == 4740
    f = [(m, s, b, seed) for (m, s, b, seed) in pts if _arm(m) in ("KG-f1", "KG-f2")]
    assert len(f) == 120
    assert {_instance(s) for _, s, _, _ in f} == {NB201_TARGET}
    assert {seed for *_, seed in f} == set(range(122, 182))
    assert {b for _, _, b, _ in f} == {350}
    assert {_arm(m) for m, *_ in f} == {"KG-f1", "KG-f2"}


def test_W_D17_selection_plan_ex1_7200():
    """W-D17 (I-D20; A11a EX1): `v006-selection.yaml` — KG i KG-losowy, seedy 1–30, b = 350, 7 200 runów; żadnego
    NB201 cifar10-valid / cifar10, NHB, II-Plus jako instancji runu."""
    _, by_stage = _points(PIPE / "v006-selection.yaml")
    pts = set().union(*by_stage.values())
    assert len(pts) == 7200
    assert {_arm(m) for m, *_ in pts} == {"KG", "KG-random"}
    assert {seed for *_, seed in pts} == set(range(1, 31))
    assert {b for _, _, b, _ in pts} == {350}
    forbidden = {NB201_TARGET, "NB201/cifar10", "NAS-HPO-Bench-II/cifar10", "NAS-HPO-Bench-II-Plus/cifar10"}
    for s in {s for _, s, _, _ in pts}:
        assert _instance(s) not in forbidden, s


def test_W_D17_selection_spaces_carry_item_and_fold():
    """W-D17 / W-D8 (I-D8, I-D20; Q3-29 (a)): każda przestrzeń planu selekcji ma `item: "EX1"` i `fold = [T, S]`,
    S = instancja runu, T ≠ S, T nie jest źródłem NB201."""
    _, by_stage = _points(PIPE / "v006-selection.yaml")
    for s in {s for pts in by_stage.values() for _, s, _, _ in pts}:
        cfg = _load(CONFIGS / "search_spaces" / f"{s}.yaml")
        assert cfg.get("item") == "EX1", s
        fold = cfg.get("fold")
        assert isinstance(fold, list) and len(fold) == 2, s
        t, src = fold
        assert src == cfg["instance"] and t != src, s
        assert t not in NB201_SRC, s


def test_W_D17_pilots_plan_counts():
    """W-D17 (I-D20; A11a po R5-A; Q3-33 (a)): `v006-pilots.yaml` — etapy `ex2` (150, seedy 31–45, b = 100),
    `ex4` (150, seedy 46–60, b = 350), `ex5` (160, 31–40, b = 350), `ex6` (42, 31–32, b = 350); EX3 bez etapu
    (z runów V0 EX2); EX2 i EX4 na rozłącznych seedach; konfiguracje przestrzeni z `item` pozycji."""
    _, by_stage = _points(PIPE / "v006-pilots.yaml")
    names = {k.lower(): v for k, v in by_stage.items()}
    expect = {"ex2": (150, range(31, 46), 100), "ex4": (150, range(46, 61), 350),
              "ex5": (160, range(31, 41), 350), "ex6": (42, range(31, 33), 350)}
    assert set(names) == set(expect), sorted(by_stage)
    for k, (n, seeds, b) in expect.items():
        assert len(names[k]) == n, k
        assert {seed for *_, seed in names[k]} == set(seeds), k
        assert {bb for _, _, bb, _ in names[k]} == {b}, k
        for s in {s for _, s, _, _ in names[k]}:
            assert _load(CONFIGS / "search_spaces" / f"{s}.yaml").get("item") == k.upper(), (k, s)
    assert {_instance(s) for _, s, _, _ in names["ex6"]} == set(JAHS)
    assert {_instance(s) for k in ("ex2", "ex4", "ex5") for _, s, _, _ in names[k]} == set(NB201_SRC)
    assert "oracle-KG" not in {_arm(m) for m, *_ in names["ex6"]}
    assert {_arm(m) for m, *_ in names["ex2"]} == {_arm(m) for m, *_ in names["ex4"]} == {"V0", "KG", "KG-random"}


def test_W_D17_nhb2plus_baselines_plan():
    """W-D17 (I-D20; N-5): `v006-nhb2plus-baselines.yaml` — tylko II-Plus, seedy 62–91, `name` ≠ `v006` (osobny run
    root); żadne ramię v006."""
    plan, by_stage = _points(PIPE / "v006-nhb2plus-baselines.yaml")
    pts = set().union(*by_stage.values())
    assert pts
    assert {seed for *_, seed in pts} == set(range(62, 92))
    assert {_instance(s) for _, s, _, _ in pts} == {"NAS-HPO-Bench-II-Plus/cifar10"}
    assert plan["name"] != "v006"
    v006_arms = (set(ARMS8) - {"MO-LS"}) | {"KG-f1", "KG-f2"}
    assert not ({_arm(m) for m, *_ in pts} & v006_arms)


# --- W-D17: N-5 przed N-4 (hash + commit), tymczasowe repozytorium git ------------------------------------


def _git_tmp(repo: Path, *args, date: str | None = None):
    env = dict(os.environ)
    if date:
        env.update({"GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date})
    return subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                           "-c", "commit.gpgsign=false", *args], capture_output=True, text=True, env=env, check=True)


@pytest.fixture
def n5_repo(tmp_path):
    """Tymczasowe repo: plan N-5 zacommitowany 2026-11-28 10:00; zwraca (repo, ścieżka planu, sha256 planu)."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git_tmp(repo, "init", "-q")
    plan = repo / "configs" / "pipeline" / "v006-nhb2plus-baselines.yaml"
    plan.parent.mkdir(parents=True)
    plan.write_text("name: v006-nhb2plus-baselines\nstages: []\n", encoding="utf-8")
    _git_tmp(repo, "add", "-A")
    _git_tmp(repo, "commit", "-q", "-m", "N-5 plan", date="2026-11-28T10:00:00+01:00")
    return repo, plan, hashlib.sha256(plan.read_bytes()).hexdigest()


def test_W_D17_n4_start_accepts_committed_plan_with_matching_hash(n5_repo):
    """W-D17 (I-D20, S14; Q3-34 — decyzja autora „hash + commit”): plan N-5 w commicie starszym niż `created_at`
    manifestu N-4 i `n5_plan_sha256` = sha256 planu → `check_n4_start` przechodzi."""
    repo, plan, sha = n5_repo
    _stages().check_n4_start({"created_at": "2026-11-28T12:00:00+01:00", "n5_plan_sha256": sha}, plan, repo=repo)


def test_W_D17_n4_start_refuses_hash_mismatch(n5_repo):
    """W-D17 (Q3-34): `n5_plan_sha256` ≠ sha256 planu → `ValueError`."""
    repo, plan, sha = n5_repo
    with pytest.raises(ValueError):
        _stages().check_n4_start({"created_at": "2026-11-28T12:00:00+01:00", "n5_plan_sha256": "0" * 64}, plan,
                                 repo=repo)


def test_W_D17_n4_start_refuses_commit_not_older_than_manifest(n5_repo):
    """W-D17 (Q3-34): commit planu nie jest starszy niż `created_at` manifestu N-4 (manifest sprzed commitu) →
    `ValueError`."""
    repo, plan, sha = n5_repo
    with pytest.raises(ValueError):
        _stages().check_n4_start({"created_at": "2026-11-28T09:00:00+01:00", "n5_plan_sha256": sha}, plan,
                                 repo=repo)


def test_W_D17_n4_start_refuses_uncommitted_plan(tmp_path):
    """W-D17 (Q3-34): plan bez commitu (repo bez historii pliku) → `ValueError`, nawet przy zgodnym sha256."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git_tmp(repo, "init", "-q")
    plan = repo / "v006-nhb2plus-baselines.yaml"
    plan.write_text("name: x\n", encoding="utf-8")
    sha = hashlib.sha256(plan.read_bytes()).hexdigest()
    with pytest.raises(ValueError):
        _stages().check_n4_start({"created_at": "2026-11-28T12:00:00+01:00", "n5_plan_sha256": sha}, plan,
                                 repo=repo)


def test_W_D17_n4_start_refuses_plan_modified_after_commit(n5_repo):
    """W-D17 (Q3-34; Q3-37 (a), runda 13, §13.9: sha256 treści w commicie starszym niż `created_at` ==
    `n5_plan_sha256` == sha256 bieżącego pliku): plan zmieniony po commicie (drzewo robocze ≠ commit), manifest
    z sha256 bieżącego pliku → `ValueError` — plan w obecnej postaci nie jest w commicie."""
    repo, plan, _ = n5_repo
    plan.write_text("name: v006-nhb2plus-baselines\nstages: [changed]\n", encoding="utf-8")
    sha_now = hashlib.sha256(plan.read_bytes()).hexdigest()
    with pytest.raises(ValueError):
        _stages().check_n4_start({"created_at": "2026-11-28T12:00:00+01:00", "n5_plan_sha256": sha_now}, plan,
                                 repo=repo)


# --- W-D18 --------------------------------------------------------------------------------------------


@pytest.mark.parametrize("item", ["ex1", "ex2", "ex4", "ex5", "ex6", "n4", "n5"])
def test_W_D18_run_root_named_by_item(item):
    """W-D18 (I-D21, R4 S20; Q3-35): `run_root_for(*, commit, item)` → katalog `<commit>-<pozycja>`."""
    from scripts import run_pipeline_v006

    assert Path(run_pipeline_v006.run_root_for(commit="abc1234", item=item)).name == f"abc1234-{item}"


def test_W_D18_base_dir_read_only_after_g6b(tmp_path):
    """W-D18 (I-D21; Q3-35): `freeze_base_dir(root, g6b_hash=…)` zapisuje znacznik `G6B_FROZEN.json` z `g6b_hash`;
    potem `save_base_strengths` do tego katalogu → `ValueError` i pliku nie ma; zapis przed zamrożeniem działa."""
    from p3net.v006.graph import save_base_strengths

    base = tmp_path / "base"
    H._save_strengths(base / "before.json")
    g6b = "f" * 64
    _stages().freeze_base_dir(base, g6b_hash=g6b)
    marker = base / "G6B_FROZEN.json"
    assert marker.exists()
    assert json.loads(marker.read_text(encoding="utf-8"))["g6b_hash"] == g6b
    with pytest.raises(ValueError):
        save_base_strengths(H.STRENGTHS, base / "after.json", target=NB201_TARGET, sources=NB201_SRC,
                            q_star=H.Q_STAR, q_r_star=H.Q_R_STAR)
    assert not (base / "after.json").exists()
    assert (base / "before.json").exists()


# --- W-D19: skrypt S23 -------------------------------------------------------------------------------


class FakeParquet:
    """Atrapa danych II-Plus w parquet: kolumny `cellcode_*` i kolumny celów (syntetyczne); rejestruje odczyty."""

    def __init__(self, with_cellcodes: bool = True):
        cc = [f"cellcode_{k}" for k in range(6)] if with_cellcodes else []
        self.columns = cc + ["valid_acc", "train_time", "lr", "batch_size"]
        rows = [[0, 1, 2, 3, 0, 1], [0, 1, 2, 3, 0, 1], [3, 3, 3, 3, 3, 3], [1, 0, 0, 0, 0, 2]]
        self.data = {c: [r[i] for r in rows] for i, c in enumerate(cc)}
        self.data.update({"valid_acc": [11.0, 12.0, 13.0, 14.0], "train_time": [1, 2, 3, 4], "lr": [1] * 4,
                          "batch_size": [1] * 4})
        self.read_columns: list[str] = []
        self.full_reads = 0
        self.schema_reads = 0


def _install_parquet_fakes(monkeypatch, tables: dict[str, FakeParquet]):
    """Podmienia `pandas.read_parquet` i jedyne API schematu `pyarrow.parquet.read_schema(path)` (Q3-38 (a), runda 13,
    §13.9); każda inna droga odczytu schematu lub danych (`ParquetFile`, `read_metadata`, `read_table`,
    `pyarrow.dataset`, `read_pickle`) = błąd testu."""
    import pandas as pd
    import pyarrow.dataset as pads
    import pyarrow.parquet as pq

    def table(path):
        return tables[Path(path).name]

    def read_parquet(path, *a, columns=None, **k):
        t = table(path)
        if columns is None:
            t.full_reads += 1
            pytest.fail("pełny odczyt pliku parquet (bez columns=)")
        t.read_columns.extend(columns)
        return pd.DataFrame({c: t.data[c] for c in columns})

    class _Schema:
        def __init__(self, names):
            self.names = list(names)

        def __iter__(self):
            return iter(self.names)

    def read_schema(path, *a, **k):
        t = table(path)
        t.schema_reads += 1
        return _Schema(t.columns)

    def forbidden(name):
        def f(*a, **k):
            pytest.fail(f"{name} — poza jedynym API schematu pq.read_schema i odczytem pd.read_parquet(columns=...)")
        return f

    monkeypatch.setattr(pd, "read_parquet", read_parquet)
    monkeypatch.setattr(pd, "read_pickle", forbidden("pd.read_pickle"))
    monkeypatch.setattr(pq, "read_schema", read_schema)
    monkeypatch.setattr(pq, "ParquetFile", forbidden("pq.ParquetFile"))
    monkeypatch.setattr(pq, "read_metadata", forbidden("pq.read_metadata"))
    monkeypatch.setattr(pq, "read_table", forbidden("pq.read_table"))
    monkeypatch.setattr(pads, "dataset", forbidden("pyarrow.dataset.dataset"))


def _paths(tmp_path, names):
    out = []
    for n in names:
        p = tmp_path / n
        p.write_bytes(b"PAR1 atrapa")
        out.append(p)
    return out


def test_W_D19_s23_reads_only_cellcode_columns(monkeypatch, tmp_path):
    """W-D19 (I-D22, R4 S23; Q3-36; Q3-38 (a)): `count_distinct_cellcodes(paths)` czyta najpierw sam schemat
    (wyłącznie `pq.read_schema`), potem
    `pd.read_parquet(p, columns=[cellcode_*])` — wyłącznie kolumny `cellcode_*`; zwraca liczbę różnych kodów w
    sumie plików (tu 3 + 1 nowy z drugiego pliku = 4)."""
    a, b = FakeParquet(), FakeParquet()
    b.data["cellcode_0"] = [2, 0, 3, 1]  # nowy kod (2, 1, 2, 3, 0, 1); pozostałe jak w a
    _install_parquet_fakes(monkeypatch, {"part-00.parquet": a, "part-01.parquet": b})
    s23 = importlib.import_module("scripts.v006_s23_cellcodes")
    n = s23.count_distinct_cellcodes(_paths(tmp_path, ["part-00.parquet", "part-01.parquet"]))
    for t in (a, b):
        assert t.schema_reads >= 1, "schemat nie był czytany przed danymi"
        assert t.read_columns and all(c.startswith("cellcode_") for c in t.read_columns), t.read_columns
        assert t.full_reads == 0
    assert n == 4


def test_W_D19_s23_refuses_file_without_cellcodes(monkeypatch, tmp_path):
    """W-D19 (Q3-36: „odmowa bez kolumn `cellcode_*`”; Q3-38 (a)): plik bez kolumn `cellcode_*` (schemat z
    `pq.read_schema`) → `ValueError`, zanim
    jakiekolwiek dane zostaną odczytane."""
    bad = FakeParquet(with_cellcodes=False)
    _install_parquet_fakes(monkeypatch, {"part-00.parquet": bad})
    s23 = importlib.import_module("scripts.v006_s23_cellcodes")
    with pytest.raises(ValueError):
        s23.count_distinct_cellcodes(_paths(tmp_path, ["part-00.parquet"]))
    assert bad.read_columns == [] and bad.full_reads == 0
    assert bad.schema_reads >= 1, "odmowa bez odczytu schematu pq.read_schema"
