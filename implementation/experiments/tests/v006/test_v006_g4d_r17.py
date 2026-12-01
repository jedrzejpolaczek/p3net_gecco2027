"""Testy poziomu 1: runda 17 po raportach implementujących G4d (sesja 3, runda G4d-7).

Źródła: `notes/plans/v006/g3/v006-interfaces.md` §13.13 (I2-22 `source_seed: null`, R7-A; I2-23 `params.q`; I2-24 EX2
przy b = 100; I2-26 plan N-5, R7-B), `g4/v006-g4-answers.md` „Runda 17”; §13.13 I1-13 (pola końca runu `None`);
A11a po R5-A (seedy EX1 1–30, EX2 31–45, EX4 46–60); D-G7 (siatka q). Pliki konfiguracji czytane jako yaml (bez danych
benchmarków); runy wyłącznie na atrapie `FakeSubstrate` z `test_v006_harness.py`.
"""

from __future__ import annotations

from pathlib import Path

import pytest

import test_v006_g4d as G
import test_v006_harness as H

SS = H.CONFIGS / "search_spaces"
METHODS = H.CONFIGS / "methods"
NB201_SRC = ("NB201/cifar100", "NB201/ImageNet16-120")
SRC = "NB201/cifar100"
Q_GRID = (5, 10, 20, 30, 50, 75)  # D-G7
Q_PILOT = (10, 30)  # EX2 / EX4 (A11a)
END_OF_RUN_TOP = ("diagnostics", "resources", "evaluation_metrics")  # I1-13 (b)
END_OF_RUN_V006 = ("shadow_evaluations", "shadow_checks", "final_vig", "stop_reason", "diagnostics")  # I1-13, Q1-49


def _space(name: str) -> dict:
    return H._load(SS / f"{name}.yaml")


EX_CFG = {
    "EX1": "v006_ex1__NB201-cifar10-valid__NB201-cifar100",
    "EX2": "v006_ex2__NB201-cifar100",
    "EX4": "v006_ex4__NB201-cifar100",
    "EX5": "v006_ex5__NB201-cifar100",
}
SEED_OF = {"EX1": 1, "EX2": 31, "EX4": 46, "EX5": 31}
B_OF = {"EX1": 350, "EX2": 100, "EX4": 350, "EX5": 350}


def _method(arm: str, q=None) -> dict:
    params = {"arm": arm}
    if q is not None:
        params["q"] = q
    return {"default_grid": False, "method": "v006_p3_elympus", "params": params}


def _base(tmp_path):
    """Katalog bazy z plikiem sił dla `NB201/cifar100` (źródło: ImageNet16-120) i plikiem per fold EX1
    (T = cifar10-valid, S = cifar100) — atrapy sił z harnessu, bez danych."""
    base = tmp_path / "base"
    H._save_strengths(H._strengths_path(base, SRC), target=SRC, sources=("NB201/ImageNet16-120",))
    G._save_fold_strengths(base)
    return base


def _run(item, method_cfg, tmp_path, *, budget=None, seed=None, sub=None):
    sub = H.FakeSubstrate() if sub is None else sub
    res = H._run(method_cfg, _space(EX_CFG[item]), B_OF[item] if budget is None else budget,
                 SEED_OF[item] if seed is None else seed, sub, _base(tmp_path))
    return res, sub


# --- I2-22 (R7-A): source_seed: null we wszystkich konfiguracjach źródeł NB201 ---------------------------


def _nb201_source_cfg_files():
    files = sorted(SS.glob("nb201_source_*_v006.yaml"))
    for ex in ("ex1", "ex2", "ex4", "ex5", "tgt"):
        files += [p for p in sorted(SS.glob(f"v006_{ex}__*.yaml")) if H._load(p).get("instance") in NB201_SRC]
    files += [p for p in sorted(SS.glob("q3cost__*.yaml")) if H._load(p).get("instance") in NB201_SRC]
    return files


