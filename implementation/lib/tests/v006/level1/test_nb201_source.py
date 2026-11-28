"""Testy poziomu 1: `p3net.v006.benchmarks.nb201_source` (W-B1–W-B7, sesja 3).

Źródła: `notes/plans/v006/g3/v006-interfaces.md` §11.1 (sygnatury i tabela W-B); rejestr G1 (`G1-O6`, `G1-T6`,
`G1-V6 (v)`, wiersz „Wykluczone wszędzie”); rejestr G2 (`G2-D12 D1`); HW-NAS-Bench (Li i in., ICLR 2021) §3.1:
„varies the feature map sizes and the dimensions of the final fully-connected layer to handle its considered three
datasets (i.e., CIFAR-10, CIFAR-100 …, and ImageNet16-120 …)” (s. 4) — koszt sprzętowy jest osobny dla każdego zbioru.

Dane: wyłącznie atrapy — `FakeNATS` (atrapa API `nats_bench`, rejestruje zbiór, `hp`, `is_random`, `setname`)
i `FakeEnergy` (sztuczna tablica energii). Wartości atrap są syntetyczne, nie pochodzą z żadnego benchmarku.
Wyjątek (W-B5): prawdziwy pickle HW-NAS-Bench, tylko klucze `cifar100` i `ImageNet16-120`, marker `nb201_data`.

Wstrzyknięcie atrap (runda 2, `g4/v006-g4-answers.md` Q3-01, Q3-02; interfejs §11.4 I-B1): atrapa API przez
parametr `api=...`; tablica energii = ścieżka czytana przez v005 `NB201Energy`, który test podmienia atrapą
(w `p3net.v005.benchmarks` i, jeśli zaimportowany, w przestrzeni nazw modułu v006). `nats_bench.create` jest
podmienione na rejestrator: przy podanym `api` nie może być wołane.
"""

from __future__ import annotations

import builtins
import hashlib
import importlib
import io
import itertools
import random
from pathlib import Path
from statistics import mean

import pytest

from p3net.problem.genotype import Genotype
from p3net.v005 import benchmarks as v005_benchmarks
from p3net.v005.benchmarks import DEFAULT_TABLE as V005_DEFAULT_TABLE
from p3net.v005.benchmarks import HWNASBENCH_SHA256, OPS, arch_str

MODULE = "p3net.v006.benchmarks.nb201_source"
SOURCES = ("cifar100", "ImageNet16-120")
EXCLUDED = ("cifar10", "cifar10-valid")
SEEDS = (777, 888)
G_A = Genotype(values=(3, 1, 0, 2, 4, 1))
G_B = Genotype(values=(0, 0, 2, 3, 3, 4))


# --- atrapy ------------------------------------------------------------------------------------------

_ALL_ARCHS = [
    arch_str(Genotype(values=v)) for v in itertools.product(range(len(OPS)), repeat=6)
]
_INDEX = {a: i for i, a in enumerate(_ALL_ARCHS)}
_SET_OFFSET = {"x-valid": 0.0, "x-test": 1.5, "ori-test": 2.5, "train": 10.0}
_SEED_OFFSET = {777: 0.11, 888: -0.07}
_DS_OFFSET = {"cifar100": 0.0, "ImageNet16-120": 5.0, "cifar10-valid": 20.0, "cifar10": 25.0}
_HP_OFFSET = {"200": 0.0, "12": -20.0, "01": -30.0, "90": -5.0}


def fake_acc(dataset: str, index: int, seed: int, setname: str, hp: str = "200") -> float:
    """Syntetyczna dokładność [%], różna dla zbioru, seeda, podzbioru i liczby epok."""
    seed_off = _SEED_OFFSET.get(seed, 0.5 + 1e-3 * seed)
    return 40.0 + (index % 97) * 0.3 + seed_off + _SET_OFFSET[setname] + _DS_OFFSET[dataset] + _HP_OFFSET[hp]


def fake_energy(dataset: str, arch: str) -> float:
    return 1.0 + _INDEX[arch] * 1e-3 + {"cifar100": 0.0, "ImageNet16-120": 7.0}.get(dataset, 50.0)


def _arch_of(arch_or_index) -> int:
    if isinstance(arch_or_index, int) and not isinstance(arch_or_index, bool):
        return arch_or_index
    s = arch_or_index if isinstance(arch_or_index, str) else arch_or_index.tostr()
    return _INDEX[s]


