"""Testy poziomu 1: fronty oracle źródeł NB201 (W-D20, I-D23; sesja 3, rundy G4d-3, G4d-4).

Źródła: `notes/plans/v006/g3/v006-interfaces.md` §13.9 (I-D23, W-D20; decyzje autora 2026-11-28) i §13.10 (runda 14:
`build_source_front(dataset, *, space_config, substrate=None, space=None, out_dir=FRONT_DIR, overwrite: bool = False)`;
Q3-39 (b), Q3-40 (a), Q3-41 (a), pola pliku), rejestr G1 R6-C (`notes/plans/v006/g1/v006-g1-decisions.md`), I-B6
(kanoniczny JSON jak `strengths_hash`: `sort_keys=True`, `separators=(",", ":")`). Semantyka
`analysis_v005.fronts.nondominated` — wyłącznie z docstringu (`fronts.py:29`: „2-D non-dominated set (minimisation),
duplicates collapsed, sorted by f1”); front oczekiwany liczony w teście niezależnie (brute force). `space` =
`(SearchSpace, validity)`, `is_valid(g, validity)` ⇔ `validity(g) <= 0` (`p3net/problem/decoding.py:21-23`).

Dane: wyłącznie atrapa substratu z `query(genotype) -> (f1, f2)` i atrapa przestrzeni 3 zmiennych (12 konfiguracji,
2 niepoprawne) podawana parametrem `space`. Bez NATS i HW-NAS-Bench; `out_dir` zawsze w `tmp_path`. Odczyt pliku
przez `indicator_traces` testuje autor testów 1 (§13.10, Q3-42).
"""

from __future__ import annotations

import hashlib
import importlib
import itertools
import json
import os
import re
import subprocess
from pathlib import Path

import pytest

from p3net.problem.genotype import CategoricalDomain, Genotype, SearchSpace

EXPERIMENTS = Path(__file__).resolve().parents[2]
REPO_ROOT = EXPERIMENTS.parents[1]
SOURCES = ("cifar100", "ImageNet16-120")
SEED_A, SEED_B = 777, 3

DOMAINS = ((0, 1, 2), (0, 1), ("a", "b"))
INVALID = {(2, 1, "a"), (2, 1, "b")}
# Syntetyczne cele (bez związku z benchmarkiem): remisy w f1 i f2, duplikaty, punkty zdominowane.
TABLE = {
    (0, 0, "a"): (1.0, 5.0),
    (0, 0, "b"): (1.0, 5.0),  # duplikat
    (0, 1, "a"): (1.0, 6.0),  # remis f1, gorsze f2 → słabo zdominowany
    (0, 1, "b"): (2.0, 3.0),
    (1, 0, "a"): (3.0, 3.0),  # remis f2, gorsze f1 → słabo zdominowany
    (1, 0, "b"): (2.5, 4.0),  # zdominowany przez (2, 3)
    (1, 1, "a"): (4.0, 1.0),
    (1, 1, "b"): (4.0, 1.0),  # duplikat
    (2, 0, "a"): (0.5, 9.0),
    (2, 0, "b"): (5.0, 1.0),  # remis f2 z (4, 1), gorsze f1
}
INVALID_POINT = (0.0, 0.0)  # dominowałby wszystko, gdyby komórki niepoprawne nie zostały odrzucone
EXPECTED_FRONT = [(0.5, 9.0), (1.0, 5.0), (2.0, 3.0), (4.0, 1.0)]
V005_FIELDS = {"search_space", "front", "n_enumerated", "n_valid", "objectives", "seconds"}
V006_FIELDS = {"dataset", "source_seed", "substrate", "source_commit", "sha256"}
OBJECTIVES = "NB201SourceSubstrate.query: (100 − x-valid accuracy @200, edgegpu_energy)"  # §13.10 dosłownie


# --- atrapy i narzędzia ------------------------------------------------------------------------------


def independent_front(points) -> list[tuple[float, float]]:
    """Zbiór niezdominowany (minimalizacja) liczony brute force: p odpada, gdy istnieje q ≠ p z q ≤ p po obu
    celach; duplikaty zwinięte; sortowanie po f1 (semantyka z docstringu `nondominated`)."""
    pts = {tuple(map(float, p)) for p in points}
    keep = [p for p in pts if not any(q != p and q[0] <= p[0] and q[1] <= p[1] for q in pts)]
    return sorted(keep)


class FakeSourceSubstrate:
    """Atrapa substratu źródła (I-D23: obiekt z `query(genotype) -> (f1, f2)`); rejestruje kolejność zapytań."""

    def __init__(self, dataset: str = "cifar100", seed: int | None = None):
        self.dataset, self.seed = dataset, seed
        self.queries: list[tuple] = []

    def query(self, genotype):
        key = tuple(genotype.values)
        self.queries.append(key)
        return INVALID_POINT if key in INVALID else TABLE[key]