def test_I2_22_nb201_source_configs_enumerated():
    """I2-22 (§13.13): konfiguracje źródeł NB201 = 2 pliki `nb201_source_*_v006.yaml` (wejście frontów I-D23 i runów
    kanonicznego P3 na źródłach) + EX1 (2 foldy z runem na źródle), EX2, EX4, EX5 (po 2 źródła) = 10 plików;
    §13.21 I2-29: + 2 pliki `v006_tgt__*` (cele, A8-I) = 12; §13.24 I-D43 (R13, Q3-64): + 2 pliki `q3cost__*` = 14; żadna inna konfiguracja przestrzeni nie wskazuje źródła
    NB201."""
    files = _nb201_source_cfg_files()
    assert len(files) == 14, [p.name for p in files]
    assert {"v006_tgt__NB201-cifar100", "v006_tgt__NB201-ImageNet16-120"} <= {p.stem for p in files}
    others = [p.name for p in SS.glob("*.yaml") if p not in files and H._load(p).get("instance") in NB201_SRC]
    assert not others, others


@pytest.mark.parametrize("path", _nb201_source_cfg_files(), ids=lambda p: p.stem)
def test_I2_22_source_seed_null(path):
    """I2-22 (§13.13, R7-A: „`source_seed`: `null` (średnia 777 / 888) we wszystkich konfiguracjach źródeł NB201”):
    pole `source_seed` jest obecne (brak pola = odmowa, I-D23) i ma wartość `null`; `substrate: nb201_source`."""
    cfg = H._load(path)
    assert "source_seed" in cfg and cfg["source_seed"] is None
    assert cfg["substrate"] == "nb201_source"


# --- I2-23: params.q --------------------------------------------------------------------------------------


@pytest.mark.parametrize("arm, q", [("KG", 10), ("KG-random", 30)])
def test_I2_23_q_recorded_in_run_record(arm, q, tmp_path):
    """I2-23 (§13.13: „wartość zapisana w rekordzie runu (`"v006"["q"]`)”): run EX2 z `params.q` (plik metody
    `v006q_*`) → `rec["v006"]["q"] == q`."""
    name = f"v006q_{'kg' if arm == 'KG' else 'kg_random'}_q{q:02d}"
    cfg = H._load(METHODS / f"{name}.yaml")
    assert cfg["params"] == {"arm": arm, "q": q}
    res, _ = _run("EX2", cfg, tmp_path)
    rec = H._persist(res, tmp_path / "raw", name, EX_CFG["EX2"], seed=SEED_OF["EX2"], budget=B_OF["EX2"])
    assert rec["v006"]["q"] == q


@pytest.mark.parametrize("q", Q_GRID)
def test_I2_23_ex1_grid_q_accepted_and_recorded(q, tmp_path):
    """I2-23 (§13.13: siatka D-G7 (5, 10, 20, 30, 50, 75) w EX1): KG z każdym q siatki biegnie w EX1 (fold) i ma
    `"v006"["q"] == q`."""
    res, sub = _run("EX1", _method("KG", q), tmp_path)
    assert sub.f1_calls > 0
    rec = H._persist(res, tmp_path / "raw", f"v006q_kg_q{q:02d}", EX_CFG["EX1"], seed=SEED_OF["EX1"],
                     budget=B_OF["EX1"])
    assert rec["v006"]["q"] == q


@pytest.mark.parametrize("item, q", [("EX2", 10), ("EX2", 30), ("EX4", 10), ("EX4", 30)])
def test_I2_23_pilot_q_accepted(item, q, tmp_path):
    """I2-23 (§13.13: {10, 30} w EX2 / EX4): KG-losowy z q ∈ {10, 30} biegnie (kontrola dla odmów poniżej)."""
    res, sub = _run(item, _method("KG-random", q), tmp_path)
    assert sub.f1_calls > 0 and res.state.evaluations_used > 0


def _refused(item, method_cfg, tmp_path):
    sub = H.FakeSubstrate()
    with pytest.raises(ValueError):
        _run(item, method_cfg, tmp_path, sub=sub)
    assert sub.f1_calls == 0, f"{sub.f1_calls} ewaluacji przed odmową"