class FakeArchResults:
    def __init__(self, api: "FakeNATS", index: int, hp: str):
        self._api, self._index, self._hp = api, index, hp

    def get_metrics(self, dataset, setname, iepoch=None, is_random=False):
        self._api._record("get_metrics", dataset=dataset, setname=setname, iepoch=iepoch, is_random=is_random,
                          hp=self._hp)
        if self._api.missing_xvalid and setname == "x-valid":
            return None
        seeds = self._api._seeds_for(is_random)
        return {
            "accuracy": mean(fake_acc(dataset, self._index, s, setname, str(self._hp)) for s in seeds),
            "loss": 1.0,
            "cur_time": 0.0,
            "all_time": 0.0,
        }

    def get_dataset_seeds(self, dataset):
        self._api._record("get_dataset_seeds", dataset=dataset, hp=self._hp)
        return list(SEEDS)

    def get_compute_costs(self, dataset):
        self._api._record("get_compute_costs", dataset=dataset, hp=self._hp)
        return {"flops": 1.0, "params": 1.0, "latency": 0.01}


class FakeNATS:
    """Atrapa API `nats_bench` (przestrzeń tss): rejestruje każde wywołanie z danymi zbioru.

    `is_random`: `True` → losowy seed (zakazane, W-B6; atrapa zwraca wynik z `random.Random()`, żeby wynik był
    niedeterministyczny), `False` → średnia po seedach 777 i 888, liczba → ten seed (każda liczba — celowo
    łagodniej niż `api_utils.py:876-880`, żeby test W-B3 sprawdzał adapter, nie API).
    """

    def __init__(self, *, missing_xvalid: bool = False, xvalid_mode: str = "absent"):
        self.calls: list[dict] = []
        self.unsupported: list[str] = []
        self.missing_xvalid = missing_xvalid
        self.xvalid_mode = xvalid_mode  # "absent" (brak kluczy valid-*) albo "none" (valid-accuracy = None)

    def _record(self, method: str, **kw):
        self.calls.append({"method": method, **kw})

    def _seeds_for(self, is_random):
        if is_random is True:
            return [random.Random().choice(SEEDS)]
        if is_random is False:
            return list(SEEDS)
        if isinstance(is_random, int):
            # atrapa przyjmuje każdy seed (w NATS seed 999 istnieje dla części architektur, `g2` G2-D2a),
            # więc odmowa seeda spoza SOURCE_SEEDS musi pochodzić z adaptera, nie z API
            return [is_random]
        raise ValueError(f"FakeNATS: nieobsługiwane is_random={is_random!r}")

    # API -------------------------------------------------------------------------------------------
    def __len__(self):
        return len(_ALL_ARCHS)

    def query_index_by_arch(self, arch):
        self._record("query_index_by_arch")
        return _arch_of(arch)

    def arch(self, index):
        self._record("arch")
        return _ALL_ARCHS[index]

    def get_more_info(self, index, dataset, iepoch=None, hp="12", is_random=True):
        self._record("get_more_info", dataset=dataset, iepoch=iepoch, hp=hp, is_random=is_random)
        seeds = self._seeds_for(is_random)
        idx = _arch_of(index)
        out = {
            "train-loss": 1.0,
            "train-accuracy": mean(fake_acc(dataset, idx, s, "train", str(hp)) for s in seeds),
            "train-per-time": 0.0,
            "train-all-time": 0.0,
            "test-loss": 1.0,
            "test-accuracy": mean(fake_acc(dataset, idx, s, "x-test", str(hp)) for s in seeds),
            "test-per-time": 0.0,
            "test-all-time": 0.0,
        }
        if self.missing_xvalid:
            if self.xvalid_mode == "none":
                out.update({"valid-loss": None, "valid-accuracy": None, "valid-per-time": None,
                            "valid-all-time": None})
        else:
            out.update({
                "valid-loss": 1.0,
                "valid-accuracy": mean(fake_acc(dataset, idx, s, "x-valid", str(hp)) for s in seeds),
                "valid-per-time": 0.0,
                "valid-all-time": 0.0,
            })
        return out

    def query_meta_info_by_index(self, arch_index, hp="12"):
        self._record("query_meta_info_by_index", hp=hp)
        return FakeArchResults(self, _arch_of(arch_index), hp)

    def get_cost_info(self, index, dataset, hp="12"):
        self._record("get_cost_info", dataset=dataset, hp=hp)
        return {"flops": 1.0, "params": 1.0, "latency": 0.01, "T-train@epoch": 0.0, "T-train@total": 0.0,
                "T-ori-test@epoch": 0.0, "T-ori-test@total": 0.0}

    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)
        self.unsupported.append(name)
        raise AttributeError(f"FakeNATS: metoda {name!r} nie jest w atrapie (zob. QUESTIONS_3.md Q3-01)")

    # pomocnicze ------------------------------------------------------------------------------------
    def datasets(self):
        return {c["dataset"] for c in self.calls if "dataset" in c}


