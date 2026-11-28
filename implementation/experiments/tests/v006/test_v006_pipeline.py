"""Testy poziomu 1: most potoku v006 i plan `configs/pipeline/v006.yaml` (W-C1–W-C7, sesja 3, runda 2).

Źródła: `notes/plans/v006/g3/v006-interfaces.md` §11.2–§11.4 (W-C1–W-C7; runda G4-1: I-B4, I-C1, I-C2), §3
(`arm_config`, `ARMS`), §8 (rekord runu: `arm`, `graph_hash`), §10 I-S1, I-S7, I-S10; karta grafu
`notes/plans/v006/v006-sources/elympus-domain-graph.md` §2 (ramiona, przestrzenie, 4 620 runów); rejestry G1 (G1-T6,
G1-V3, G1-V11, G1-10, R2-D17) i G2 (G2-D1); odpowiedzi `notes/plans/v006/g4/v006-g4-answers.md` („Autor testów
sesji 3”, Q3-07–Q3-11).

Plan jest sprawdzany parserem YAML (`yaml.safe_load`), bez uruchamiania potoku. Konsument planu:
`scripts/run_pipeline.py` (bez zmian) — klucze `name`, `search_spaces`, `budgets`, `method_groups`, `parallel`,
`stages` (`kind`, `methods`, `search_spaces`, `budgets`, `seeds: {from, to}`, `determinism`).

Instancja przestrzeni = pole `instance` (`"<przestrzeń>/<zbiór>"`, I-S7) pliku `configs/search_spaces/<nazwa>.yaml`
(§11.4 I-C2). Ramię metody = `params.arm` jej pliku `configs/methods/<nazwa>.yaml` (I-C2); MO-LS = konfiguracja
równa `v005_mo_ls.yaml` z `c674c91e` (W-C3, G2-D1).
"""

from __future__ import annotations

import functools
import subprocess
from pathlib import Path

import pytest
import yaml

EXPERIMENTS = Path(__file__).resolve().parents[2]
REPO_ROOT = EXPERIMENTS.parents[1]
CONFIGS = EXPERIMENTS / "configs"
PLAN_V006 = CONFIGS / "pipeline" / "v006.yaml"
LIB_TESTS = EXPERIMENTS.parent / "lib" / "tests"
FROZEN_COMMIT = "c674c91e"

ARMS = ("V0", "V0-v005-order", "KG", "KG-random", "weak", "bad", "oracle-KG", "MO-LS", "KG-f1", "KG-f2")
ARMS_ON_10 = {"V0", "KG", "KG-random", "oracle-KG", "MO-LS"}
ARMS_ON_9 = {"V0-v005-order", "weak", "bad"}
ARMS_NB201_ONLY = {"KG-f1", "KG-f2"}  # §13.1 I-D7, R4 S22: tylko NB201/cifar10-valid
TEST_SEEDS = list(range(122, 182))
DEV_SEEDS = set(range(1, 61))
IIPLUS = "NAS-HPO-Bench-II-Plus/cifar10"
# karta grafu §2 / W-C4: 10 instancji docelowych; nazwy wg I-S7 (§10, runda 3)
TARGET_INSTANCES = {
    "NB201/cifar10-valid",
    "JAHS-Bench-201/cifar10",
    "JAHS-Bench-201/colorectal",
    "JAHS-Bench-201/fashion",
    "FCNet/protein",
    "FCNet/slice",
    "FCNet/naval",
    "FCNet/parkinsons",
    "NAS-HPO-Bench-II/cifar10",
    IIPLUS,
}
# instancje źródłowe (rejestr „Źródło → cel”: G1-O6, G1-15) i NB201 cifar10 („Wykluczone wszędzie”)
FORBIDDEN_INSTANCES = {"NB201/cifar100", "NB201/ImageNet16-120", "NB201/cifar10", "G1-15/cifar100"}
SOURCE_DATASETS = {"cifar100", "ImageNet16-120"}


# --- narzędzia ---------------------------------------------------------------------------------------