def test_I2_23_q_outside_ex1_ex2_ex4_refused_ex5(tmp_path):
    """I2-23 (§13.13: „`params.q` … tylko w EX1, EX2, EX4”): KG z `params.q = 10` w EX5 → `ValueError` przed
    pierwszą ewaluacją."""
    _refused("EX5", _method("KG", 10), tmp_path)


def test_I2_23_q_in_main_run_refused(tmp_path):
    """I2-23 (§13.13): run główny bez `item` (NB201 cifar10-valid, konfiguracja `nas_bench_201_v006`) z `params.q`
    → `ValueError` przed pierwszą ewaluacją, mimo obecnego pliku sił; kontrola: ten sam run bez `q` startuje."""
    base = tmp_path / "base"
    H._save_strengths(H._strengths_path(base, H.NB201_TARGET))
    sub = H.FakeSubstrate()
    with pytest.raises(ValueError):
        H._run(_method("KG", 10), H._space_cfg_for(H.NB201_TARGET), H.BUDGET, H.SEED, sub, base)
    assert sub.f1_calls == 0
    ok = H.FakeSubstrate()
    H._run(_method("KG"), H._space_cfg_for(H.NB201_TARGET), H.BUDGET, H.SEED, ok, base)
    assert ok.f1_calls > 0


@pytest.mark.parametrize("item", ["EX1", "EX2", "EX4"])
@pytest.mark.parametrize("arm", ["V0", "weak", "bad", "V0-v005-order"])
def test_I2_23_q_for_non_kg_arm_refused(item, arm, tmp_path):
    """I2-23 (§13.13: „tylko dla KG / KG-losowy”): ramię spoza {KG, KG-losowy} z `params.q = 10` (wartość z obu
    siatek) w EX1 / EX2 / EX4 → `ValueError` przed pierwszą ewaluacją."""
    _refused(item, _method(arm, 10), tmp_path)


@pytest.mark.parametrize("q", [0, 1, 15, 40, 100, -5])
@pytest.mark.parametrize("arm", ["KG", "KG-random"])
def test_I2_23_ex1_q_off_grid_refused(arm, q, tmp_path):
    """I2-23 (§13.13: „strażnik przyjmuje wyłącznie siatkę D-G7 (5, 10, 20, 30, 50, 75) w EX1”): q spoza siatki →
    `ValueError` przed pierwszą ewaluacją."""
    _refused("EX1", _method(arm, q), tmp_path)


@pytest.mark.parametrize("item", ["EX2", "EX4"])
@pytest.mark.parametrize("q", [5, 20, 50, 75, 0, 15])
def test_I2_23_pilot_q_outside_10_30_refused(item, q, tmp_path):
    """I2-23 (§13.13: „{10, 30} w EX2 / EX4; inne → `ValueError`”): q z siatki EX1, ale spoza {10, 30}, albo spoza
    obu siatek → `ValueError` przed pierwszą ewaluacją."""
    _refused(item, _method("KG", q), tmp_path)


# --- I2-24: EX2 przy b = 100 ---------------------------------------------------------------------------