class FakeEnergy:
    """Atrapa czytnika v005 `NB201Energy(path)`; tablice rejestrowane w `REGISTRY` po ścieżce."""

    REGISTRY: dict[str, tuple[str, dict]] = {}
    OPENED: list[str] = []
    QUERIES: list[str] = []

    def __init__(self, path=None):
        key = str(Path(path).resolve()) if path is not None else "<None>"
        FakeEnergy.OPENED.append(key)
        if key not in FakeEnergy.REGISTRY:
            raise FileNotFoundError(f"FakeEnergy: brak tablicy {key}")
        self._dataset, self._meta = FakeEnergy.REGISTRY[key]
        self._path = key

    def __len__(self):
        return len(_ALL_ARCHS)

    def metadata(self):
        return dict(self._meta)

    def energy(self, g):
        FakeEnergy.QUERIES.append(self._path)
        return fake_energy(self._dataset, arch_str(g))


class OpenRecorder:
    """Rejestruje ścieżki otwierane przez `open` / `io.open` (także `Path.open`, `read_text`)."""

    def __init__(self):
        self.paths: list[str] = []

    def install(self, monkeypatch):
        real_open = builtins.open

        def rec_open(file, *args, **kwargs):
            if isinstance(file, (str, bytes, Path)):
                self.paths.append(str(file))
            return real_open(file, *args, **kwargs)

        monkeypatch.setattr(builtins, "open", rec_open)
        monkeypatch.setattr(io, "open", rec_open)


# --- fikstury ----------------------------------------------------------------------------------------


@pytest.fixture
def src():
    """Moduł v006 (import w teście, żeby brak modułu był błędem testu, nie kolekcji)."""
    return importlib.import_module(MODULE)


@pytest.fixture
def env(monkeypatch, tmp_path, src):
    """Podmiana `nats_bench.create` i `NB201Energy` na atrapy; zwraca obiekt z atrapami i pomocnikami."""
    import nats_bench

    state = {"api": FakeNATS(), "default_api": FakeNATS(), "create_calls": []}

    def fake_create(*args, **kwargs):
        state["create_calls"].append((args, kwargs))
        return state["default_api"]

    monkeypatch.setattr(nats_bench, "create", fake_create)
    if hasattr(src, "create"):
        monkeypatch.setattr(src, "create", fake_create)
    if hasattr(src, "nats_bench"):
        monkeypatch.setattr(src.nats_bench, "create", fake_create)
    monkeypatch.setattr(v005_benchmarks, "NB201Energy", FakeEnergy)
    if hasattr(src, "NB201Energy"):
        monkeypatch.setattr(src, "NB201Energy", FakeEnergy)
    FakeEnergy.REGISTRY = {}
    FakeEnergy.OPENED = []
    FakeEnergy.QUERIES = []

    class Env:
        api = state["api"]
        default_api = state["default_api"]
        create_calls = state["create_calls"]
        data_dir = tmp_path / "nats_cache"

        @staticmethod
        def table(dataset: str, meta_dataset: str | None = "same", **extra) -> Path:
            """Sztuczna tablica energii dla `dataset`; `meta_dataset` = wpis `dataset` w metadanych."""
            p = tmp_path / f"fake_energy_{dataset}_{meta_dataset}.json"
            p.write_text("{}", encoding="utf-8")
            meta = {"decision": "G1-O6", **extra}
            if meta_dataset == "same":
                meta["dataset"] = dataset
            elif meta_dataset is not None:
                meta["dataset"] = meta_dataset
            FakeEnergy.REGISTRY[str(p.resolve())] = (dataset, meta)
            return p

        @staticmethod
        def make(dataset: str, seed=777, **kw):
            kw.setdefault("energy_table", Env.table(dataset))
            kw.setdefault("api", Env.api)
            return src.NB201SourceSubstrate(dataset, seed=seed, data_dir=Env.data_dir, **kw)

    Env.data_dir.mkdir()
    return Env