def _load(path: Path) -> dict:
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def _flatten(x) -> list:
    if isinstance(x, (list, tuple)):
        out = []
        for e in x:
            out.extend(_flatten(e))
        return out
    return [x]


def _seeds(spec) -> list[int]:
    if isinstance(spec, dict):
        return list(range(int(spec["from"]), int(spec["to"]) + 1))
    return [int(s) for s in _flatten(spec)]


@functools.lru_cache(maxsize=None)
def _space_cfg(name: str) -> dict:
    p = CONFIGS / "search_spaces" / f"{name}.yaml"
    assert p.exists(), f"brak pliku przestrzeni {p}"
    return _load(p)


def _instance(name: str) -> str:
    inst = _space_cfg(name).get("instance")
    assert isinstance(inst, str) and "/" in inst, f"{name}: brak pola instance (§11.4 I-C2)"
    return inst


@functools.lru_cache(maxsize=None)
def _method_cfg(name: str) -> dict:
    p = CONFIGS / "methods" / f"{name}.yaml"
    assert p.exists(), f"brak pliku metody {p}"
    return _load(p)


@functools.lru_cache(maxsize=None)
def _git_show(rel: str) -> str:
    proc = subprocess.run(
        ["git", "-C", str(REPO_ROOT), "show", f"{FROZEN_COMMIT}:{rel}"],
        capture_output=True, text=True, encoding="utf-8",
    )
    if proc.returncode != 0:
        pytest.fail(f"git show {FROZEN_COMMIT}:{rel}: {proc.stderr}")
    return proc.stdout


def _frozen_mo_ls() -> dict:
    return yaml.safe_load(_git_show("implementation/experiments/configs/methods/v005_mo_ls.yaml"))


@functools.lru_cache(maxsize=None)
def _arm_of(method: str) -> str:
    """Ramię metody planu: MO-LS = konfiguracja równa `v005_mo_ls.yaml` z `c674c91e` (W-C3); inne — `params.arm`
    (§11.4 I-C2)."""
    cfg = _method_cfg(method)
    if cfg == _frozen_mo_ls():
        return "MO-LS"
    arm = (cfg.get("params") or {}).get("arm")
    assert arm is not None, f"metoda {method}: brak params.arm (§11.4 I-C2)"
    return arm


@pytest.fixture(scope="module")
def plan() -> dict:
    assert PLAN_V006.exists(), f"brak {PLAN_V006}"
    return _load(PLAN_V006)


def _grid_stages(plan: dict) -> list[dict]:
    return [s for s in plan["stages"] if s.get("kind", "grid") == "grid"]


def _points(plan: dict) -> set[tuple[str, str, int, int]]:
    pts = set()
    for st in _grid_stages(plan):
        for m in _flatten(st.get("methods", [])):
            for sp in _flatten(st["search_spaces"]):
                for b in _flatten(st["budgets"]):
                    for s in _seeds(st["seeds"]):
                        pts.add((m, sp, int(b), s))
    return pts


def _iiplus_space(plan: dict) -> str:
    found = [s for s in _flatten(plan["search_spaces"]) if _instance(s) == IIPLUS]
    assert len(found) == 1, f"przestrzenie II-Plus w planie: {found}"
    return found[0]


# --- W-C4 --------------------------------------------------------------------------------------------


def test_W_C4_ten_target_instances(plan):
    """W-C4 (karta grafu §2, G1-10, G1-T4; §11.4 I-C2): `search_spaces` = 10 instancji docelowych — NB201
    cifar10-valid, JAHS ×3, FCNet ×4, NAS-HPO-Bench-II, II-Plus — każda dokładnie raz (pole `instance`)."""
    spaces = _flatten(plan["search_spaces"])
    assert len(spaces) == 10 and len(set(spaces)) == 10, spaces
    instances = [_instance(s) for s in spaces]
    assert len(set(instances)) == 10, f"zdublowane instancje: {instances}"
    assert set(instances) == TARGET_INSTANCES, (
        f"brak: {TARGET_INSTANCES - set(instances)}; nadmiar: {set(instances) - TARGET_INSTANCES}"
    )