@pytest.fixture(scope="module")
def ex2_vs_ex4(tmp_path_factory):
    """Pary runów tego samego seeda (31): EX2 przy b = 100 i run b = 350 tego samego ramienia na tej samej instancji
    (konfiguracja `nb201_source_cifar100_v006`, bez `item`, `source_seed: null` jak EX2) — V0 i KG. KG w EX2 ma
    `params.q = 10`; w runie odniesienia KG bierze q* z pliku sił, więc plik odniesienia ma q* = 10 (I2-23: `params.q`
    zastępuje q*). Odniesienie nie jest EX4, bo strażnik EX4 przyjmuje tylko seedy 46–60 (A11a); Q3-46."""
    from p3net.v006.graph import save_base_strengths

    out = {}
    for arm, q in (("V0", None), ("KG", 10)):
        tmp = tmp_path_factory.mktemp(f"ex2_{arm}")
        r2, _ = _run("EX2", _method(arm, q), tmp, budget=100, seed=31)
        base350 = tmp / "base350"
        p = H._strengths_path(base350, SRC)
        p.parent.mkdir(parents=True, exist_ok=True)
        save_base_strengths(H.STRENGTHS, p, target=SRC, sources=("NB201/ImageNet16-120",), q_star=10,
                            q_r_star=H.Q_R_STAR)
        r4 = H._run(_method(arm), _space("nb201_source_cifar100_v006"), 350, 31, H.FakeSubstrate(), base350)
        m = f"v006_{arm.lower()}"
        out[arm] = (H._persist(r2, tmp / "raw2", m, EX_CFG["EX2"], seed=31, budget=100),
                    H._persist(r4, tmp / "raw4", m, "nb201_source_cifar100_v006", seed=31, budget=350))
    return out


@pytest.mark.parametrize("arm", ["V0", "KG"])
def test_I2_24_ex2_run_file_like_prefix_record(arm, ex2_vs_ex4):
    """I2-24 (§13.13: „plik runu jak wynik `prefix_record`: `budget` = `evaluations_used` = 100,
    `"v006"["prefix_of"] = 350`, pola końca runu wg I1-13”): plik runu EX2 — najwyższy poziom `budget` =
    `evaluations_used` = 100, historia 100 wpisów; `"v006"["prefix_of"] == 350`; `diagnostics`, `resources`,
    `evaluation_metrics` (najwyższy poziom) i w `"v006"` `shadow_evaluations`, `shadow_checks`, `final_vig`,
    `stop_reason`, `diagnostics` = `None`. §13.14 (Q3-47): także `"v006"["budget"]` = `"v006"["evaluations_used"]` =
    100 — pochodzenie z runu b = 350 wyłącznie w `prefix_of`."""
    rec, _ = ex2_vs_ex4[arm]
    assert rec["budget"] == 100 and rec["evaluations_used"] == 100
    assert rec["v006"]["budget"] == 100 and rec["v006"]["evaluations_used"] == 100
    assert len(rec["history"]) == 100
    assert rec["v006"]["prefix_of"] == 350
    for k in END_OF_RUN_TOP:
        assert k in rec and rec[k] is None, k
    for k in END_OF_RUN_V006:
        assert k in rec["v006"] and rec["v006"][k] is None, k


@pytest.mark.parametrize("arm", ["V0", "KG"])
def test_I2_24_ex2_history_is_prefix_of_b350_run(arm, ex2_vs_ex4):
    """I2-24 (§13.13: „ramię budowane przy b = 350, run zatrzymany przy 100 (G1-V3)”): historia runu EX2 = pierwsze
    100 wpisów historii runu b = 350 tego samego seeda, ramienia i instancji (odniesienie wg §13.14, Q3-46:
    konfiguracja źródła bez `item`, q* = `params.q` w pliku sił; EX2 z b = 350 sprzeczne z A11a) — genotypy i cele
    identyczne; kontrola: run b = 350 ma 350 wpisów i nie jest prefiksem."""
    rec2, rec4 = ex2_vs_ex4[arm]
    assert len(rec4["history"]) == 350
    assert rec4["v006"].get("prefix_of") is None
    assert rec2["history"] == rec4["history"][:100]


# --- I2-26 (R7-B): plan N-5 = 2 400 runów ----------------------------------------------------------------


