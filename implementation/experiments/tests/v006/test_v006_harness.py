"""Testy poziomu 1: v006 w potoku (G4c, W-H1–W-H9, sesja 3, runda 4).

Źródła: `notes/plans/v006/g3/v006-interfaces.md` §12 (zatwierdzony 2026-11-27; W-H4 = decyzja autora z tą datą),
§2 (zdarzenia `shadow_check`, `mechanism_log`), §8 (rekord runu), §11.4–§11.6 (I-B6, I-C1, I-C3, I-L2); decyzja
autora I2-14 (wyłącznie nowe pliki). Wzorce (tylko sygnatury): `scripts/run_pipeline.py` (`Pipeline.__init__`
:469-512 — podmienialne `run_single`, `persist_run`, `load_method_config`, `load_search_space_config`,
`build_substrate`; `expand_stage`, `preflight`, `_close`), `scripts/run_experiment.py` (`run_single`, `persist_run`,
`build_substrate`, `build_search_space`, `RunResult`), `substrates/base.py` (`Substrate`, `FidelityLevel`).

Runda 5 (2026-11-27): odpowiedzi Q3-17–Q3-25 (`g4/v006-g4-answers.md` „Runda 6”) i §12.3 (I-H1–I-H4); markerów
`needs_clarification` brak.

Runda 6 (2026-11-27): §12.4 I-H5 (II-Plus: genotypy w wartościach domen), I-H6 (W-H1a), I-H7 (znaki −1/0/1
w `shadow_check`); odpowiedzi „Runda 7” (I2-15, I2-17, I2-18).

Dane: wyłącznie atrapy substratów (`FakeSubstrate`: syntetyczne cele ze sprzężonymi parami zmiennych; licznik
zapytań `query_f1` = jednostka kosztu budżetu, `base.py:41-45`). Żadnych danych instancji docelowych. Testy
z prawdziwym mostem II-Plus mają marker `iiplus_env` i nie odczytują wartości celów.
"""

from __future__ import annotations

import builtins
import importlib
import io
import json
import re
import subprocess
import zlib
from pathlib import Path

import pytest
import yaml

from substrates.base import FidelityLevel, Substrate

EXPERIMENTS = Path(__file__).resolve().parents[2]
REPO_ROOT = EXPERIMENTS.parents[1]
CONFIGS = EXPERIMENTS / "configs"
PLAN_V006 = CONFIGS / "pipeline" / "v006.yaml"
PLAN_V005 = CONFIGS / "pipeline" / "v005.yaml"

NB201_TARGET = "NB201/cifar10-valid"
IIPLUS = "NAS-HPO-Bench-II-Plus/cifar10"
NB201_SOURCES = ("NB201/cifar100", "NB201/ImageNet16-120")
BUDGET = 350
SEED = 122
STRENGTHS = {
    0: {(0, 1): 0.40, (0, 5): 0.30, (2, 3): 0.20, (1, 4): 0.05},
    1: {(1, 4): 0.50, (3, 5): 0.10},
}
Q_STAR, Q_R_STAR = 20, 30


# --- atrapy i narzędzia ------------------------------------------------------------------------------


def _h(v) -> int:
    return zlib.crc32(repr(v).encode("utf-8")) % 97


def fake_objectives(values) -> tuple[float, float]:
    """Syntetyczne cele: f1 = suma skrótów sprzężonych par zmiennych (0, 1), (2, 3), … — VIG niepusty, więc
    eLyMPuS odkrywa zależności i od 3. wywołania FIHC odpowiada z pamięci (I2-18); f2 = separowalne, w konflikcie
    z f1. Wartości bez związku z żadnym benchmarkiem."""
    values = tuple(values)
    n = len(values)
    hs = [_h((i, v)) for i, v in enumerate(values)]
    f1 = float(sum(_h((i, values[i], values[i + 1])) for i in range(0, n - 1, 2))) / n
    f2 = float(sum(97 - x for x in hs)) / n
    return (f1, f2)


class FakeSubstrate(Substrate):
    """Atrapa `Substrate` z jedną wiernością; liczy zapytania `query_f1` (koszt) i zapamiętuje odpowiedzi."""

    def __init__(self, epochs: int = 200):
        self._epochs = epochs
        self.f1_calls = 0
        self.outputs: set[tuple[float, float]] = set()
        self.closed = False

    def fidelity_ladder(self):
        return (FidelityLevel(rank=1, config={"epochs": self._epochs}),)

    def query_f1(self, genotype, fidelity):
        self.f1_calls += 1
        out = fake_objectives(tuple(genotype.values))
        self.outputs.add(out)
        return out[0]

    def analytic_f2(self, genotype):
        return fake_objectives(tuple(genotype.values))[1]

    def max_epochs(self):
        return self._epochs

    def training_seconds(self, genotype, epochs):
        return None

    def full_fidelity_metrics(self, genotype):
        return {}

    def f1_split(self):
        return "valid"

    def close(self):
        self.closed = True


class OpenRecorder:
    def __init__(self):
        self.paths: list[str] = []

    def install(self, mp):
        real = builtins.open

        def rec(file, *a, **k):
            if isinstance(file, (str, bytes, Path)):
                self.paths.append(str(Path(file).resolve()) if not isinstance(file, bytes) else str(file))
            return real(file, *a, **k)

        mp.setattr(builtins, "open", rec)
        mp.setattr(io, "open", rec)


def _load(p: Path) -> dict:
    with open(p, encoding="utf-8") as f:
        return yaml.safe_load(f)