def test_W_C4_no_source_instance_in_plan(plan):
    """W-C4 (G1-T6, rejestr „Źródło → cel” i „Wykluczone wszędzie”): żadnej instancji źródłowej (NB201
    `cifar100` / `ImageNet16-120`, wycinek G1-15) ani NB201 `cifar10` w żadnym etapie, także w kontroli
    determinizmu; dodatkowo żaden plik przestrzeni nie wskazuje zbioru źródłowego polem `dataset` / `task`."""
    names = set(_flatten(plan["search_spaces"]))
    for st in plan["stages"]:
        names |= set(_flatten(st.get("search_spaces", [])))
        det = st.get("determinism")
        if det:
            names.add(det["search_space"])
    for n in names:
        assert _instance(n) not in FORBIDDEN_INSTANCES, f"{n}: instancja zakazana {_instance(n)}"
        assert _instance(n) in TARGET_INSTANCES, f"{n}: instancja spoza listy celów {_instance(n)}"
        cfg = _space_cfg(n)
        assert cfg.get("dataset") not in SOURCE_DATASETS, f"{n}: zbiór źródłowy {cfg.get('dataset')}"
        assert cfg.get("task") not in SOURCE_DATASETS, f"{n}: zbiór źródłowy {cfg.get('task')}"


def test_W_C4_stage_spaces_within_plan(plan):
    """W-C4: każdy etap siatki biegnie tylko na przestrzeniach z `search_spaces` planu (brak dodatkowej
    instancji wprowadzonej w etapie)."""
    allowed = set(_flatten(plan["search_spaces"]))
    for st in _grid_stages(plan):
        assert set(_flatten(st["search_spaces"])) <= allowed, st.get("name")


# --- W-C5 --------------------------------------------------------------------------------------------


def test_W_C5_budget_350_only(plan):
    """W-C5 (G1-V3: ramiona v006 tylko przy b = 350, wyniki 50/100/200 z prefiksu): `budgets: [350]` w planie
    i w każdym etapie siatki."""
    assert _flatten(plan["budgets"]) == [350]
    for st in _grid_stages(plan):
        assert _flatten(st["budgets"]) == [350], st.get("name")


def test_W_C5_test_seeds_122_181(plan):
    """W-C5 (G1-V11: świeże seedy 122–181): każdy etap siatki ma dokładnie seedy 122–181 (60)."""
    stages = _grid_stages(plan)
    assert stages, "brak etapów siatki"
    for st in stages:
        assert _seeds(st["seeds"]) == TEST_SEEDS, st.get("name")


def test_W_C5_determinism_check_on_dev_seed(plan):
    """W-C5 / W-C7 (Q3-10 (a); §11.4 I-C2; `CLAUDE.md` §3: seedy testowe nie były wcześniej uruchamiane dla
    nowego wariantu): seed kontroli determinizmu w `checks` pochodzi z puli deweloperskiej 1–60."""
    dets = [st["determinism"] for st in plan["stages"] if st.get("determinism")]
    assert dets, "brak kontroli determinizmu"
    for det in dets:
        assert int(det["seed"]) in DEV_SEEDS, det


# --- W-C6 --------------------------------------------------------------------------------------------