def _validity(g: Genotype) -> float:
    return 1.0 if tuple(g.values) in INVALID else -1.0


FAKE_SPACE = SearchSpace(domains=tuple(CategoricalDomain(values=d) for d in DOMAINS))
SPACE = (FAKE_SPACE, _validity)


def _mod():
    return importlib.import_module("scripts.v006_build_source_fronts")


def _space_cfg(dataset: str = "cifar100", seed: int | None = SEED_A) -> dict:
    """Konfiguracja przestrzeni źródłowej runów (pola robocze I2-16); tylko słownik, bez plików danych."""
    cfg = {"search_space": "nas_bench_201_genotype", "substrate": "nb201_source", "dataset": dataset,
           "instance": f"NB201/{dataset}", "default_grid": False, "fidelity": {"epochs": 200},
           "f1_source": "valid", "f2_source": "energy"}
    if seed is not None:
        cfg["source_seed"] = seed
    return cfg


def _boom(*a, **k):
    pytest.fail("dostęp do danych przed sprawdzeniem wejścia (I-D23 / §13.10)")


@pytest.fixture
def no_data(monkeypatch):
    """Każdy dostęp do danych (budowa przestrzeni z konfiguracji, prawdziwy substrat źródła) = błąd testu.
    Podmiana dotyczy tylko gałęzi `space=None` / `substrate=None` (§13.10), nie wstrzykiwania atrap."""
    from p3net.v006.benchmarks import nb201_source
    from scripts import run_experiment, run_experiment_v006

    mod = _mod()
    monkeypatch.setattr(nb201_source, "NB201SourceSubstrate", _boom)
    monkeypatch.setattr(run_experiment_v006, "build_search_space_v006", _boom)
    monkeypatch.setattr(run_experiment, "build_search_space", _boom)
    for name in ("NB201SourceSubstrate", "build_search_space_v006", "build_search_space"):
        if hasattr(mod, name):
            monkeypatch.setattr(mod, name, _boom)


@pytest.fixture
def fake_source_class(monkeypatch):
    """`substrate=None` → `NB201SourceSubstrate(dataset, seed=source_seed)`: podmiana klasy atrapą rejestrującą
    argumenty (w `nb201_source` i, jeśli zaimportowana po nazwie, w skrypcie)."""
    made: list[FakeSourceSubstrate] = []

    def factory(dataset, *a, seed=None, **k):
        if a:  # seed pozycyjnie też dopuszczalny
            seed = a[0]
        s = FakeSourceSubstrate(dataset, seed)
        made.append(s)
        return s

    from p3net.v006.benchmarks import nb201_source

    mod = _mod()
    monkeypatch.setattr(nb201_source, "NB201SourceSubstrate", factory)
    if hasattr(mod, "NB201SourceSubstrate"):
        monkeypatch.setattr(mod, "NB201SourceSubstrate", factory)
    return made


def _build(dataset="cifar100", *, cfg=None, substrate=None, space=SPACE, out_dir, **kw) -> Path:
    cfg = _space_cfg(dataset) if cfg is None else cfg
    return Path(_mod().build_source_front(dataset, space_config=cfg, substrate=substrate, space=space,
                                          out_dir=out_dir, **kw))