def _space_cfg_for(instance: str) -> dict:
    """Konfiguracja przestrzeni v006 z polem `instance` (§11.4 I-C2) — tylko plik konfiguracji, bez danych."""
    found = [_load(p) for p in sorted((CONFIGS / "search_spaces").glob("*_v006.yaml"))
             if _load(p).get("instance") == instance]
    assert len(found) == 1, f"konfiguracje przestrzeni v006 z instance={instance}: {len(found)}"
    return found[0]


def _method_cfg_for(arm: str) -> dict:
    found = [_load(p) for p in sorted((CONFIGS / "methods").glob("v006_*.yaml"))
             if (_load(p).get("params") or {}).get("arm") == arm]
    assert len(found) == 1, f"konfiguracje v006 z params.arm={arm}: {len(found)}"
    return found[0]


def _iiplus_indices(values) -> tuple[int, ...]:
    """§12.4 I-H5: harness trzyma wartości domen; adapter II-Plus — indeksy 0…k−1 (`nhb2plus.DOMAINS`, D-N1)."""
    from p3net.v006.benchmarks import nhb2plus

    return tuple(nhb2plus.DOMAINS[name].index(v) for name, v in zip(nhb2plus.VARIABLES, values))


def _iiplus_value_genotype(shift: int = 0):
    """Genotyp II-Plus w wartościach domen (k-ta wartość domeny przesunięta o `shift`)."""
    from p3net.problem.genotype import Genotype
    from p3net.v006.benchmarks import nhb2plus

    vals = []
    for k, name in enumerate(nhb2plus.VARIABLES):
        dom = nhb2plus.DOMAINS[name]
        vals.append(dom[(k + shift) % len(dom)])
    return Genotype(values=tuple(vals))


def _rx():
    return importlib.import_module("scripts.run_experiment_v006")


def _r5():
    return importlib.import_module("scripts.run_experiment")


def _history(result):
    return [(tuple(o.genotype.values), tuple(o.objectives)) for o in result.state.history]


def _persist(result, tmp: Path, method: str, space: str, seed: int = SEED, budget: int = BUDGET) -> dict:
    p = _rx().persist_run_v006(result, method_name=method, search_space_name=space, budget=budget, seed=seed,
                               out_dir=tmp)
    return json.loads(Path(p).read_text(encoding="utf-8"))


def _save_strengths(path: Path, *, target: str = NB201_TARGET, sources=NB201_SOURCES):
    from p3net.v006.graph import save_base_strengths

    path.parent.mkdir(parents=True, exist_ok=True)
    save_base_strengths(STRENGTHS, path, target=target, sources=sources, q_star=Q_STAR, q_r_star=Q_R_STAR)


def _run(method_config, space_cfg, budget, seed, substrate, base_dir: Path):
    """§12.3 I-H3: `run_single_v006(..., *, substrate=None, base_dir=None)`; testy zawsze podają katalog tymczasowy,
    nic nie trafia do `results/v006/base`."""
    return _rx().run_single_v006(method_config, space_cfg, budget, seed, substrate=substrate, base_dir=base_dir)


def _strengths_path(base_dir: Path, instance: str) -> Path:
    return _rx().base_strengths_path(instance, root=base_dir)


@pytest.fixture(scope="module")
def nb201_v0_run(tmp_path_factory):
    """Jeden run V0 na NB201 cifar10-valid z atrapą substratu (b = 350, seed 122), utrwalony przez
    `persist_run_v006`; wspólny dla W-H2, W-H4, W-H8."""
    tmp = tmp_path_factory.mktemp("v0run")
    sub = FakeSubstrate(200)
    space_cfg = _space_cfg_for(NB201_TARGET)
    cfg = _method_cfg_for("V0")
    result = _run(cfg, space_cfg, BUDGET, SEED, sub, tmp / "base")
    rec = _persist(result, tmp / "raw", "v006_v0", "nb201_v006")
    return {"result": result, "record": rec, "substrate": sub, "space_cfg": space_cfg, "cfg": cfg, "tmp": tmp}


# --- W-H1 --------------------------------------------------------------------------------------------


def test_W_H1_v006_kinds_go_through_build_v006_method(nb201_v0_run):
    """W-H1 (W-C3, I-C1; §12.3 I-H2: `run_experiment_v006.V006_METHODS is methods.v006_adapter.V006_METHODS`):
    `kind ∈ V006_METHODS` idzie przez `build_v006_method` — metoda runu ma `config()`
    ramienia v006 (`arm`, `seed`, `space`, `dataset`); każdy `kind` plików `configs/methods/v006_*.yaml` jest
    w `V006_METHODS`, a `kind` MO-LS v005 — nie. Jedyny wyjątek: plik `v006_p3net_gate_q.yaml` (bramka, I-D41 §13.24;
    Q3-64, R13)."""
    rx = _rx()
    from methods import v006_adapter

    assert rx.V006_METHODS is v006_adapter.V006_METHODS  # §12.3 I-H2
    by_file = {p.name: _load(p)["method"] for p in (CONFIGS / "methods").glob("v006_*.yaml")}
    by_file.pop("v006_p3net_gate_q.yaml", None)  # R13, Q3-64: metoda obok V006_METHODS (I-D41)
    kinds = set(by_file.values())
    assert kinds and kinds <= set(rx.V006_METHODS), kinds - set(rx.V006_METHODS)
    assert _load(CONFIGS / "methods" / "v005_mo_ls.yaml")["method"] not in set(rx.V006_METHODS)
    conf = nb201_v0_run["result"].method.config()
    assert conf["arm"] == "V0" and conf["seed"] == SEED
    assert conf["space"] == "NB201" and conf["dataset"] == "cifar10-valid"