def test_W_C6_arm_by_space_matrix(plan):
    """W-C6 (karta grafu §2, Q1-22; G4d §13.1 I-D7, W-D7): macierz ramię × przestrzeń = karta §2 — V0, KG,
    KG-losowy, oracle KG, MO-LS na 10 przestrzeniach; V0-v005-order, słaba, zła na 9 (bez II-Plus); KG-f1 i KG-f2
    tylko na NB201 cifar10-valid; każda komórka: b = 350, seedy 122–181; żadnego innego ramienia (np. NKG)."""
    iiplus = _iiplus_space(plan)
    spaces = set(_flatten(plan["search_spaces"]))
    cells: dict[tuple[str, str], set[int]] = {}
    for m, sp, b, s in _points(plan):
        assert b == 350
        cells.setdefault((_arm_of(m), sp), set()).add(s)
    arms = {a for a, _ in cells}
    assert arms <= set(ARMS), f"ramiona spoza ARMS: {arms - set(ARMS)}"
    assert arms == ARMS_ON_10 | ARMS_ON_9 | ARMS_NB201_ONLY, (
        f"brak ramion: {(ARMS_ON_10 | ARMS_ON_9 | ARMS_NB201_ONLY) - arms}"
    )
    nb201 = [sp for sp in spaces if _instance(sp) == "NB201/cifar10-valid"]
    assert len(nb201) == 1
    for arm in ARMS_NB201_ONLY:
        assert cells.get((arm, nb201[0])) == set(TEST_SEEDS), arm
        assert {sp for a, sp in cells if a == arm} == {nb201[0]}, f"{arm} poza NB201/cifar10-valid"
    for arm in ARMS_ON_10:
        for sp in spaces:
            assert cells.get((arm, sp)) == set(TEST_SEEDS), (arm, sp)
    for arm in ARMS_ON_9:
        for sp in spaces - {iiplus}:
            assert cells.get((arm, sp)) == set(TEST_SEEDS), (arm, sp)
        assert (arm, iiplus) not in cells, f"{arm} na II-Plus (karta §2: bez II-Plus)"


def test_W_C6_main_runs_4740(plan):
    """W-C6 (karta grafu §2; G2-D1; G4d W-D7, R4 S22): runy główne = 4 740 = (4 × 10 + 3 × 9) × 60 + 10 × 60
    + 2 × 60 (KG-f1, KG-f2) [rachunek interfejsu]; jedna metoda na komórkę ramię × przestrzeń × seed."""
    pts = _points(plan)
    assert len(pts) == (4 * 10 + 3 * 9) * 60 + 10 * 60 + 2 * 60 == 4740
    per_cell: dict[tuple[str, str, int], set[str]] = {}
    for m, sp, _, s in pts:
        per_cell.setdefault((_arm_of(m), sp, s), set()).add(m)
    dup = {k: v for k, v in per_cell.items() if len(v) > 1}
    assert not dup, f"kilka metod na jedną komórkę: {list(dup.items())[:3]}"


def test_W_C6_all_referenced_configs_exist(plan):
    """W-C6: każda metoda i przestrzeń planu ma plik konfiguracji (bez tego macierzy nie da się policzyć,
    a potok padłby w trakcie)."""
    for st in plan["stages"]:
        for m in _flatten(st.get("methods", [])):
            assert (CONFIGS / "methods" / f"{m}.yaml").exists(), m
        for sp in _flatten(st.get("search_spaces", [])):
            assert (CONFIGS / "search_spaces" / f"{sp}.yaml").exists(), sp


# --- W-C3 --------------------------------------------------------------------------------------------


def test_W_C3_mo_ls_config_is_v005_unchanged(plan):
    """W-C3 (G2-D1 (i)–(ii): MO-LS, kod v005 bez zmian, seedy 122–181): w planie jest dokładnie jedna metoda
    MO-LS, jej konfiguracja = `v005_mo_ls.yaml` z `c674c91e`, a plik `v005_mo_ls.yaml` na dysku jest równy
    wersji z `c674c91e` (zakaz zmian `configs/`, `CLAUDE.md` §4)."""
    frozen_text = _git_show("implementation/experiments/configs/methods/v005_mo_ls.yaml")
    disk = (CONFIGS / "methods" / "v005_mo_ls.yaml").read_text(encoding="utf-8")
    assert disk.replace("\r\n", "\n") == frozen_text.replace("\r\n", "\n")
    methods = {m for st in _grid_stages(plan) for m in _flatten(st.get("methods", []))}
    mo_ls = [m for m in methods if _method_cfg(m) == _frozen_mo_ls()]
    assert len(mo_ls) == 1, f"metody MO-LS w planie: {mo_ls}"
    seeds = {s for m, _, _, s in _points(plan) if m == mo_ls[0]}
    assert seeds == set(TEST_SEEDS)


# --- W-C7 --------------------------------------------------------------------------------------------