def _index(g: Genotype) -> int:
    return _INDEX[arch_str(g)]


# --- W-B1 --------------------------------------------------------------------------------------------


def test_W_B1_W_B3_constants(src):
    """W-B1, W-B3 (G1-O6; G2-D12 D1): `SOURCE_DATASETS = ("cifar100", "ImageNet16-120")`,
    `SOURCE_SEEDS = (777, 888)`, `EPOCHS = 200` (wersje 12-epokowe odrzucone)."""
    assert tuple(src.SOURCE_DATASETS) == SOURCES
    assert tuple(src.SOURCE_SEEDS) == SEEDS
    assert src.EPOCHS == 200


@pytest.mark.parametrize("dataset", ["cifar10", "cifar10-valid", "cifar100-valid", "ImageNet16-120-valid", "CIFAR100"])
def test_W_B1_excluded_dataset_raises_before_any_data_access(env, src, dataset):
    """W-B1 (G1-O6; rejestr „Wykluczone wszędzie”): tylko `cifar100`, `ImageNet16-120`; `cifar10`
    i `cifar10-valid` (i każda inna nazwa) → `ValueError` **przed jakimkolwiek odczytem danych**: zero wywołań
    API, zero utworzeń API, zero odczytów tablicy energii i zero otwartych plików."""
    rec = OpenRecorder()
    table = env.table("cifar100")
    with pytest.MonkeyPatch.context() as mp:
        rec.install(mp)
        with pytest.raises(ValueError):
            s = src.NB201SourceSubstrate(dataset, seed=777, data_dir=env.data_dir, energy_table=table, api=env.api)
            s.query(G_A)
    assert env.create_calls == [], "API nats_bench utworzone przed odrzuceniem zbioru"
    assert env.api.calls == [], f"wywołania API przed odrzuceniem: {env.api.calls}"
    assert FakeEnergy.OPENED == [], "tablica energii czytana przed odrzuceniem"
    assert rec.paths == [], f"pliki otwarte przed odrzuceniem: {rec.paths}"


@pytest.mark.parametrize("dataset", EXCLUDED)
def test_W_B1_energy_functions_refuse_excluded_datasets(src, tmp_path, dataset):
    """W-B1 (G1-O6; „Wykluczone wszędzie”) dla funkcji tablic: `energy_table_path` i `build_source_energy_table`
    dla `cifar10` / `cifar10-valid` → `ValueError`, zanim pickle zostanie otwarty (podana ścieżka nie istnieje,
    więc otwarcie dałoby `FileNotFoundError`, nie `ValueError`)."""
    with pytest.raises(ValueError):
        src.energy_table_path(dataset)
    with pytest.raises(ValueError):
        src.build_source_energy_table(dataset, pickle_path=tmp_path / "does_not_exist.pickle",
                                      nats_index=lambda arch: 0, out_path=tmp_path / "out.json")
    assert not (tmp_path / "out.json").exists()


def test_W_B5_nats_index_is_mandatory(src, tmp_path):
    """W-B5 / §11.4 I-B2 (Q3-05): `nats_index` jest obowiązkowym argumentem nazwanym — bez niego wywołanie się
    nie wiąże (`TypeError`), więc tablica nie powstanie bez sprawdzenia indeksów z NATS."""
    with pytest.raises(TypeError):
        src.build_source_energy_table("cifar100", pickle_path=tmp_path / "does_not_exist.pickle",
                                      out_path=tmp_path / "out.json")
    assert not (tmp_path / "out.json").exists()