@pytest.mark.parametrize("method", ["v005_mo_ls", "v005_random_search"])
def test_W_H1_other_kinds_identical_to_run_experiment(method, tmp_path):
    """W-H1 (W-C3; G2-D1 (i)): inny `kind` (MO-LS i reszta v005) → `run_experiment.run_single` bez zmian:
    ten sam seed daje identyczną historię i liczbę ewaluacji jak wywołanie `run_experiment.run_single` wprost
    (dwie niezależne atrapy substratu, b = 40); plik sił nie jest potrzebny."""
    mcfg = _r5().load_method_config(method)
    scfg = _space_cfg_for(NB201_TARGET)
    a = _run(mcfg, scfg, 40, SEED, FakeSubstrate(), tmp_path / "base_missing")
    b = _r5().run_single(mcfg, scfg, 40, SEED, substrate=FakeSubstrate())
    assert a.state.evaluations_used == b.state.evaluations_used
    assert _history(a) == _history(b)


def _nb201_source_space_cfg() -> dict:
    """Konfiguracja przestrzeni v006 źródła NB201 (pola robocze I2-16: `dataset`, `source_seed`) zbudowana z konfiguracji
    przestrzeni v005 NB201 — ta sama przestrzeń genotypów; substrat i tak podaje atrapa (bez danych)."""
    cfg = dict(_r5().load_search_space_config("nas_bench_201_v005"))
    cfg.update({"substrate": "nb201_source", "dataset": "cifar100", "source_seed": 777, "instance": "NB201/cifar100"})
    return cfg


@pytest.mark.parametrize("seed", [122, 7])
def test_W_H1a_v006_loop_equals_run_single_for_mo_ls(seed, tmp_path):
    """W-H1a (§12.4 I-H6, I2-17): MO-LS na przestrzeni v006 idzie przez `run_experiment.build_method` i pętlę jak
    `run_single` (bez delegacji do `run_experiment.run_single`); na tej samej przestrzeni genotypów co v005 (NB201)
    i tym samym seedzie daje historię i liczbę ewaluacji identyczne z `run_experiment.run_single` na konfiguracji
    v005 (dwie niezależne atrapy substratu, b = 40)."""
    r5 = _r5()
    mcfg = r5.load_method_config("v005_mo_ls")

    def forbidden(*a, **k):
        raise AssertionError("przestrzeń v006: MO-LS nie może iść przez run_experiment.run_single (I-H6)")

    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(r5, "run_single", forbidden)
        a = _run(mcfg, _nb201_source_space_cfg(), 40, seed, FakeSubstrate(), tmp_path / "base")
    b = r5.run_single(mcfg, r5.load_search_space_config("nas_bench_201_v005"), 40, seed, substrate=FakeSubstrate())
    assert a.state.evaluations_used == b.state.evaluations_used
    assert _history(a) == _history(b)


# --- W-H2 --------------------------------------------------------------------------------------------


def test_W_H2_run_file_has_v006_key_with_section8_fields(nb201_v0_run):
    """W-H2 (§8, I-L2, I1-11): plik runu ma klucz `"v006"` z polami `arm`, `graph_hash`, `mechanism_log`,
    `shadow`, `final_vig`; poza II-Plus `final_vig.functional_duplicates` = `None`."""
    v = nb201_v0_run["record"]["v006"]
    for k in ("arm", "graph_hash", "mechanism_log", "shadow", "final_vig"):
        assert k in v, k
    assert v["arm"] == "V0"
    assert isinstance(v["mechanism_log"], list) and v["mechanism_log"]
    assert "functional_duplicates" in v["final_vig"] and v["final_vig"]["functional_duplicates"] is None


def test_W_H2_v006_key_equals_run_record(nb201_v0_run):
    """W-H2 (§12.1: `persist_run_v006` = `persist_run` + klucz `"v006"` = `run_record(...)`): `graph_hash` i `arm`
    w pliku = wartości `run_record(config, method, state)` dla tego runu; reszta pliku = `persist_run`."""
    from p3net.v006.arms import run_record

    res = nb201_v0_run["result"]
    expected = run_record(res.method.config(), res.method, res.state)
    v = nb201_v0_run["record"]["v006"]
    assert v["graph_hash"] == expected["graph_hash"]
    assert v["arm"] == expected["arm"]
    v005_file = _r5().persist_run(res, method_name="v006_v0", search_space_name="nb201_v006", budget=BUDGET,
                                  seed=SEED, out_dir=nb201_v0_run["tmp"] / "raw_v005")
    plain = json.loads(Path(v005_file).read_text(encoding="utf-8"))
    assert set(nb201_v0_run["record"]) - {"v006"} == set(plain)