def test_W_C7_plan_keys_as_v005(plan):
    """§11.3: klucze planu jak `v005.yaml` (`name`, `search_spaces`, `budgets`, `method_groups`, `parallel`,
    `stages`); `name` = `v006` (jeden plik = jeden plan = jeden run root, Q-G4b-1)."""
    for k in ("name", "search_spaces", "budgets", "method_groups", "parallel", "stages"):
        assert k in plan, k
    assert plan["name"] == "v006"


def test_W_C7_first_stage_is_checks_with_determinism(plan):
    """W-C7 (v005-verification-protocol §5: `checks` przed pierwszym etapem siatki): pierwszy etap to `checks`;
    zawiera `determinism` (czytane bezwarunkowo przez `run_pipeline.run_checks`)."""
    first = plan["stages"][0]
    assert first.get("kind") == "checks", first
    det = first.get("determinism")
    assert isinstance(det, dict) and {"search_space", "budget", "seed"} <= set(det), det
    kinds = [s.get("kind", "grid") for s in plan["stages"]]
    assert kinds.index("checks") == 0


def test_W_C7_checks_suite_contains_v006_level1_and_ast_test():
    """W-C7 (protokół §5 p. 1; W-C8): etap `checks` uruchamia pełny zestaw `lib/tests` (`testpaths = ["tests"]`),
    więc testy poziomu 1 v006 i test AST v005 muszą tam być i nie mogą być wyłączone z kolekcji."""
    level1 = LIB_TESTS / "v006" / "level1"
    assert (level1 / "test_v005_ast_frozen.py").exists()
    assert (level1 / "test_nb201_source.py").exists()
    import tomllib

    cfg = tomllib.loads((EXPERIMENTS.parent / "lib" / "pyproject.toml").read_text(encoding="utf-8"))
    ini = cfg.get("tool", {}).get("pytest", {}).get("ini_options", {})
    assert "tests" in ini.get("testpaths", ["tests"])
    addopts = str(ini.get("addopts", ""))
    for bad in ("--ignore=tests/v006", "--ignore tests/v006", "--deselect tests/v006", "not v006"):
        assert bad not in addopts, addopts


# --- W-C1, W-C2: most `build_v006_method` i plik sił par ----------------------------------------------
# Runda 3 (§11.6 I-B6, I-C1 zmiana, I-C3; odpowiedzi I2-12, I2-13): plik bazy = siły par + q* + q_r*
# (`save_base_strengths`), argument `base_strengths_file`, most woła `arm_config(...)`, `shadow_objective` podawany.

TARGET = "NB201/cifar10-valid"
NB201_SOURCES = ("NB201/cifar100", "NB201/ImageNet16-120")
SEED = 122
Q_STAR, Q_R_STAR = 20, 30
# syntetyczne siły par D (klucz 0 = f1, 1 = f2; I-S2) — żadnych wartości z benchmarku
STRENGTHS = {
    0: {(0, 1): 0.40, (0, 5): 0.30, (2, 3): 0.20, (1, 4): 0.05, (3, 4): 0.01},
    1: {(1, 4): 0.50, (3, 5): 0.10, (0, 2): 0.02},
}
GRAPH_ARMS = ("KG", "KG-random", "weak", "bad")


def _nb201_space():
    from p3net.problem.genotype import CategoricalDomain, SearchSpace

    return SearchSpace(domains=tuple(CategoricalDomain(values=tuple(range(5))) for _ in range(6)))


def _shadow(g):
    """Atrapa `shadow_objective` (I-C3): syntetyczne cele, bez danych benchmarku."""
    return (float(sum(g.values)), float(len(g.values)))


def _v006_method_cfg(arm: str) -> dict:
    found = [
        _load(p) for p in sorted((CONFIGS / "methods").glob("v006_*.yaml"))
        if (_load(p).get("params") or {}).get("arm") == arm
    ]
    assert len(found) == 1, f"konfiguracje v006 z params.arm = {arm}: {len(found)}"
    return found[0]


_UNSET = object()