@pytest.mark.parametrize("dataset", SOURCES)
def test_W_B1_default_api_is_nats_create_tss(env, src, dataset):
    """§11.4 I-B1: `api=None` → `nats_bench.create(data_dir, "tss", fast_mode=True, verbose=False)`; przy podanym
    `api` fabryka nie jest wołana."""
    s = env.make(dataset, seed=777)
    s.query(G_A)
    assert env.create_calls == [], "nats_bench.create wołane mimo podanego api"
    s2 = src.NB201SourceSubstrate(dataset, seed=777, data_dir=env.data_dir, energy_table=env.table(dataset))
    s2.query(G_A)
    assert len(env.create_calls) == 1, env.create_calls
    args, kwargs = env.create_calls[0]
    bound = dict(zip(("file_path_or_dict", "search_space", "fast_mode", "verbose"), args)) | kwargs
    assert Path(bound["file_path_or_dict"]) == Path(env.data_dir)
    assert bound["search_space"] == "tss"
    assert bound.get("fast_mode") is True and bound.get("verbose") is False
    assert env.default_api.calls and env.default_api.datasets() == {dataset}


@pytest.mark.parametrize("dataset", SOURCES)
def test_W_B1_instance_name(env, dataset):
    """W-B1 / I-S7 (§10): `instance_name()` = `"NB201/<dataset>"` — nazwa rozpoznawana przez strażnika źródeł."""
    assert env.make(dataset).instance_name() == f"NB201/{dataset}"


# --- W-B2 --------------------------------------------------------------------------------------------


@pytest.mark.parametrize("dataset", SOURCES)
def test_W_B2_f1_is_100_minus_xvalid_accuracy_at_200_epochs(env, dataset):
    """W-B2 (G1-O6; `api_topology.py:311-317` wg §11): f1 = 100 − `valid-accuracy` ze zbioru `x-valid` po 200
    epokach (`hp="200"`); atrapa daje różne wartości dla `x-valid`, `x-test`, `ori-test`, `train` i dla `hp`,
    więc inny podzbiór albo inna liczba epok daje inne f1."""
    s = env.make(dataset, seed=777)
    f1, _ = s.query(G_A)
    assert f1 == pytest.approx(100.0 - fake_acc(dataset, _index(G_A), 777, "x-valid", "200"), abs=1e-9)
    assert env.api.unsupported == []
    hps = {str(c["hp"]) for c in env.api.calls if "hp" in c}
    assert hps == {"200"}, f"zapytania nie tylko przy 200 epokach: {hps}"
    for c in env.api.calls:
        if c["method"] == "get_metrics":
            assert c["setname"] == "x-valid", c
        if c.get("iepoch") is not None:
            assert c["iepoch"] == 199, c  # ostatnia epoka 200-epokowego treningu


@pytest.mark.parametrize("xvalid_mode", ["absent", "none"])
@pytest.mark.parametrize("dataset", SOURCES)
def test_W_B2_missing_xvalid_raises_never_default(env, dataset, xvalid_mode):
    """W-B2 (G1-O6; `api_topology.py:311-317`: brak `x-valid` → po cichu `valid_info = None`): brak walidacji
    → wyjątek, nigdy wartość domyślna (np. 0, 100, NaN ani wynik `x-test`)."""
    env.api.missing_xvalid = True
    env.api.xvalid_mode = xvalid_mode
    s = env.make(dataset, seed=777)
    with pytest.raises(Exception) as exc:
        s.query(G_A)
    assert "FakeNATS" not in str(exc.value), f"wyjątek z atrapy, nie z adaptera: {exc.value}"
    assert env.api.unsupported == []


# --- W-B3 --------------------------------------------------------------------------------------------


@pytest.mark.parametrize("seed", SEEDS)
@pytest.mark.parametrize("dataset", SOURCES)
def test_W_B3_seed_selects_that_trial(env, dataset, seed):
    """W-B3 (G1-O6, G1-V6 (v), G2-D12 D1): `seed=s` zwraca wynik seeda s — wywołanie z `is_random=s`
    (liczba, nie `True`/`False`)."""
    s = env.make(dataset, seed=seed)
    f1, _ = s.query(G_A)
    assert f1 == pytest.approx(100.0 - fake_acc(dataset, _index(G_A), seed, "x-valid"), abs=1e-9)
    rnd = [c["is_random"] for c in env.api.calls if "is_random" in c]
    assert rnd, "brak zapytań z is_random"
    assert all(r == seed and not isinstance(r, bool) for r in rnd), rnd