@pytest.mark.iiplus_env
def test_W_H2_iiplus_functional_duplicates_from_functional_key(tmp_path):
    """W-H2 (I-L2, §11.5: `functional_duplicates` = liczba ewaluacji, których `functional_key` wystąpił wcześniej
    w historii runu): na II-Plus pole jest liczbą całkowitą równą liczbie policzonej z `nhb2plus.functional_key`
    na historii runu (historia w wartościach domen, przetłumaczona na indeksy adaptera — I-H5). Atrapa substratu —
    żadnych wartości celów II-Plus."""
    from p3net.v006.benchmarks import nhb2plus

    result = _run(_method_cfg_for("V0"), _space_cfg_for(IIPLUS), BUDGET, SEED, FakeSubstrate(12), tmp_path / "base")
    rec = _persist(result, tmp_path / "raw", "v006_v0", "nas_hpo_bench_ii_plus_v006")
    from p3net.problem.genotype import Genotype

    # historia harnessu = wartości domen (I-H5); functional_key działa na genotypie adaptera (indeksy)
    keys = [nhb2plus.functional_key(Genotype(values=_iiplus_indices(o.genotype.values)))
            for o in result.state.history]
    expected = sum(1 for i, k in enumerate(keys) if k in keys[:i])
    got = rec["v006"]["final_vig"]["functional_duplicates"]
    assert isinstance(got, int) and not isinstance(got, bool)
    assert got == expected


# --- W-H3 --------------------------------------------------------------------------------------------


def test_W_H3_base_strengths_path_naming():
    """§12.1: `base_strengths_path(instance, *, root=BASE_DIR)` = `root / "<przestrzeń>__<zbiór>.json"`;
    `BASE_DIR` = `results/v006/base`."""
    rx = _rx()
    root = Path("X:/r")
    assert rx.base_strengths_path(NB201_TARGET, root=root) == root / "NB201__cifar10-valid.json"
    assert rx.base_strengths_path(IIPLUS, root=root) == root / "NAS-HPO-Bench-II-Plus__cifar10.json"
    assert Path(rx.BASE_DIR).parts[-3:] == ("results", "v006", "base")


@pytest.mark.parametrize("case", ["missing", "other_target", "bad_hash"])
def test_W_H3_graph_arm_bad_strengths_file_refused_before_first_evaluation(case, tmp_path):
    """W-H3 (I-B6, Q3-11, G1-T6; §12.3 I-H3): ramię grafowe czyta plik sił z
    `base_strengths_path(instance, root=base_dir)`; brak pliku,
    plik innego celu albo zły hash → `ValueError` **przed pierwszą ewaluacją** (atrapa: 0 zapytań)."""
    base = tmp_path / "base"
    p = _strengths_path(base, NB201_TARGET)
    if case == "other_target":
        _save_strengths(p, target="JAHS-Bench-201/cifar10",
                        sources=("JAHS-Bench-201/colorectal", "JAHS-Bench-201/fashion"))
    elif case == "bad_hash":
        _save_strengths(p)
        doc = json.loads(p.read_text(encoding="utf-8"))
        doc["strengths"]["f1"][0][2] = float(doc["strengths"]["f1"][0][2]) + 0.123
        p.write_text(json.dumps(doc), encoding="utf-8")
    sub = FakeSubstrate()
    with pytest.raises(ValueError):
        _run(_method_cfg_for("KG"), _space_cfg_for(NB201_TARGET), BUDGET, SEED, sub, base)
    assert sub.f1_calls == 0, f"{sub.f1_calls} ewaluacji przed odmową"


def test_W_H3_graph_arm_reads_file_from_base_strengths_path(tmp_path):
    """W-H3, kontrola: poprawny plik sił pod `base_strengths_path(NB201/cifar10-valid)` jest otwierany i run KG
    przechodzi (odmowa wyżej nie jest odmową wszystkiego); `config()` = `arm_config` z sił pliku."""
    from p3net.v006.arms import arm_config

    base = tmp_path / "base"
    p = _strengths_path(base, NB201_TARGET)
    _save_strengths(p)
    rec = OpenRecorder()
    with pytest.MonkeyPatch.context() as mp:
        rec.install(mp)
        result = _run(_method_cfg_for("KG"), _space_cfg_for(NB201_TARGET), BUDGET, SEED, FakeSubstrate(), base)
    assert str(p.resolve()) in rec.paths
    assert result.method.config() == arm_config("KG", "NB201", dataset="cifar10-valid", q_star=Q_STAR,
                                                q_r_star=Q_R_STAR, seed=SEED, base_strengths=STRENGTHS)


@pytest.mark.parametrize("method", ["V0", "v005_mo_ls"])
def test_W_H3_v0_and_mo_ls_do_not_read_strengths_file(method, tmp_path):
    """W-H3: V0 i MO-LS pliku sił nie czytają — przy uszkodzonym pliku pod `base_strengths_path` run przechodzi,
    a plik nie jest otwierany."""
    base = tmp_path / "base"
    p = _strengths_path(base, NB201_TARGET)
    p.parent.mkdir(parents=True)
    p.write_text("{ to nie jest JSON", encoding="utf-8")
    mcfg = _method_cfg_for("V0") if method == "V0" else _r5().load_method_config(method)
    budget = BUDGET if method == "V0" else 40
    rec = OpenRecorder()
    with pytest.MonkeyPatch.context() as mp:
        rec.install(mp)
        _run(mcfg, _space_cfg_for(NB201_TARGET), budget, SEED, FakeSubstrate(), base)
    assert str(p.resolve()) not in rec.paths


# --- W-H4 --------------------------------------------------------------------------------------------


def _shadow_events(v006: dict) -> list[dict]:
    return [e for e in v006["mechanism_log"] if e.get("event") == "shadow_check"]