def _build(arm: str, base_strengths_file, *, seed: int = SEED, instance: str = TARGET, shadow_objective=_UNSET):
    """§11.4 I-C1 + §11.6: `build_v006_method(kind, params, *, search_space, budget, seed, instance,
    base_strengths_file, shadow_objective=None)`; `kind` = pole `method`, `params` = pole `params` pliku metody
    (Q3-12)."""
    from methods.v006_adapter import build_v006_method

    cfg = _v006_method_cfg(arm)
    shadow = _shadow if shadow_objective is _UNSET else shadow_objective
    return build_v006_method(cfg["method"], cfg["params"], search_space=_nb201_space(), budget=350, seed=seed,
                             instance=instance, base_strengths_file=base_strengths_file, shadow_objective=shadow)


def _expected_config(arm: str, seed: int = SEED) -> dict:
    """`arm_config(...)` z argumentami, które most bierze z pliku sił (I2-12): q*, q_r*, siły par."""
    from p3net.v006.arms import arm_config

    return arm_config(arm, "NB201", dataset="cifar10-valid", q_star=Q_STAR, q_r_star=Q_R_STAR, seed=seed,
                      base_strengths=STRENGTHS)


@pytest.fixture
def strengths_file(tmp_path):
    """Plik sił par zapisany przez `p3net.v006.graph.save_base_strengths` (§11.6 I-B6)."""
    from p3net.v006.graph import save_base_strengths

    def make(target=TARGET, sources=NB201_SOURCES, name="base_strengths.json", q_star=Q_STAR, q_r_star=Q_R_STAR):
        p = tmp_path / name
        save_base_strengths(STRENGTHS, p, target=target, sources=sources, q_star=q_star, q_r_star=q_r_star)
        return p

    return make


@pytest.mark.parametrize("arm", ("V0",) + GRAPH_ARMS)
def test_W_C1_config_equals_arm_config_and_graph_hash(strengths_file, arm):
    """W-C1 (§3, §8, I-S10; §11.6 I-C1, I2-12): `config()` mostu = `arm_config(arm, "NB201",
    dataset="cifar10-valid", q_star, q_r_star, seed, base_strengths)` z wartościami z pliku sił (bez utraty pól);
    `graph_hash` w rekordzie runu (`run_record`) = `graph_hash(arm_config(...)["graph"])` — także dla ramion
    losujących graf per run (KG-losowy, słaba, zła; R2-D20, W-G11)."""
    from p3net.harness.runner import RunState
    from p3net.v006.arms import graph_hash, run_record

    method = _build(arm, strengths_file())
    conf = method.config()
    expected = _expected_config(arm)
    assert conf == expected
    assert conf["arm"] == arm and conf["seed"] == SEED and conf["budget"] == 350
    assert conf["space"] == "NB201" and conf["dataset"] == "cifar10-valid"
    rec = run_record(conf, method, RunState())
    assert rec["graph_hash"] == graph_hash(expected["graph"])


def test_W_C1_graph_arms_differ_from_v0_hash(strengths_file):
    """W-C1, kontrola: przy niepustych siłach KG dostaje graf różny od V0 — równość hashy w teście wyżej nie
    wynika z pustego grafu wszędzie."""
    from p3net.harness.runner import RunState
    from p3net.v006.arms import run_record

    f = strengths_file()
    hashes = {}
    for arm in ("V0", "KG"):
        m = _build(arm, f)
        hashes[arm] = run_record(m.config(), m, RunState())["graph_hash"]
    assert hashes["KG"] != hashes["V0"]


def test_W_C1_seed_passed_through(strengths_file):
    """W-C1 (§11.4 I-C1, Q3-08: most dostaje `seed: int`, nie `rng`): `config()` = `arm_config` z podanym seedem;
    ten sam seed → ta sama konfiguracja (determinizm, także grafu KG-losowego)."""
    f = strengths_file()
    for arm in ("KG", "KG-random"):
        a = _build(arm, f, seed=122).config()
        b = _build(arm, f, seed=123).config()
        c = _build(arm, f, seed=122).config()
        assert a["seed"] == 122 and b["seed"] == 123
        assert a == c
        assert b == _expected_config(arm, seed=123)