@pytest.mark.parametrize("dataset", SOURCES)
def test_W_B3_seed_none_is_mean_over_seeds(env, dataset):
    """W-B3 (G1-O6; §11.1: „seed=None → średnia po seedach (is_random=False) — tylko dla runów selekcji”)."""
    s = env.make(dataset, seed=None)
    f1, _ = s.query(G_A)
    expected = 100.0 - mean(fake_acc(dataset, _index(G_A), x, "x-valid") for x in SEEDS)
    assert f1 == pytest.approx(expected, abs=1e-9)
    rnd = [c["is_random"] for c in env.api.calls if "is_random" in c]
    assert rnd and all(r is False for r in rnd), rnd


@pytest.mark.parametrize("seed", [0, 1, 999, 62, 122, 181, -1, True])
@pytest.mark.parametrize("dataset", SOURCES)
def test_W_B3_seed_outside_list_raises(env, src, dataset, seed):
    """W-B3 (G1-O6, G2-D12 D1): seed spoza `SOURCE_SEEDS` → `ValueError` (przy konstrukcji albo najpóźniej przy
    pierwszym zapytaniu). 999 istnieje w NATS dla części architektur (`g2` G2-D2a) — mimo to odrzucony;
    `True` oznaczałby `is_random=True` (losowy seed)."""
    with pytest.raises(ValueError):
        s = src.NB201SourceSubstrate(dataset, seed=seed, data_dir=env.data_dir, energy_table=env.table(dataset),
                                    api=env.api)
        s.query(G_A)
    assert all(c.get("is_random") is not True for c in env.api.calls)


# --- W-B4 --------------------------------------------------------------------------------------------


@pytest.mark.parametrize("dataset", SOURCES)
def test_W_B4_f2_is_energy_of_same_dataset(env, dataset):
    """W-B4 (G1-O6; Li i in. 2021 §3.1, s. 4 — koszt osobno dla każdego zbioru): f2 = `edgegpu_energy`
    tego samego zbioru z podanej tablicy."""
    table = env.table(dataset)
    s = env.make(dataset, seed=777, energy_table=table)
    _, f2 = s.query(G_B)
    assert f2 == pytest.approx(fake_energy(dataset, arch_str(G_B)), abs=1e-12)
    assert FakeEnergy.OPENED and set(FakeEnergy.OPENED) == {str(table.resolve())}


@pytest.mark.parametrize(
    "dataset,meta_dataset",
    [
        ("cifar100", "ImageNet16-120"),
        ("ImageNet16-120", "cifar100"),
        ("cifar100", "cifar10"),
        ("ImageNet16-120", "cifar10"),
        ("cifar100", None),
    ],
)
def test_W_B4_table_metadata_dataset_mismatch_raises(env, src, dataset, meta_dataset):
    """W-B4 (G1-O6): metadane tablicy mają `dataset` zgodny z adapterem, inaczej `ValueError` — także tablica
    v005 (`dataset` = cifar10) i tablica bez pola `dataset` (brak zgodności = niezgodność)."""
    bad = env.table(dataset, meta_dataset=meta_dataset)
    with pytest.raises(ValueError):
        s = src.NB201SourceSubstrate(dataset, seed=777, data_dir=env.data_dir, energy_table=bad, api=env.api)
        s.query(G_A)
    assert FakeEnergy.QUERIES == [], "energia odczytana z niezgodnej tablicy"


@pytest.mark.parametrize("dataset", SOURCES)
def test_W_B4_energy_table_path_is_per_dataset(src, dataset):
    """W-B4 (G1-O6; §11.1: `results/benchmark_tables/nb201_energy_<dataset>.json`): osobny plik na zbiór,
    różny od tablicy v005 (`nb201_energy.json`, CIFAR-10)."""
    p = Path(src.energy_table_path(dataset))
    assert p.name == f"nb201_energy_{dataset}.json"
    assert p.parent.parts[-2:] == ("results", "benchmark_tables")
    assert p.resolve() != V005_DEFAULT_TABLE.resolve()
    other = [d for d in SOURCES if d != dataset][0]
    assert Path(src.energy_table_path(other)).resolve() != p.resolve()