def test_W_H4_shadow_outside_budget_and_counted(nb201_v0_run):
    """W-H4 (W-G14, I-C3; §12.5, I2-21): przy `shadow ≠ "off"` (NB201: `"all"`, I-S8) ewaluacje cieniowe nie liczą
    się do budżetu ani historii: `evaluations_used ≤ b`, historia ma `evaluations_used` wpisów;
    `"v006"["shadow_checks"]` = liczba zdarzeń `shadow_check` w `mechanism_log`; `"v006"["shadow_evaluations"]` =
    zapytania substratu wykonane przez cień — co najmniej jedno na sprawdzenie (czasem dwa: x i kandydat, gdy x
    przyjęto z odpowiedzi z pamięci; „Runda 9”, Q3-27)."""
    res, rec, sub = nb201_v0_run["result"], nb201_v0_run["record"], nb201_v0_run["substrate"]
    v = rec["v006"]
    assert v["shadow"] != "off"
    n_checks, n_evals = v["shadow_checks"], v["shadow_evaluations"]
    for x in (n_checks, n_evals):
        assert isinstance(x, int) and not isinstance(x, bool)
    assert n_checks == len(_shadow_events(v))
    assert n_checks <= n_evals <= 2 * n_checks
    assert res.state.evaluations_used <= BUDGET
    assert len(res.state.history) == res.state.evaluations_used


def test_W_H4_substrate_queries_fully_accounted(nb201_v0_run):
    """W-H4 (§12.5; Q3-27 (a)): bilans ścisły — każde zapytanie substratu (`base.py:41-45`: `query_f1` = jednostka
    kosztu) jest albo ewaluacją runu, albo zapytaniem cienia: zapytania = `evaluations_used` + `shadow_evaluations`.
    Gdyby cień zużywał budżet, zapytań byłoby tyle co `evaluations_used`; gdyby licznik pomijał zapytania cienia —
    więcej niż suma (pomiar przed poprawką: 574 vs 350 + 176)."""
    res, rec, sub = nb201_v0_run["result"], nb201_v0_run["record"], nb201_v0_run["substrate"]
    assert sub.f1_calls == res.state.evaluations_used + rec["v006"]["shadow_evaluations"]


def test_W_H4_shadow_answers_are_comparison_signs(nb201_v0_run):
    """W-H4 (§12.4 I-H7, I2-18): `true_answer` zdarzenia `shadow_check` ma ten sam typ co `answer_from_memory` —
    wynik porównania −1 / 0 / 1 (liczba całkowita, nie `bool`, nie wektor celów); porównywane są znaki, nie cele."""
    events = _shadow_events(nb201_v0_run["record"]["v006"])
    assert events, "brak zdarzeń shadow_check (zob. strażnik W-H4)"
    for e in events:
        for k in ("true_answer", "answer_from_memory"):
            x = e[k]
            assert isinstance(x, int) and not isinstance(x, bool) and x in (-1, 0, 1), (k, e)


def test_W_H4_shadow_queries_hit_the_run_substrate(nb201_v0_run):
    """W-H4: `shadow_objective` = prawdziwe cele z **tego samego** substratu — przy ≥ 1 ewaluacji cieniowej atrapa
    runu dostała więcej zapytań niż `evaluations_used` (odpowiedzi cieniowe nie pochodzą z innego źródła)."""
    res, rec, sub = nb201_v0_run["result"], nb201_v0_run["record"], nb201_v0_run["substrate"]
    assert rec["v006"]["shadow_evaluations"] > 0
    assert sub.f1_calls > res.state.evaluations_used


def test_W_H4_shadow_actually_runs_on_coupled_problem(nb201_v0_run):
    """W-H4, strażnik „test byłby pusty” (Q3-25, I2-18): na atrapie ze sprzężonymi parami (VIG niepusty → od 3.
    wywołania FIHC odpowiedzi z pamięci) przy `shadow = "all"`, b = 350 (jak runy główne), seed 122 jest co najmniej
    jedna ewaluacja cieniowa — inaczej testy W-H4 wyżej przechodzą przy zerze. Sonda 2026-11-27 (atrapa, seedy
    122–124): 176 / 224 / 86 ewaluacji cieniowych; na atrapie separowalnej 0."""
    assert nb201_v0_run["record"]["v006"]["shadow_evaluations"] > 0


# --- W-H5 --------------------------------------------------------------------------------------------


class FakeNB201Inner:
    """Atrapa `NB201SourceSubstrate` (interfejs §11.1: `query`, `instance_name`)."""

    def __init__(self):
        self.calls = 0

    def query(self, g):
        self.calls += 1
        return fake_objectives(tuple(g.values))

    def instance_name(self):
        return "NB201/cifar100"


class FakeIIPlusInner:
    """Atrapa `NHB2PlusSubstrate` (interfejs §5, I-N2: `objectives`, `space`, `close`, `bridge_pid`); rejestruje
    genotypy, które dostaje (poziom adaptera = indeksy, I-H5)."""

    def __init__(self):
        self.closed = False
        self.received = []

    def objectives(self, g):
        self.received.append(tuple(g.values))
        return fake_objectives(tuple(g.values))

    def close(self):
        self.closed = True

    def bridge_pid(self):
        return None if self.closed else 4242


def _g(n):
    from p3net.problem.genotype import Genotype

    return Genotype(values=tuple(i % 3 for i in range(n)))