def _read(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def _front(data: dict) -> list[tuple[float, float]]:
    return [tuple(map(float, p)) for p in data["front"]]


def _empty(d: Path) -> bool:
    return not d.exists() or not any(d.iterdir())


# --- W-D20: odmowa zbioru spoza źródeł -----------------------------------------------------------------


def test_W_D20_source_datasets_are_the_two_nb201_sources():
    """W-D20 (I-D23: `dataset ∈ SOURCE_DATASETS`; G1-O6): zbiory źródłowe skryptu = dokładnie cifar100
    i ImageNet16-120."""
    assert set(_mod().SOURCE_DATASETS) == set(SOURCES)


@pytest.mark.parametrize("dataset", ["cifar10-valid", "cifar10", "CIFAR100", "imagenet16-120", "", "cifar100 "])
@pytest.mark.parametrize("with_substrate", [False, True])
def test_W_D20_non_source_dataset_refused_before_data_access(dataset, with_substrate, no_data, tmp_path):
    """W-D20 (I-D23: „inaczej `ValueError` przed jakimkolwiek dostępem do danych (`_check_dataset`)”): zbiór spoza
    (cifar100, ImageNet16-120), w tym oba zbiory docelowe NB201, → `ValueError`; przy `space=None` przestrzeń nie
    jest budowana, przy `substrate=None` substrat nie jest budowany, atrapa substratu bez zapytań, nic nie zapisane.
    Konfiguracja ma ten sam `dataset` co argument (żeby odmowa nie wynikała z Q3-41)."""
    sub = FakeSourceSubstrate() if with_substrate else None
    with pytest.raises(ValueError):
        _build(dataset, cfg=_space_cfg(dataset), substrate=sub, space=None, out_dir=tmp_path / "fronts")
    if sub is not None:
        assert sub.queries == []
    assert _empty(tmp_path / "fronts")


# --- W-D20: dataset argumentu == space_config["dataset"] (Q3-41) ----------------------------------------


@pytest.mark.parametrize("arg, cfg_ds", [("cifar100", "ImageNet16-120"), ("ImageNet16-120", "cifar100"),
                                         ("cifar100", "cifar10-valid")])
@pytest.mark.parametrize("with_substrate", [False, True])
def test_W_D20_dataset_mismatch_with_space_config_refused(arg, cfg_ds, with_substrate, no_data, tmp_path):
    """W-D20 (§13.10, Q3-41 (a): „`dataset != space_config["dataset"]` → `ValueError` przed dostępem do danych”):
    argument i pole konfiguracji różne → `ValueError`; nic nie zbudowane (`space=None`, `substrate=None` → podmienione
    na błąd testu), atrapa substratu bez zapytań, nic nie zapisane."""
    sub = FakeSourceSubstrate(arg) if with_substrate else None
    with pytest.raises(ValueError):
        _build(arg, cfg=_space_cfg(cfg_ds), substrate=sub, space=None, out_dir=tmp_path / "fronts")
    if sub is not None:
        assert sub.queries == []
    assert _empty(tmp_path / "fronts")


# --- W-D20: source_seed wyłącznie z space_config --------------------------------------------------------


@pytest.mark.parametrize("with_substrate", [False, True])
def test_W_D20_missing_source_seed_refused(with_substrate, fake_source_class, tmp_path):
    """W-D20 (I-D23, R6-C: „`source_seed` brany wyłącznie z niej (brak pola → `ValueError`, nie wartość
    domyślna)”): konfiguracja bez `source_seed` → `ValueError`, bez zapytań i bez pliku — także gdy substrat podano
    (pole `source_seed` pliku i tak pochodzi z konfiguracji)."""
    sub = FakeSourceSubstrate() if with_substrate else None
    with pytest.raises(ValueError):
        _build("cifar100", cfg=_space_cfg("cifar100", seed=None), substrate=sub, out_dir=tmp_path)
    assert not list(tmp_path.glob("*.json"))
    if sub is not None:
        assert sub.queries == []
    assert all(not s.queries for s in fake_source_class)


@pytest.mark.parametrize("dataset", SOURCES)
@pytest.mark.parametrize("seed", [SEED_A, SEED_B, "null"])
def test_W_D20_source_seed_from_config_passed_to_substrate(dataset, seed, fake_source_class, tmp_path):
    """W-D20 (I-D23: `substrate=None` → `NB201SourceSubstrate(dataset, seed=source_seed)`; R6-C: seed z konfiguracji
    przestrzeni źródłowej runów, nie ze stałej skryptu): substrat budowany raz, z `dataset` i `seed` z konfiguracji;
    pole pliku `source_seed` = ta sama wartość; dwa różne seedy → dwa różne argumenty (brak stałej). §13.13 I2-22
    (R7-A): `source_seed: null` (pole obecne, wartość `None`, średnia 777 / 888) jest poprawne → `seed=None`
    i `null` w pliku (brak pola nadal = odmowa)."""
    if seed == "null":
        cfg = _space_cfg(dataset, seed=None)
        cfg["source_seed"] = None
        seed = None
    else:
        cfg = _space_cfg(dataset, seed=seed)
    p = _build(dataset, cfg=cfg, out_dir=tmp_path)
    assert len(fake_source_class) == 1
    assert fake_source_class[0].dataset == dataset and fake_source_class[0].seed == seed
    data = _read(p)
    assert data["source_seed"] == seed and data["dataset"] == dataset


# --- W-D20: przestrzeń ---------------------------------------------------------------------------------


def test_W_D20_space_none_built_from_space_config(monkeypatch, tmp_path):
    """W-D20 (§13.10, Q3-39 (b): `space=None` → `build_search_space_v006(space_config)`): bez `space` przestrzeń
    i walidacja pochodzą z `build_search_space_v006` wywołanego z przekazaną konfiguracją (atrapa zwraca
    `(FAKE_SPACE, _validity)`); front jak przy `space` podanym wprost."""
    from scripts import run_experiment_v006

    calls = []

    def fake_build(cfg):
        calls.append(cfg)
        return SPACE

    mod = _mod()
    monkeypatch.setattr(run_experiment_v006, "build_search_space_v006", fake_build)
    if hasattr(mod, "build_search_space_v006"):
        monkeypatch.setattr(mod, "build_search_space_v006", fake_build)
    cfg = _space_cfg("cifar100")
    p = _build("cifar100", cfg=cfg, substrate=FakeSourceSubstrate(), space=None, out_dir=tmp_path)
    assert calls and all(c == cfg for c in calls)
    assert _front(_read(p)) == EXPECTED_FRONT


def test_W_D20_given_space_not_rebuilt(no_data, tmp_path):
    """W-D20 (§13.10: `space` podane → użyte; `None` → budowa z konfiguracji): przy `space=(SearchSpace, validity)`
    i podanym substracie nic nie jest budowane z konfiguracji ani z danych (podmiany = błąd testu)."""
    p = _build("cifar100", substrate=FakeSourceSubstrate(), out_dir=tmp_path)
    assert _front(_read(p)) == EXPECTED_FRONT


# --- W-D20: front, n_enumerated, n_valid --------------------------------------------------------------


def test_W_D20_independent_front_of_fixture():
    """Kontrola atrapy: front liczony niezależnie = 4 punkty (remisy f1 i f2, duplikaty zwinięte, komórki
    niepoprawne pominięte); z komórkami niepoprawnymi byłby jeden punkt (0, 0) — atrapa rozróżnia oba zachowania."""
    assert independent_front(TABLE.values()) == EXPECTED_FRONT
    assert independent_front(list(TABLE.values()) + [INVALID_POINT]) == [INVALID_POINT]


@pytest.mark.parametrize("dataset", SOURCES)
def test_W_D20_front_equals_independent_nondominated_set(dataset, tmp_path):
    """W-D20 (I-D23: „front = `analysis_v005.fronts.nondominated` (remisy i duplikaty jak tam)”): front w pliku =
    zbiór niezdominowany liczony niezależnie w teście na poprawnych konfiguracjach atrapy (minimalizacja, duplikaty
    zwinięte, sortowanie po f1); punkt komórek niepoprawnych (0, 0) nie trafia do frontu."""
    p = _build(dataset, substrate=FakeSourceSubstrate(dataset, SEED_A), out_dir=tmp_path)
    front = _front(_read(p))
    assert front == independent_front(TABLE.values()) == EXPECTED_FRONT
    assert INVALID_POINT not in front


def test_W_D20_front_equals_v005_nondominated(tmp_path):
    """W-D20 (I-D23: import `analysis_v005.fronts.nondominated` bez zmian): front w pliku = wynik `nondominated`
    v005 na punktach poprawnych konfiguracji atrapy."""
    from analysis_v005.fronts import nondominated

    p = _build("cifar100", substrate=FakeSourceSubstrate(), out_dir=tmp_path)
    assert _front(_read(p)) == [tuple(map(float, q)) for q in nondominated(list(TABLE.values()))]


def test_W_D20_enumeration_order_and_invalid_cells_not_queried(tmp_path):
    """W-D20 (I-D23: „wszystkie konfiguracje w kolejności `itertools.product`; niepoprawne odrzucone `is_valid`;
    punkty = `substrate.query(g)`”): substrat dostaje dokładnie poprawne konfiguracje, każdą raz, w kolejności
    `itertools.product` domen; komórki niepoprawne nie są odpytywane."""
    sub = FakeSourceSubstrate()
    _build("cifar100", substrate=sub, out_dir=tmp_path)
    expected = [c for c in itertools.product(*DOMAINS) if c not in INVALID]
    assert sub.queries == expected


def test_W_D20_counts_enumerated_and_valid(tmp_path):
    """W-D20 (I-D23 pola v005 `n_enumerated`, `n_valid`; „`n_valid` = liczba poprawnych konfiguracji”):
    `n_enumerated` = 3 · 2 · 2 = 12 (iloczyn rozmiarów domen), `n_valid` = 12 − 2 = 10."""
    data = _read(_build("cifar100", substrate=FakeSourceSubstrate(), out_dir=tmp_path))
    assert data["n_enumerated"] == 12
    assert data["n_valid"] == 10 == len(TABLE)


# --- W-D20: plik ---------------------------------------------------------------------------------------


@pytest.mark.parametrize("dataset", SOURCES)
def test_W_D20_file_name_fields_and_sha256(dataset, tmp_path):
    """W-D20 (I-D23 „Wyjście”; §13.10 pola): plik `out_dir/oracle__nb201_<dataset>_v006.json` (zwrócona ścieżka);
    pola v005 (`search_space`, `front`, `n_enumerated`, `n_valid`, `objectives`, `seconds`) + `dataset`,
    `source_seed`, `substrate`, `source_commit`, `sha256`; `search_space = "NB201/<dataset>"`,
    `substrate = "NB201SourceSubstrate"`, `objectives` = opis z §13.10 dosłownie; `sha256` = SHA-256 kanonicznego
    JSON-u `front` (`sort_keys=True`, `separators=(",", ":")`, jak `strengths_hash`, I-B6)."""
    p = _build(dataset, substrate=FakeSourceSubstrate(dataset, SEED_A), out_dir=tmp_path)
    assert p == tmp_path / f"oracle__nb201_{dataset}_v006.json"
    assert p.exists()
    data = _read(p)
    missing = (V005_FIELDS | V006_FIELDS) - set(data)
    assert not missing, missing
    assert data["search_space"] == f"NB201/{dataset}"
    assert data["substrate"] == "NB201SourceSubstrate"
    assert data["objectives"] == OBJECTIVES
    assert data["dataset"] == dataset and data["source_seed"] == SEED_A
    assert isinstance(data["seconds"], (int, float)) and data["seconds"] >= 0
    assert re.fullmatch(r"[0-9a-f]{40}(-dirty)?", data["source_commit"]), data["source_commit"]  # §13.11
    canon = json.dumps(data["front"], sort_keys=True, separators=(",", ":"))
    assert data["sha256"] == hashlib.sha256(canon.encode("utf-8")).hexdigest()


def test_W_D20_sha256_changes_with_front(tmp_path, monkeypatch):
    """W-D20 (sha256 pokrywa `front`): inny front (jeden punkt atrapy przesunięty na front) → inny `sha256`; ten sam
    front w dwóch katalogach → ten sam `sha256` (deterministyczny, niezależny od `seconds`)."""
    a = _read(_build("cifar100", substrate=FakeSourceSubstrate(), out_dir=tmp_path / "a"))
    b = _read(_build("cifar100", substrate=FakeSourceSubstrate(), out_dir=tmp_path / "b"))
    assert a["sha256"] == b["sha256"] and a["front"] == b["front"]
    monkeypatch.setitem(TABLE, (1, 0, "b"), (1.5, 4.0))
    c = _read(_build("cifar100", substrate=FakeSourceSubstrate(), out_dir=tmp_path / "c"))
    assert (1.5, 4.0) in _front(c)
    assert c["sha256"] != a["sha256"]


def test_W_D20_default_out_dir_and_overwrite_in_signature():
    """W-D20 (I-D23 / §13.10: `out_dir=FRONT_DIR`, `overwrite: bool = False`; §13.12: `repo=REPO_ROOT`): domyślny
    katalog = `experiments/results/reference_fronts` (ten sam co v005 K1); `overwrite`, `space`, `substrate` i `repo`
    są argumentami nazwanymi z domyślnymi `False` / `None` / `None` / korzeń repo projektu. Bez wywołania funkcji."""
    import inspect

    mod = _mod()
    assert Path(mod.FRONT_DIR).resolve() == (EXPERIMENTS / "results" / "reference_fronts").resolve()
    params = inspect.signature(mod.build_source_front).parameters
    for name, default in (("overwrite", False), ("space", None), ("substrate", None)):
        assert params[name].kind is inspect.Parameter.KEYWORD_ONLY, name
        assert params[name].default is default, name
    assert params["repo"].kind is inspect.Parameter.KEYWORD_ONLY
    assert Path(params["repo"].default).resolve() == REPO_ROOT.resolve()


def test_W_D20_existing_file_refused_without_overwrite(tmp_path, monkeypatch):
    """W-D20 (I-D23; §13.10, Q3-40 (a): „istniejący plik bez `overwrite` → `FileExistsError` przed pierwszym
    zapytaniem substratu”): drugi zapis bez `overwrite` → `FileExistsError`, plik bajt w bajt bez zmian, substrat
    bez zapytań; z `overwrite=True` → nowy front zapisany; w katalogu brak plików tymczasowych (zapis atomowy)."""
    p = _build("cifar100", substrate=FakeSourceSubstrate(), out_dir=tmp_path)
    before = p.read_bytes()
    monkeypatch.setitem(TABLE, (1, 0, "b"), (1.5, 4.0))
    sub = FakeSourceSubstrate()
    with pytest.raises(FileExistsError):
        _build("cifar100", substrate=sub, out_dir=tmp_path)
    assert p.read_bytes() == before
    assert sub.queries == []
    sub2 = FakeSourceSubstrate()
    p2 = _build("cifar100", substrate=sub2, out_dir=tmp_path, overwrite=True)
    assert p2 == p and (1.5, 4.0) in _front(_read(p))
    assert sub2.queries, "overwrite=True: front policzony na nowo"
    assert sorted(x.name for x in tmp_path.iterdir()) == [p.name]


def test_W_D20_explicit_overwrite_false_refused(tmp_path):
    """W-D20 (§13.10: `overwrite: bool = False`): jawne `overwrite=False` działa jak domyślne — `FileExistsError`."""
    _build("cifar100", substrate=FakeSourceSubstrate(), out_dir=tmp_path)
    with pytest.raises(FileExistsError):
        _build("cifar100", substrate=FakeSourceSubstrate(), out_dir=tmp_path, overwrite=False)


def test_W_D20_other_dataset_file_not_a_conflict(tmp_path):
    """W-D20 (nazwa pliku per zbiór): front cifar100 w katalogu nie blokuje frontu ImageNet16-120 (bez
    `overwrite`); dwa pliki."""
    _build("cifar100", substrate=FakeSourceSubstrate(), out_dir=tmp_path)
    _build("ImageNet16-120", substrate=FakeSourceSubstrate("ImageNet16-120"), out_dir=tmp_path)
    assert sorted(x.name for x in tmp_path.iterdir()) == [
        "oracle__nb201_ImageNet16-120_v006.json", "oracle__nb201_cifar100_v006.json"]


# --- W-D20: source_commit na tymczasowym repo git (§13.11, Q3-43) ---------------------------------------

FRONT_CODE_DIRS = ("implementation/lib", "implementation/experiments/scripts",
                   "implementation/experiments/analysis_v005", "implementation/experiments/analysis_v006")
OUTSIDE = ("notes/plan.md", "implementation/experiments/configs/x.yaml", "implementation/experiments/results/r.json",
           "implementation/library_notes/x.md", "README.md")


def _git(repo: Path, *args) -> str:
    env = dict(os.environ)
    env.pop("GIT_DIR", None)
    env.pop("GIT_WORK_TREE", None)
    return subprocess.run(["git", "-C", str(repo), "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                           "-c", "commit.gpgsign=false", "-c", "core.autocrlf=false", *args],
                          capture_output=True, text=True, env=env, check=True).stdout.strip()


@pytest.fixture
def code_repo(tmp_path):
    """Tymczasowe repo o układzie katalogów z §13.11: po jednym pliku śledzonym w każdym katalogu kodu frontu i poza
    nimi; jeden commit, czyste drzewo. Zwraca (repo, sha HEAD)."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    for rel in (*(f"{d}/mod.py" for d in FRONT_CODE_DIRS), *OUTSIDE):
        p = repo / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("x = 1\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "init")
    assert _git(repo, "status", "--porcelain") == ""
    return repo, _git(repo, "rev-parse", "HEAD")


def _commit_of(repo: Path, tmp_path: Path, name: str = "out") -> str:
    p = _build("cifar100", substrate=FakeSourceSubstrate(), out_dir=tmp_path / name, repo=repo)
    return _read(p)["source_commit"]


def test_W_D20_source_commit_clean_tree_is_full_head_sha(code_repo, tmp_path):
    """W-D20 (§13.11, Q3-43: „pełny 40-znakowy sha HEAD”; §13.12 Q3-44: `repo=` argument nazwany): czyste drzewo →
    `source_commit` = `git rev-parse HEAD` tymczasowego repo (40 znaków hex, bez przyrostka)."""
    repo, head = code_repo
    got = _commit_of(repo, tmp_path)
    assert re.fullmatch(r"[0-9a-f]{40}", got), got
    assert got == head


@pytest.mark.parametrize("d", FRONT_CODE_DIRS)
def test_W_D20_source_commit_dirty_on_modified_tracked_file(d, code_repo, tmp_path):
    """W-D20 (§13.11: „przyrostek `-dirty`, gdy `git status --porcelain` zgłasza zmiany … w” katalogach kodu frontu):
    zmieniony plik śledzony w katalogu `d` → `<sha HEAD>-dirty`."""
    repo, head = code_repo
    (repo / d / "mod.py").write_text("x = 2\n", encoding="utf-8")
    assert _commit_of(repo, tmp_path) == f"{head}-dirty"


@pytest.mark.parametrize("d", FRONT_CODE_DIRS)
def test_W_D20_source_commit_dirty_on_untracked_file(d, code_repo, tmp_path):
    """W-D20 (§13.11: „(także pliki nieśledzone)”): nowy nieśledzony plik w podkatalogu `d` → `<sha HEAD>-dirty`."""
    repo, head = code_repo
    new = repo / d / "new_pkg" / "new.py"
    new.parent.mkdir(parents=True)
    new.write_text("y = 1\n", encoding="utf-8")
    assert _commit_of(repo, tmp_path) == f"{head}-dirty"


def test_W_D20_source_commit_dirty_on_staged_uncommitted_change(code_repo, tmp_path):
    """W-D20 (§13.11, `git status --porcelain` zgłasza też zmiany w indeksie): zmiana dodana `git add`, bez commitu,
    w `implementation/lib` → `-dirty`."""
    repo, head = code_repo
    (repo / FRONT_CODE_DIRS[0] / "mod.py").write_text("x = 3\n", encoding="utf-8")
    _git(repo, "add", "-A")
    assert _commit_of(repo, tmp_path) == f"{head}-dirty"


@pytest.mark.parametrize("rel", OUTSIDE)
@pytest.mark.parametrize("kind", ["modified", "untracked"])
def test_W_D20_source_commit_clean_when_change_outside_code_dirs(rel, kind, code_repo, tmp_path):
    """W-D20 (§13.11: `-dirty` tylko dla zmian w czterech katalogach kodu frontu): zmiana pliku śledzonego albo nowy
    plik nieśledzony poza nimi (notatki, `configs`, `results`, katalog o wspólnym prefiksie nazwy
    `implementation/library_notes`, korzeń) → sam sha HEAD, bez przyrostka."""
    repo, head = code_repo
    p = repo / rel
    if kind == "untracked":
        p = p.with_name("new_" + p.name)
    p.write_text("changed\n", encoding="utf-8")
    assert _commit_of(repo, tmp_path) == head


def test_W_D20_dirty_suffix_does_not_change_front_or_sha256(code_repo, tmp_path):
    """W-D20 (§13.11: `-dirty` dotyczy tylko `source_commit`): front i `sha256` z czystego i brudnego drzewa
    są identyczne (sha256 pokrywa wyłącznie `front`)."""
    repo, head = code_repo
    a = _read(_build("cifar100", substrate=FakeSourceSubstrate(), out_dir=tmp_path / "a", repo=repo))
    (repo / FRONT_CODE_DIRS[1] / "mod.py").write_text("x = 9\n", encoding="utf-8")
    b = _read(_build("cifar100", substrate=FakeSourceSubstrate(), out_dir=tmp_path / "b", repo=repo))
    assert a["source_commit"] == head and b["source_commit"] == f"{head}-dirty"
    assert a["front"] == b["front"] and a["sha256"] == b["sha256"]


# --- W-D20: strażnik hashu G6a — stages.check_front_for_hash (§13.11) ----------------------------------

GOOD_SHA = "0123456789abcdef0123456789abcdef01234567"


def _stages():
    return importlib.import_module("p3net.v006.stages")


def _front_file(tmp_path: Path, *, source_commit: str = GOOD_SHA, front=None, sha256: str | None = None,
                name: str = "oracle__nb201_cifar100_v006.json") -> Path:
    """Plik frontu I-D23 zapisany w teście (pola z I-D23 i §13.10), niezależnie od `build_source_front`;
    `sha256` liczony z kanonicznego JSON-u `front`, chyba że podany wprost."""
    front = [list(p) for p in (EXPECTED_FRONT if front is None else front)]
    canon = json.dumps(front, sort_keys=True, separators=(",", ":"))
    data = {"search_space": "NB201/cifar100", "front": front, "n_enumerated": 12, "n_valid": 10,
            "objectives": OBJECTIVES, "seconds": 0.1, "dataset": "cifar100", "source_seed": SEED_A,
            "substrate": "NB201SourceSubstrate", "source_commit": source_commit,
            "sha256": hashlib.sha256(canon.encode("utf-8")).hexdigest() if sha256 is None else sha256}
    p = tmp_path / name
    p.write_text(json.dumps(data, indent=1), encoding="utf-8")
    return p


def test_W_D20_check_front_for_hash_accepts_valid_file(tmp_path):
    """W-D20 (§13.11 strażnik hashu G6a): plik z `source_commit` = 40 znaków hex bez przyrostka i zgodnym `sha256`
    → `check_front_for_hash` zwraca `None`; plik bez zmian."""
    p = _front_file(tmp_path)
    before = p.read_bytes()
    assert _stages().check_front_for_hash(p) is None
    assert p.read_bytes() == before


def test_W_D20_check_front_for_hash_refuses_dirty(tmp_path):
    """W-D20 (§13.11: „`ValueError`, gdy `source_commit` kończy się na `-dirty`”): `<40 hex>-dirty` → `ValueError`
    (front z kodu spoza commitu nie wchodzi do hashu G6a), mimo zgodnego `sha256`."""
    with pytest.raises(ValueError):
        _stages().check_front_for_hash(_front_file(tmp_path, source_commit=GOOD_SHA + "-dirty"))


@pytest.mark.parametrize("commit", [
    GOOD_SHA[:7],                 # skrócony sha
    GOOD_SHA[:39],                # 39 znaków
    GOOD_SHA + "0",               # 41 znaków
    "g" * 40,                     # nie-hex
    "",                           # pusty
    GOOD_SHA + "-modified",       # inny przyrostek
    GOOD_SHA + "\n",              # biały znak na końcu
    " " + GOOD_SHA,               # biały znak na początku
    "-dirty",                     # sam przyrostek
])
def test_W_D20_check_front_for_hash_refuses_bad_commit_format(commit, tmp_path):
    """W-D20 (§13.11: „`ValueError`, gdy `source_commit` … nie jest 40 znakami hex (z ewentualnym przyrostkiem)”):
    każdy format inny niż `[0-9a-f]{40}` (z `-dirty` odrzucanym osobno) → `ValueError`."""
    with pytest.raises(ValueError):
        _stages().check_front_for_hash(_front_file(tmp_path, source_commit=commit))


@pytest.mark.parametrize("case", ["front_changed", "sha_changed", "sha_of_other_serialization"])
def test_W_D20_check_front_for_hash_refuses_sha256_mismatch(case, tmp_path):
    """W-D20 (§13.11: „`ValueError`, gdy … sha256 `front` ≠ zapisanemu”; kanoniczny JSON jak `strengths_hash`):
    front zmieniony po zapisie `sha256`; `sha256` podmieniony; `sha256` liczony z niekanonicznej serializacji
    (`json.dumps` z domyślnymi separatorami) → `ValueError`."""
    if case == "front_changed":
        p = _front_file(tmp_path)
        data = _read(p)
        data["front"][0][1] = 8.0
        p.write_text(json.dumps(data), encoding="utf-8")
    elif case == "sha_changed":
        p = _front_file(tmp_path, sha256="f" * 64)
    else:
        front = [list(x) for x in EXPECTED_FRONT]
        p = _front_file(tmp_path, sha256=hashlib.sha256(json.dumps(front).encode("utf-8")).hexdigest())
    with pytest.raises(ValueError):
        _stages().check_front_for_hash(p)


def test_W_D20_built_front_on_clean_repo_passes_check_and_dirty_fails(code_repo, tmp_path):
    """W-D20 (I-D23 + §13.11, spójność): plik zbudowany przez `build_source_front` na czystym tymczasowym repo
    przechodzi `check_front_for_hash`; zbudowany po zmianie w `implementation/lib` — `ValueError`."""
    repo, _ = code_repo
    clean = _build("cifar100", substrate=FakeSourceSubstrate(), out_dir=tmp_path / "clean", repo=repo)
    assert _stages().check_front_for_hash(clean) is None
    (repo / FRONT_CODE_DIRS[0] / "mod.py").write_text("x = 5\n", encoding="utf-8")
    dirty = _build("cifar100", substrate=FakeSourceSubstrate(), out_dir=tmp_path / "dirty", repo=repo)
    with pytest.raises(ValueError):
        _stages().check_front_for_hash(dirty)


@pytest.mark.parametrize("state", ["clean", "dirty"])
def test_W_D20_source_commit_helper_matches_file_field(state, code_repo, tmp_path):
    """W-D20 (§13.12: „`source_commit` liczy pomocnik `source_commit(repo) -> str`”): wynik pomocnika na tymczasowym
    repo = pole `source_commit` pliku zbudowanego z tym samym `repo`; czyste drzewo → sha HEAD, zmiana
    w `implementation/experiments/scripts` → `<sha HEAD>-dirty`."""
    repo, head = code_repo
    if state == "dirty":
        (repo / FRONT_CODE_DIRS[1] / "mod.py").write_text("x = 4\n", encoding="utf-8")
    helper = _mod().source_commit(repo)
    assert helper == (head if state == "clean" else f"{head}-dirty")
    assert _commit_of(repo, tmp_path) == helper


@pytest.mark.parametrize("field", ["source_commit", "sha256"])
def test_W_D20_check_front_for_hash_refuses_missing_field(field, tmp_path):
    """W-D20 (§13.12, Q3-45 (ii): „brak `source_commit` albo `sha256` → `ValueError` w `check_front_for_hash`”):
    poprawny plik bez jednego z pól → `ValueError` (nie `KeyError`)."""
    p = _front_file(tmp_path)
    data = _read(p)
    del data[field]
    p.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(ValueError) as exc:
        _stages().check_front_for_hash(p)
    assert not isinstance(exc.value, KeyError)


@pytest.mark.parametrize("commit", [GOOD_SHA.upper(), GOOD_SHA[:20] + GOOD_SHA[20:].upper(),
                                    GOOD_SHA.upper() + "-dirty", GOOD_SHA + "-DIRTY"])
def test_W_D20_check_front_for_hash_refuses_uppercase(commit, tmp_path):
    """W-D20 (§13.12, Q3-45 (iii): „dokładnie `[0-9a-f]{40}` z opcjonalnym `-dirty`; wielkie litery hex →
    `ValueError`”): sha wielkimi literami, mieszany, wielkimi z `-dirty` i przyrostek `-DIRTY` → `ValueError`;
    kontrola: ten sam sha małymi literami przechodzi."""
    with pytest.raises(ValueError):
        _stages().check_front_for_hash(_front_file(tmp_path, source_commit=commit))
    assert _stages().check_front_for_hash(_front_file(tmp_path, source_commit=GOOD_SHA, name="ok.json")) is None