def test_I2_26_n5_plan_2400_runs_main_gp_elympus():
    """I2-26 (§13.13, R7-B: „etapy v005 `main` (18 × 4 budżety), `gp` (2 × {50, 100}), `elympus` — 2 400 runów; bez
    toru mf, bez Vizier; Q-3 … w osobnym planie”): etapy grid = dokładnie `main`, `gp`, `elympus`; metody = grupy
    v005 o tych nazwach (`configs/pipeline/v005.yaml`); budżety main / elympus {50, 100, 200, 350}, gp {50, 100};
    jedna przestrzeń II-Plus; seedy 62–91; 18 · 4 · 30 + 2 · 2 · 30 + 1 · 4 · 30 = 2 400 różnych punktów."""
    _, by_stage = G._points(H.CONFIGS / "pipeline" / "v006-nhb2plus-baselines.yaml")
    v005 = H._load(H.PLAN_V005)["method_groups"]
    assert set(by_stage) == {"main", "gp", "elympus"}
    want_b = {"main": {50, 100, 200, 350}, "gp": {50, 100}, "elympus": {50, 100, 200, 350}}
    for st, pts in by_stage.items():
        assert {m for m, *_ in pts} == set(v005[st]), st
        assert {b for _, _, b, _ in pts} == want_b[st], st
        assert len({s for _, s, _, _ in pts}) == 1, st
        assert {sd for *_, sd in pts} == set(range(62, 92)), st
    assert len(v005["main"]) == 18 and len(v005["gp"]) == 2 and len(v005["elympus"]) == 1
    sizes = {st: len(p) for st, p in by_stage.items()}
    assert sizes == {"main": 2160, "gp": 120, "elympus": 120}
    all_pts = set().union(*by_stage.values())
    assert len(all_pts) == 2400


def test_I2_26_n5_plan_without_mf_vizier_q3():
    """I2-26 (R7-B): żadna metoda toru mf v005 (`method_groups.mf`), żadna konfiguracja Vizier ani bramki
    kwantylowej Q-3 (nazwy metod z `vizier`, `q3`, `quantile`) w planie N-5."""
    _, by_stage = G._points(H.CONFIGS / "pipeline" / "v006-nhb2plus-baselines.yaml")
    methods = {m for pts in by_stage.values() for m, *_ in pts}
    mf = set(H._load(H.PLAN_V005)["method_groups"]["mf"])
    assert not methods & mf, methods & mf
    bad = [m for m in methods if any(t in m.lower() for t in ("vizier", "q3", "quantile"))]
    assert not bad, bad



# --- I2-28 (c): "v006"["q"] w każdym pliku runu (§13.15) ---------------------------------------------------

Q_FILES = {"a": (20, 30), "b": (5, 75)}  # (q*, q_r*) dwóch plików sił — wartość z pliku, nie stała


def _main_run_record(arm_cfg: dict, tmp_path: Path, q_star: int, q_r_star: int, name: str) -> dict:
    """Run główny (NB201 cifar10-valid, bez `item`, bez `params.q`), b = 350, seed 122, atrapa substratu; plik sił
    bazy z podanymi q* i q_r*; zwraca utrwalony plik runu."""
    from p3net.v006.graph import save_base_strengths

    base = tmp_path / "base"
    p = H._strengths_path(base, H.NB201_TARGET)
    p.parent.mkdir(parents=True, exist_ok=True)
    save_base_strengths(H.STRENGTHS, p, target=H.NB201_TARGET, sources=H.NB201_SOURCES, q_star=q_star,
                        q_r_star=q_r_star)
    res = H._run(arm_cfg, H._space_cfg_for(H.NB201_TARGET), H.BUDGET, H.SEED, H.FakeSubstrate(), base)
    return H._persist(res, tmp_path / "raw", name, "nas_bench_201_v006")


@pytest.mark.parametrize("qf", sorted(Q_FILES))
@pytest.mark.parametrize("arm, which", [("KG", 0), ("KG-f1", 0), ("KG-f2", 0), ("weak", 0), ("bad", 0),
                                        ("KG-random", 1)])