def test_W_H5_nb201_wrapper_is_single_fidelity_substrate():
    """W-H5 (W-B2): `NB201SourceHarnessSubstrate` spełnia `Substrate`: jedna wierność, `max_epochs()` = 200,
    `objectives(g)` = `query(g)` adaptera źródeł (f1, f2), `query_f1` / `analytic_f2` = składowe."""
    from substrates.v006_substrates import NB201SourceHarnessSubstrate

    inner = FakeNB201Inner()
    w = NB201SourceHarnessSubstrate(inner)
    assert isinstance(w, Substrate)
    ladder = w.fidelity_ladder()
    assert len(ladder) == 1
    assert w.max_epochs() == 200
    g = _g(6)
    assert tuple(w.objectives(g)) == fake_objectives(g.values)
    assert w.query_f1(g, ladder[-1]) == fake_objectives(g.values)[0]
    assert w.analytic_f2(g) == fake_objectives(g.values)[1]


def test_W_H5_iiplus_wrapper_single_fidelity_and_closed_by_pipeline():
    """W-H5 (W-N9; §12.4 I-H5): `NHB2PlusHarnessSubstrate` spełnia `Substrate` (jedna wierność, `max_epochs()` = 12);
    dostaje genotyp w wartościach domen i przekazuje adapterowi indeksy (`nhb2plus.DOMAINS`); `close()` zamyka most
    adaptera, także przez `_close` potoku (`run_pipeline._close`)."""
    from scripts import run_pipeline
    from substrates.v006_substrates import NHB2PlusHarnessSubstrate

    inner = FakeIIPlusInner()
    w = NHB2PlusHarnessSubstrate(inner)
    assert isinstance(w, Substrate)
    assert len(w.fidelity_ladder()) == 1
    assert w.max_epochs() == 12
    for shift in (0, 1, 2):
        g = _iiplus_value_genotype(shift)
        idx = _iiplus_indices(g.values)
        assert tuple(w.objectives(g)) == fake_objectives(idx)
        assert inner.received[-1] == idx
    run_pipeline._close(w)
    assert inner.closed


@pytest.mark.iiplus_env
def test_W_H5_iiplus_one_bridge_per_process_closed_at_end():
    """W-H5 (W-N9; §12.2: most II-Plus jeden na proces wykonawcy, zamykany na końcu): substrat z
    `build_substrate_v006` (konfiguracja II-Plus) jest nakładką `Substrate` z działającym mostem (`bridge_pid()`
    ≠ `None`); drugie wywołanie w tym samym procesie używa tego samego mostu; `_close` potoku zamyka most
    (`bridge_pid()` = `None`). Żadnych wartości celów."""
    from scripts import run_pipeline
    from substrates.v006_substrates import NHB2PlusHarnessSubstrate

    cfg = _space_cfg_for(IIPLUS)
    a = _rx().build_substrate_v006(cfg)
    try:
        assert isinstance(a, NHB2PlusHarnessSubstrate) and isinstance(a, Substrate)
        assert a.max_epochs() == 12 and len(a.fidelity_ladder()) == 1
        pid = a.bridge_pid()
        assert pid is not None
        b = _rx().build_substrate_v006(cfg)
        assert b.bridge_pid() == pid
    finally:
        run_pipeline._close(a)
    assert a.bridge_pid() is None


# --- W-H6 --------------------------------------------------------------------------------------------


def _v005_space_cfgs() -> dict[str, dict]:
    names = _load(PLAN_V005)["search_spaces"]
    return {n: _r5().load_search_space_config(n) for n in names}


def test_W_H6_search_space_v005_configs_unchanged():
    """W-H6 (R2-D17, duch): `build_search_space_v006` dla 9 konfiguracji przestrzeni v005 daje to samo co
    `run_experiment.build_search_space` (bez odczytu danych benchmarków)."""
    rx, r5 = _rx(), _r5()
    for name, cfg in _v005_space_cfgs().items():
        ref, ref2 = r5.build_search_space(cfg), r5.build_search_space(cfg)
        got = rx.build_search_space_v006(cfg)
        if ref == ref2:
            assert got == ref, name
        else:  # obiekty tworzone na nowo przy każdym wywołaniu: porównanie struktury
            assert type(got) is type(ref) and repr(got) == repr(ref), name


def test_W_H6_substrate_v005_configs_delegate_to_run_experiment(monkeypatch):
    """W-H6 (§12.1: „nieznane v006 → `run_experiment.build_substrate`”): dla 9 konfiguracji v005
    `build_substrate_v006` zwraca dokładnie obiekt z `run_experiment.build_substrate` (podmienionego atrapą, żeby
    nie budować prawdziwych substratów v005)."""
    calls = []

    def fake_build(cfg):
        calls.append(cfg)
        return ("sentinel", id(cfg))

    monkeypatch.setattr(_r5(), "build_substrate", fake_build)
    for name, cfg in _v005_space_cfgs().items():
        assert _rx().build_substrate_v006(cfg) == ("sentinel", id(cfg)), name
    assert len(calls) == 9


def test_W_H6_v006_substrate_registry():
    """§12.1: `V006_SUBSTRATES` = rejestr pola `substrate` konfiguracji v006: `"nb201_source"`, `"nhb2plus"`;
    żadna nazwa substratu v005 nie jest w nim przesłonięta."""
    rx = _rx()
    assert set(rx.V006_SUBSTRATES) == {"nb201_source", "nhb2plus"}
    v005_substrates = {c.get("substrate") for c in _v005_space_cfgs().values()}
    assert not (set(rx.V006_SUBSTRATES) & v005_substrates)


# --- W-H7 --------------------------------------------------------------------------------------------