@pytest.mark.parametrize("arm", ("V0", "KG"))
def test_W_C1_shadow_objective_required_when_shadow_on(strengths_file, arm):
    """§11.6 I-C3 (I2-13): ramię z `shadow ≠ "off"` (NB201: `"all"`, I-S8) bez `shadow_objective` → `ValueError`."""
    assert _expected_config(arm)["shadow"] != "off"
    with pytest.raises(ValueError):
        _build(arm, strengths_file(), shadow_objective=None)


@pytest.mark.parametrize(
    "target,sources",
    [
        ("JAHS-Bench-201/cifar10", ("JAHS-Bench-201/colorectal", "JAHS-Bench-201/fashion")),  # inna instancja docelowa
        ("NB201/cifar100", ("NB201/ImageNet16-120",)),  # fold selekcji (T = cifar100, S = ImageNet16-120)
        ("NB201/ImageNet16-120", ("NB201/cifar100",)),  # fold selekcji odwrotny
        (TARGET, ("NB201/cifar100", TARGET)),  # baza zawiera cel
        (TARGET, ("NB201/cifar100", "NB201/cifar10")),  # „Wykluczone wszędzie”
    ],
)
def test_W_C2_strengths_file_from_other_fold_or_target_refused(strengths_file, target, sources):
    """W-C2 (G1-T6, D-G10; Q1-32; §11.6 I-B6): plik sił z innego foldu / innej instancji docelowej, ze źródłem
    = cel albo z „Wykluczone wszędzie” → `ValueError` (przy zapisie, przy `load_base_strengths` z celem runu albo
    przy budowie metody)."""
    from p3net.v006.graph import load_base_strengths

    try:
        f = strengths_file(target=target, sources=sources)
    except ValueError:
        return  # odmowa już przy zapisie — też spełnia W-C2
    with pytest.raises(ValueError):
        load_base_strengths(f, target=TARGET)
    with pytest.raises(ValueError):
        _build("KG", f)


def test_W_C2_tampered_strengths_refused(strengths_file):
    """W-C2 / §11.6 I-B6: niezgodny hash → `ValueError`. Zmiana jednej siły D w polu `strengths.f1` pliku JSON
    (bez przeliczenia `strengths_hash`) — plik odrzucony przy odczycie i przy budowie metody."""
    import json

    from p3net.v006.graph import load_base_strengths

    f = strengths_file()
    doc = json.loads(f.read_text(encoding="utf-8"))
    assert {"target", "sources", "strengths_hash", "q_star", "q_r_star", "strengths"} <= set(doc), sorted(doc)
    doc["strengths"]["f1"][0][2] = float(doc["strengths"]["f1"][0][2]) + 0.123
    f.write_text(json.dumps(doc), encoding="utf-8")
    with pytest.raises(ValueError):
        load_base_strengths(f, target=TARGET)
    with pytest.raises(ValueError):
        _build("KG", f)


def test_W_C2_correct_strengths_file_accepted(strengths_file):
    """W-C2, kontrola: plik sił właściwego celu (NB201 cifar10-valid ← cifar100 + ImageNet16-120, rejestr
    „Źródło → cel”) jest przyjmowany; `load_base_strengths` zwraca zapisane siły, q* i q_r* — testy odmowy nie
    przechodzą przez odmowę wszystkiego."""
    from p3net.v006.graph import load_base_strengths

    out = load_base_strengths(strengths_file(), target=TARGET)
    assert out["q_star"] == Q_STAR and out["q_r_star"] == Q_R_STAR
    got = {int(k): {tuple(p): float(d) for p, d in v.items()} for k, v in out["base_strengths"].items()}
    assert got == {k: dict(v) for k, v in STRENGTHS.items()}
    assert _build("KG", strengths_file(name="b2.json")).config()["arm"] == "KG"


def test_W_C2_graph_arm_without_strengths_file_refused():
    """W-C2 (Q3-11 (a); §11.4 I-C1): ramię z grafem (KG) bez pliku sił (`base_strengths_file=None`, przy podanym
    `shadow_objective`) → `ValueError`, nie cichy V0."""
    with pytest.raises(ValueError):
        _build("KG", None)