def test_I2_28_q_from_strengths_file_without_params_q(arm, which, qf, tmp_path):
    """I2-28 (c) (§13.15: „w przeciwnym razie q* (KG, KG-f1, KG-f2, oracle-KG) albo q_r* (KG-losowy) z pliku sił”;
    runda 21: weak, bad → q*, bo zaburzają graf KG zbudowany z q*): run bez `params.q` → `"v006"["q"]` = q* (KG,
    KG-f1, KG-f2, weak, bad) albo q_r* (KG-losowy) z pliku sił; dwa pliki o różnych
    (q*, q_r*) dają różne wartości (brak stałej)."""
    cfg = H._method_cfg_for(arm)
    assert "q" not in cfg["params"]
    rec = _main_run_record(cfg, tmp_path, *Q_FILES[qf], name=f"v006_{arm.lower()}")
    assert "q" in rec["v006"]
    assert rec["v006"]["q"] == Q_FILES[qf][which]


@pytest.mark.parametrize("arm", ["V0", "V0-v005-order"])
def test_I2_28_q_none_for_arms_without_q(arm, tmp_path):
    """I2-28 (c) (§13.15 po poprawkach rund 20–21: `None` wyłącznie dla V0 i V0-v005-order): klucz `"v006"["q"]`
    obecny i równy `None` (plik sił z q* = 20, q_r* = 30 leży w bazie — nie może przeciec do rekordu)."""
    rec = _main_run_record(H._method_cfg_for(arm), tmp_path, 20, 30, name=f"v006_{arm.lower()}")
    assert "q" in rec["v006"] and rec["v006"]["q"] is None


def test_I2_28_mo_ls_file_has_no_v006_record(tmp_path):
    """I2-28 (c) po poprawce §13.15 (runda 20, Q3-48: „MO-LS: bez rekordu `"v006"`”; W-H1: `kind` spoza
    `V006_METHODS` → `run_experiment.run_single` bez zmian): plik runu MO-LS na przestrzeni v006 (b = 350, atrapa;
    plik sił z q* = 20, q_r* = 30 w bazie) nie ma klucza `"v006"`, więc ani `q`, ani q*/q_r* z pliku sił nie trafiają
    do pliku; kontrola: plik jest plikiem MO-LS (`method`, `budget`, `seed`)."""
    rec = _main_run_record(H._r5().load_method_config("v005_mo_ls"), tmp_path, 20, 30, name="v005_mo_ls")
    assert rec["method"] == "v005_mo_ls" and rec["budget"] == H.BUDGET and rec["seed"] == H.SEED
    assert "v006" not in rec


@pytest.mark.parametrize("item, arm, q", [("EX1", "KG-random", 50), ("EX2", "KG", 30), ("EX4", "KG", 10),
                                          ("EX4", "KG-random", 10)])
def test_I2_28_params_q_overrides_strengths_file(item, arm, q, tmp_path):
    """I2-28 (c) (§13.15: „`params.q`, gdy podane (EX1, EX2, EX4)”): z `params.q` rekord ma `params.q`, nie q* = 20
    ani q_r* = 30 z pliku sił bazy (`H.Q_STAR`, `H.Q_R_STAR`); każda wartość testowa ≠ q* (KG) albo q_r* (KG-losowy)
    z pliku, więc wynik rozróżnia źródło."""
    assert q != (H.Q_STAR if arm == "KG" else H.Q_R_STAR)
    res, _ = _run(item, _method(arm, q), tmp_path)
    rec = H._persist(res, tmp_path / "raw", f"v006q_{arm.lower()}", EX_CFG[item], seed=SEED_OF[item],
                     budget=B_OF[item])
    assert rec["v006"]["q"] == q


@pytest.mark.parametrize("arm, expected", [("V0", None), ("KG", 10)])
def test_I2_28_q_key_in_ex2_prefix_file(arm, expected, ex2_vs_ex4):
    """I2-28 (c) + I2-24: plik runu EX2 (prefiks 100) też ma `"v006"["q"]` — V0 → `None`, KG z `params.q = 10` → 10;
    run odniesienia b = 350 (q* = 10 z pliku sił) → 10 dla KG, `None` dla V0."""
    rec2, rec350 = ex2_vs_ex4[arm]
    assert "q" in rec2["v006"] and rec2["v006"]["q"] == expected
    assert "q" in rec350["v006"] and rec350["v006"]["q"] == expected