def test_W_H7_expanded_main_points_4740():
    """W-H7 (W-C6; G4d W-D7: + 120 runów KG-f1 / KG-f2): rozwinięcie etapów siatki planu `v006.yaml`
    (`run_pipeline.load_plan` + `expand_stage`, bez obliczeń) daje dokładnie 4 740 różnych punktów."""
    from scripts import run_pipeline

    plan = run_pipeline.load_plan(PLAN_V006)
    pts = set()
    for st in plan["stages"]:
        if st.get("kind", "grid") == "grid":
            pts |= {(p.method, p.search_space, p.budget, p.seed) for p in run_pipeline.expand_stage(st)}
    assert len(pts) == 4740


def test_W_H7_dry_run_computes_nothing(tmp_path):
    """W-H7 (§12.3: `--dry-run` nie zapisuje manifestu, jak `run_pipeline.py:1316-1318`): `run_pipeline_v006 --plan
    v006.yaml --dry-run` kończy się kodem 0 i nic nie liczy — brak plików runów i brak `manifest.json`."""
    from scripts import run_pipeline_v006

    root = tmp_path / "run_root"
    rc = run_pipeline_v006.main(["--plan", str(PLAN_V006), "--run-root", str(root), "--dry-run", "--allow-dirty"])
    assert rc == 0
    raw = root / "raw"
    assert not raw.exists() or not any(raw.iterdir()), "dry-run zapisał pliki runów"
    assert not (root / "manifest.json").exists()


def test_W_H7_manifest_hashes_cover_new_configs():
    """W-H7 (`run_pipeline.py:312-344`; odpowiedź Q3-24): `config_hashes` dla punktów planu `v006.yaml` (ścieżki
    `configs/methods/<m>.yaml`, `configs/search_spaces/<s>.yaml`, jak wykonawca potoku) obejmuje każdą metodę
    i przestrzeń planu, w tym nowe pliki v006, z hashem bajtów pliku; `build_manifest` przenosi je do manifestu."""
    from scripts import run_pipeline

    plan = run_pipeline.load_plan(PLAN_V006)
    pts = [p for st in plan["stages"] if st.get("kind", "grid") == "grid" for p in run_pipeline.expand_stage(st)]
    hashes = run_pipeline.config_hashes(
        pts,
        method_path=lambda m: CONFIGS / "methods" / f"{m}.yaml",
        search_space_path=lambda s: CONFIGS / "search_spaces" / f"{s}.yaml",
    )
    methods = {p.method for p in pts}
    spaces = {p.search_space for p in pts}
    assert any(m.startswith("v006_") for m in methods) and any(s.endswith("_v006") for s in spaces)
    for m in methods:
        f = CONFIGS / "methods" / f"{m}.yaml"
        assert hashes[f"methods/{m}"] == run_pipeline._sha256_bytes(f.read_bytes()), m
    for s in spaces:
        f = CONFIGS / "search_spaces" / f"{s}.yaml"
        assert hashes[f"search_spaces/{s}"] == run_pipeline._sha256_bytes(f.read_bytes()), s
    manifest = run_pipeline.build_manifest(plan_path=PLAN_V006, fingerprint={"commit": "test"}, hashes=hashes)
    assert manifest["config_hashes"] == hashes


def test_W_H7_pipeline_v006_main_signature():
    """§12.1: `run_pipeline_v006.main(argv=None) -> int` — te same argumenty co `run_pipeline.main`; domyślny plan
    = `configs/pipeline/v006.yaml` (`--help` wymienia te same opcje co `run_pipeline.py --help`)."""
    import inspect

    from scripts import run_pipeline_v006

    assert list(inspect.signature(run_pipeline_v006.main).parameters) == ["argv"]
    py = str(EXPERIMENTS / ".venv" / "Scripts" / "python.exe")
    py = py if Path(py).exists() else "python"

    def opts(script):
        out = subprocess.run([py, str(EXPERIMENTS / "scripts" / script), "--help"], cwd=EXPERIMENTS,
                             capture_output=True, text=True, encoding="utf-8").stdout
        return set(re.findall(r"(--[a-z][a-z-]+)", out))

    assert opts("run_pipeline_v006.py") == opts("run_pipeline.py")
    assert Path(getattr(run_pipeline_v006, "DEFAULT_PLAN")).resolve() == PLAN_V006.resolve()


# --- W-H8 --------------------------------------------------------------------------------------------

def test_W_H8_same_point_twice_identical_history_and_v006_key(nb201_v0_run, tmp_path):
    """W-H8 (§12.3 I-H4; odpowiedź Q3-22): ten sam punkt (V0, NB201 cifar10-valid, b = 350, seed 122) uruchomiony
    drugi raz daje identyczną historię (kolejne genotypy i cele, liczba ewaluacji) i identyczny klucz `"v006"`
    pliku runu; reszta pliku (zasoby, czasy) poza W-H8."""
    result = _run(nb201_v0_run["cfg"], nb201_v0_run["space_cfg"], BUDGET, SEED, FakeSubstrate(200),
                  tmp_path / "base")
    assert _history(result) == _history(nb201_v0_run["result"])
    assert result.state.evaluations_used == nb201_v0_run["result"].state.evaluations_used
    rec2 = _persist(result, tmp_path / "raw", "v006_v0", "nb201_v006")
    assert rec2["v006"] == nb201_v0_run["record"]["v006"]


# --- W-H9 --------------------------------------------------------------------------------------------


W_H9_BASE = "f6925d70b"  # zamknięcie v005 (R9-I, decyzja autora 2026-11-30)
W_H9_DIRS = tuple(f"implementation/experiments/{d}"
                  for d in ("scripts", "substrates", "methods", "configs", "measurement", "analysis_v005"))