@pytest.mark.parametrize("dataset", SOURCES)
def test_W_B4_default_table_is_energy_table_path_never_v005(env, src, dataset):
    """W-B4 (G1-O6): przy `energy_table=None` adapter czyta `energy_table_path(dataset)`, nigdy tablicy v005
    (`DEFAULT_TABLE`, CIFAR-10 = f2 instancji docelowej)."""
    target = Path(src.energy_table_path(dataset)).resolve()
    FakeEnergy.REGISTRY[str(target)] = (dataset, {"dataset": dataset, "decision": "G1-O6"})
    rec = OpenRecorder()
    with pytest.MonkeyPatch.context() as mp:
        rec.install(mp)
        s = src.NB201SourceSubstrate(dataset, seed=777, data_dir=env.data_dir, energy_table=None,
                                     api=env.api)
        _, f2 = s.query(G_A)
    assert f2 == pytest.approx(fake_energy(dataset, arch_str(G_A)), abs=1e-12)
    assert set(FakeEnergy.OPENED) == {str(target)}
    v005_name = V005_DEFAULT_TABLE.name
    assert not any(Path(p).name == v005_name for p in rec.paths), rec.paths


# --- W-B5 (prawdziwy pickle HW-NAS-Bench, tylko cifar100 / ImageNet16-120) ------------------------------


def _pickle_or_skip(src) -> Path:
    p = Path(src.HWNASBENCH_FILE)
    if not p.exists():
        pytest.skip(f"brak pickla HW-NAS-Bench: {p}")
    return p


@pytest.mark.nb201_data
def test_W_B5_pickle_sha256_equals_v005(src):
    """W-B5 (v005 BM-2): sha256 pickla `HWNASBENCH_FILE` = `HWNASBENCH_SHA256` z v005 (ten sam plik źródłowy)."""
    p = _pickle_or_skip(src)
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    assert h == HWNASBENCH_SHA256


@pytest.fixture(scope="module")
def nats_index():
    """Prawdziwy indeks NATS (tylko `query_index_by_arch`, metadane topologii), utworzony jak domyślne API adaptera
    (§11.4 I-B1: `nats_bench.create(data_dir, "tss", fast_mode=True, verbose=False)`, `data_dir = DEFAULT_DATA_DIR`).
    Żadnych wartości dokładności ani kosztu nie odczytuje."""
    import nats_bench

    src = importlib.import_module(MODULE)
    api = nats_bench.create(str(src.DEFAULT_DATA_DIR), "tss", fast_mode=True, verbose=False)
    return api.query_index_by_arch


@pytest.fixture
def built_table(src, tmp_path):
    """Buduje tablicę źródłową z prawdziwego pickla do `out_path` w katalogu tymczasowym (§11.4 I-B2), nie do
    `results/`; sprawdza, że plik pod `energy_table_path(dataset)` nie został przy tym utworzony ani zmieniony."""

    def build(dataset: str, index_fn):
        pickle_path = _pickle_or_skip(src)
        out = tmp_path / f"nb201_energy_{dataset}.json"
        default = Path(src.energy_table_path(dataset))
        before = default.stat().st_mtime_ns if default.exists() else None
        src.build_source_energy_table(dataset, pickle_path=pickle_path, nats_index=index_fn, out_path=out)
        assert out.exists(), "tablica nie zapisana w out_path"
        after = default.stat().st_mtime_ns if default.exists() else None
        assert after == before, f"build_source_energy_table zmienił {default} mimo out_path"
        return v005_benchmarks.NB201Energy(out)

    return build


@pytest.mark.nb201_data
@pytest.mark.parametrize("dataset", SOURCES)
def test_W_B5_table_has_15625_entries_and_source_metadata(built_table, nats_index, dataset):
    """W-B5 (v005 BM-2) i §11.1 / §11.4 I-B3 (metadane nadpisane): tablica ma 15 625 wpisów; metadane: `dataset` =
    zbiór źródłowy, `decision` = `"G1-O6"`, `input_resolution` = `None` (config pickla ma tylko `name`, `C`, `N`,
    `num_classes` — odpowiedź Q3-06; stała v005 `32` byłaby fałszywa)."""
    t = built_table(dataset, nats_index)
    assert len(t) == 15625
    meta = t.metadata()
    assert meta["dataset"] == dataset
    assert meta["decision"] == "G1-O6"
    assert "input_resolution" in meta and meta["input_resolution"] is None, meta.get("input_resolution")