def _git(*args, repo: Path = REPO_ROOT) -> str:
    proc = subprocess.run(["git", "-C", str(repo), "-c", "core.quotePath=false", *args], capture_output=True,
                          text=True, encoding="utf-8")
    assert proc.returncode == 0, proc.stderr
    return proc.stdout


def _changed_since(repo: Path, base: str) -> list[str]:
    """Pliki z `W_H9_DIRS` istniejące w commicie `base`, zmienione albo usunięte w drzewie roboczym względem `base`
    (także po commicie). Każdy stan poza `A` (plik nowszy od `base`); `--no-renames`: przeniesienie = usunięcie."""
    out = _git("diff", "--no-renames", "--name-only", "--diff-filter=a", base, "--", *W_H9_DIRS, repo=repo)
    return sorted(out.splitlines())


def test_W_H9_files_of_v005_unchanged_since_f6925d70b():
    """W-H9 (§13.21 I2-34, R9-I; uzupełnia I2-14, zastępuje Q3-23): w 6 katalogach `implementation/experiments/` żaden
    plik istniejący w `f6925d70b` nie jest zmieniony ani usunięty w drzewie roboczym względem tego commitu; pliki
    nowsze nie podlegają. Każdy z 6 katalogów ma w tym commicie pliki (inaczej test byłby pusty)."""
    for d in W_H9_DIRS:
        assert _git("ls-tree", "-r", "--name-only", W_H9_BASE, "--", d).split(), d
    assert _changed_since(REPO_ROOT, W_H9_BASE) == []


def _commit_all(repo: Path) -> None:
    _git("add", "-A", repo=repo)
    _git("commit", "-q", "-m", "c", repo=repo)


@pytest.fixture
def w_h9_repo(tmp_path):
    """Tymczasowe repo: commit bazowy z dwoma plikami w każdym z 6 katalogów, potem commit z plikiem nowszym
    (`new.py`) w każdym katalogu; czyste drzewo. Zwraca (repo, sha commitu bazowego)."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git("init", "-q", repo=repo)
    for k, v in (("user.name", "t"), ("user.email", "t@example.invalid"), ("commit.gpgsign", "false"),
                 ("core.autocrlf", "false")):
        _git("config", k, v, repo=repo)
    for names in (("a.py", "sub/b.py"), ("new.py",)):
        for d in W_H9_DIRS:
            for n in names:
                p = repo / d / n
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(f"x = '{d}/{n}'\n", encoding="utf-8")
        _commit_all(repo)
    return repo, _git("rev-parse", "HEAD~1", repo=repo).strip()


@pytest.mark.parametrize("committed", [False, True], ids=["worktree", "committed"])
@pytest.mark.parametrize("change", ["modified", "deleted", "moved"])
@pytest.mark.parametrize("d", W_H9_DIRS)
def test_W_H9_negative_control_base_file_change_detected(d, change, committed, w_h9_repo):
    """W-H9, kontrola negatywna (§13.21): zmieniony, usunięty albo przeniesiony plik z commitu bazowego jest wykryty —
    w drzewie roboczym i po commicie (zatwierdzonej zmiany dawny `git diff` względem HEAD nie wykrywał)."""
    repo, base = w_h9_repo
    p = repo / d / "sub" / "b.py"
    if change == "modified":
        p.write_text("x = 2\n", encoding="utf-8")
    elif change == "deleted":
        p.unlink()
    else:
        p.rename(repo / d / "moved.py")
    if committed:
        _commit_all(repo)
    assert _changed_since(repo, base) == [f"{d}/sub/b.py"]


@pytest.mark.parametrize("committed", [False, True], ids=["worktree", "committed"])
@pytest.mark.parametrize("change", ["newer_modified", "newer_deleted", "brand_new", "outside_dirs"])
def test_W_H9_negative_control_newer_files_not_detected(change, committed, w_h9_repo):
    """W-H9, kontrola odwrotna (§13.21: „pliki nowsze nie podlegają”): zmiana albo usunięcie pliku nowszego od commitu
    bazowego, całkiem nowy plik i plik poza 6 katalogami nie są zgłaszane."""
    repo, base = w_h9_repo
    if change == "outside_dirs":
        p = repo / "implementation/experiments/tests/t.py"
        p.parent.mkdir(parents=True)
        p.write_text("x = 1\n", encoding="utf-8")
    for d in W_H9_DIRS:
        if change == "newer_modified":
            (repo / d / "new.py").write_text("x = 3\n", encoding="utf-8")
        elif change == "newer_deleted":
            (repo / d / "new.py").unlink()
        elif change == "brand_new":
            (repo / d / "brand_new.py").write_text("x = 4\n", encoding="utf-8")
    if committed:
        _commit_all(repo)
    assert _changed_since(repo, base) == []


def test_W_H9_new_files_exist_and_untouched_registries():
    """W-H9 / §12.1: trzy nowe pliki istnieją; zamknięte rejestry `run_experiment.py` (`:58`, `:98-112`) nie
    zostały rozszerzone o v006 (v006 idzie przez nowe pliki)."""
    for rel in ("substrates/v006_substrates.py", "scripts/run_experiment_v006.py", "scripts/run_pipeline_v006.py"):
        assert (EXPERIMENTS / rel).exists(), rel
    r5 = _r5()
    assert not ({"nb201_source", "nhb2plus"} & set(getattr(r5, "_SUBSTRATE_BUILDERS", {})))