@pytest.mark.nb201_data
@pytest.mark.parametrize("dataset", SOURCES)
def test_W_B5_zero_index_mismatches_with_nats(built_table, nats_index, dataset):
    """W-B5 (v005 BM-2; §11.4 I-B2, Q3-05): 0 niezgodności indeksów HW-NAS-Bench z NATS — pole
    `"index_mismatches_vs_nats"` jest liczbą całkowitą równą 0 przy prawdziwym indeksie NATS."""
    meta = built_table(dataset, nats_index).metadata()
    v = meta["index_mismatches_vs_nats"]
    assert isinstance(v, int) and not isinstance(v, bool), v
    assert v == 0


@pytest.mark.nb201_data
@pytest.mark.parametrize("dataset", SOURCES)
def test_W_B5_mismatch_counter_counts(built_table, dataset):
    """W-B5, kontrola: licznik naprawdę porównuje indeksy — indeks NATS zwracający zawsze −1 (żadna architektura
    nie ma takiego indeksu) daje 15 625 niezgodności; test wyżej nie przechodzi przez stałe 0."""
    meta = built_table(dataset, lambda arch: -1).metadata()
    assert meta["index_mismatches_vs_nats"] == 15625


# --- W-B6 --------------------------------------------------------------------------------------------


@pytest.mark.parametrize("seed", [777, 888, None])
@pytest.mark.parametrize("dataset", SOURCES)
def test_W_B6_repeated_query_identical(env, src, dataset, seed):
    """W-B6 (`substrates/nas_bench_201.py:117-125` wg §11): dwa zapytania o ten sam genotyp i seed — w tej samej
    instancji i w nowej instancji — dają te same wartości."""
    s1 = env.make(dataset, seed=seed)
    a = s1.query(G_A)
    b = s1.query(G_A)
    s2 = env.make(dataset, seed=seed)
    c = s2.query(G_A)
    assert a == b == c
    assert all(isinstance(x, float) for x in a)


@pytest.mark.parametrize("seed", [777, 888, None])
@pytest.mark.parametrize("dataset", SOURCES)
def test_W_B6_never_is_random_true_and_no_global_rng(env, dataset, seed):
    """W-B6: `is_random=True` nigdy (także przez domyślną wartość `get_more_info(..., is_random=True)`); brak
    użycia globalnego `random` ani globalnego stanu `numpy.random`."""
    import numpy as np

    random.seed(12345)
    np.random.seed(12345)
    py_state, np_state = random.getstate(), np.random.get_state()
    s = env.make(dataset, seed=seed)
    for g in (G_A, G_B, G_A):
        s.query(g)
    assert random.getstate() == py_state, "adapter zużył globalny random"
    np_after = np.random.get_state()
    assert np_after[0] == np_state[0] and (np_after[1] == np_state[1]).all() and np_after[2:] == np_state[2:], (
        "adapter zużył globalny numpy.random"
    )
    rnd = [c["is_random"] for c in env.api.calls if "is_random" in c]
    assert rnd and all(r is not True for r in rnd), rnd


# --- W-B7 --------------------------------------------------------------------------------------------


@pytest.mark.parametrize("dataset", SOURCES)
def test_W_B7_never_queries_target_instance(env, dataset):
    """W-B7 (G1-T6): adapter nie otwiera danych instancji docelowej — atrapa API rejestruje każde wywołanie;
    jedynym zbiorem w wywołaniach jest zbiór adaptera (nigdy `cifar10-valid` ani `cifar10`), a tablica v005
    (`nb201_energy.json`, CIFAR-10) nie jest otwierana."""
    table = env.table(dataset)
    rec = OpenRecorder()
    with pytest.MonkeyPatch.context() as mp:
        rec.install(mp)
        for seed in (777, 888, None):
            s = env.make(dataset, seed=seed, energy_table=table)
            for g in (G_A, G_B):
                s.query(g)
            s.instance_name()
    assert env.api.calls, "atrapa API nie została użyta (Q3-01: inny punkt wstrzyknięcia?)"
    assert env.api.datasets() == {dataset}, env.api.datasets()
    assert not any(Path(p).name == V005_DEFAULT_TABLE.name for p in rec.paths), rec.paths
    assert set(FakeEnergy.OPENED) == {str(table.resolve())}, FakeEnergy.OPENED
