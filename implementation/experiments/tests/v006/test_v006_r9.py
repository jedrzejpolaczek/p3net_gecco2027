"""Testy poziomu 1: runda R9 (sesja 3, rundy R9-1–R9-4, 2026-11-29 / 30) — W-D23 (I-D26) i część potoku W-D24 (I-D27).

Źródła: `notes/plans/v006/g3/v006-interfaces.md` §13.19 (I-D26 sterownik pomiaru bazy NB201, I-D27 cele NB201, stałe
`p3net.v006.measure_base`) i §13.20 (odpowiedzi Q3-51–Q3-55; przy sprzeczności z §13.19 obowiązuje §13.20), §13.11
(`source_commit`, `check_front_for_hash`), §13.3 / §13.6 (`ITEMS` = tabela A11a, `check_base_measurement`); rejestr
`notes/plans/v006/g1/v006-g1-decisions.md` R9-A–R9-F, A4, A8-I (seedy 182–211), R7-A (`source_seed: null`);
`g4/v006-g4-answers.md` rundy 33–35; §13.21 (I2-29–I2-34; obowiązuje przed §13.19 i §13.20).

Wywołania (§13.20):
- `scripts/v006_measure_nb201_base.py` (Q3-51 (b)): `calibrate_nb201(*, substrates=None, out_dir=BASE_DIR,
  repo=REPO_ROOT) -> Path`, `measure_nb201(*, substrates=None, out_dir=BASE_DIR, repo=REPO_ROOT) -> list[Path]`, cienki
  `main(argv)` (`calibrate` | `measure`); `substrates = {ds: (replika 777, replika 888)}`; bazy pilotażowe
  `base_strengths_path(..., root=out_dir)`; żadnego zapisu poza `out_dir`.
- `calibrate_n(substrates, space, *, target, contexts, context_seed, graph_replica, …)` (Q1-68).
- `stages.check_targets_manifest(m)`: pola `method`, `instances`, `seeds`, `b` (Q3-52 (a)).
- run root `<commit>-tgt`, `"tgt"` w `RUN_ROOT_ITEMS`, `item: TGT` w konfiguracjach przestrzeni (Q3-53).
- `scripts/v006_nb201_targets.py` (Q3-54 (a)): `build_nb201_targets(run_root, *, front_dir, out_dir, repo) -> Path`.
- `-dirty` tylko dla zmian w 4 katalogach §13.11 (`FRONT_CODE_DIRS`), pomocnik `source_commit(repo)` (Q3-55 (a)).

Dane: wyłącznie atrapy (`AtrapaNB201`: syntetyczne cele `fake_objectives` z `test_v006_harness.py` + mały szum
zależny od repliki); prawdziwe `NB201SourceSubstrate` podmienione na błąd. Żadnych danych instancji docelowych ani
benchmarków; wszystkie pliki w katalogach tymczasowych; repo git tymczasowe (czyste drzewo).
"""

from __future__ import annotations

import hashlib
import importlib
import json
import re
import zlib
from datetime import datetime
from pathlib import Path

import pytest

import test_v006_g4d as G
import test_v006_harness as H
from test_v006_source_fronts import FRONT_CODE_DIRS, OUTSIDE, _git

SOURCES = ("NB201/cifar100", "NB201/ImageNet16-120")
DATASET = {"NB201/cifar100": "cifar100", "NB201/ImageNet16-120": "ImageNet16-120"}
SPACE_FILE = {"NB201/cifar100": "nb201_source_cifar100_v006", "NB201/ImageNet16-120": "nb201_source_imagenet16_120_v006"}
TARGET = "NB201/cifar10-valid"
TGT_SPACES = {"NB201/cifar100": "v006_tgt__NB201-cifar100", "NB201/ImageNet16-120": "v006_tgt__NB201-ImageNet16-120"}
TGT_SEEDS = tuple(range(182, 212))
ITEMS_SHA256_BEFORE_R9 = "ee909c37ab93c9ed64d542aa3bd3db19ddb3cc55a28fbea04b1b97909a08277f"  # klucze EX1–EX6, 2026-11-29


# --- atrapy i narzędzia ------------------------------------------------------------------------------------


class Ledger:
    """Wspólny rejestr: konstrukcje atrap (dataset, seed), liczba zapytań i zdarzenia w kolejności."""

    def __init__(self):
        self.built: list[tuple[str, object]] = []
        self.queries = 0
        self.events: list[tuple] = []


class AtrapaNB201:
    """Atrapa `NB201SourceSubstrate(dataset, seed=…)` (§11.1: `query(genotype) -> (f1, f2)`): cele syntetyczne
    `fake_objectives` + szum ≤ 0,5 zależny od (dataset, seed, genotyp) — dwie repliki różnią się szumem."""

    def __init__(self, dataset, seed=None, ledger: Ledger | None = None):
        self.dataset, self.seed = dataset, seed
        self.ledger = ledger if ledger is not None else Ledger()
        self.ledger.built.append((dataset, seed))

    def query(self, genotype):
        self.ledger.queries += 1
        vals = tuple(genotype.values)
        f1, f2 = H.fake_objectives(vals)
        eps = (zlib.crc32(repr((self.dataset, self.seed, vals)).encode()) % 1000) / 2000.0
        return (f1 + eps, f2 + eps / 10.0)

    def instance_name(self):
        return f"NB201/{self.dataset}"


def _substrates(ledger: Ledger, datasets=None) -> dict:
    """`substrates` sterownika (§13.20): `{ds: (replika 777, replika 888)}` dla obu źródeł NB201."""
    datasets = datasets or [DATASET[s] for s in SOURCES]
    return {ds: (AtrapaNB201(ds, seed=777, ledger=ledger), AtrapaNB201(ds, seed=888, ledger=ledger)) for ds in datasets}


def _mb():
    return importlib.import_module("p3net.v006.measure_base")


def _stages():
    return importlib.import_module("p3net.v006.stages")


def _script():
    return importlib.import_module("scripts.v006_measure_nb201_base")


def _space(instance):
    from scripts.run_experiment_v006 import build_search_space_v006

    sp = build_search_space_v006(H._load(H.CONFIGS / "search_spaces" / f"{SPACE_FILE[instance]}.yaml"))
    return sp[0] if isinstance(sp, tuple) else sp


def _patch_both(mp, module, name, value, *others):
    """Podmiana nazwy w module źródłowym i w modułach, które mogły ją zaimportować wprost."""
    mp.setattr(module, name, value, raising=False)
    for o in others:
        if hasattr(o, name):
            mp.setattr(o, name, value)


def _rc(fn, *a):
    try:
        rc = fn(*a)
    except SystemExit as e:
        rc = e.code
    return 0 if rc is None else rc


def _make_repo(tmp_path: Path) -> tuple[Path, str]:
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


def _files(root: Path) -> set[str]:
    return {str(p.relative_to(root)) for p in root.rglob("*") if p.is_file()} if root.exists() else set()


def _forbidden_substrate(*a, **k):
    raise AssertionError("prawdziwy NB201SourceSubstrate w teście (dane benchmarku)")


@pytest.fixture
def env(tmp_path, monkeypatch):
    """Środowisko sterownika pomiaru bazy: prawdziwy `NB201SourceSubstrate` → błąd; `out_dir` i czyste repo
    w katalogu tymczasowym; rejestr `check_base_measurement` z liczbą zapytań w chwili wywołania; migawka plików
    prawdziwego `results/v006/base` (żaden zapis poza `out_dir`)."""
    from p3net.v006.benchmarks import nb201_source

    import scripts.run_experiment_v006 as rx

    led = Ledger()
    s = _script()
    _patch_both(monkeypatch, nb201_source, "NB201SourceSubstrate", _forbidden_substrate, s)
    out = tmp_path / "out"
    out.mkdir()
    repo, head = _make_repo(tmp_path)

    st = _stages()
    real_check = st.check_base_measurement

    def rec_check(manifest):
        led.events.append(("check_base_measurement", led.queries, json.loads(json.dumps(manifest, default=str))))
        return real_check(manifest)

    _patch_both(monkeypatch, st, "check_base_measurement", rec_check, s)
    real_base = Path(rx.BASE_DIR)
    return {"script": s, "out": out, "repo": repo, "head": head, "ledger": led, "tmp": tmp_path,
            "real_base": real_base, "real_base_before": _files(real_base)}


def _call(env, mode, **kw):
    fn = env["script"].calibrate_nb201 if mode == "calibrate" else env["script"].measure_nb201
    kw.setdefault("substrates", _substrates(env["ledger"]))
    return fn(out_dir=env["out"], repo=env["repo"], **kw)


def _checks(led):
    return [e for e in led.events if e[0] == "check_base_measurement"]


def _fake_calibrate_n(n_kal):
    def fake(substrates, space, *, target, contexts, **kw):
        for reps in substrates.values():  # zapytanie po strażniku, jak prawdziwa kalibracja
            reps[0].query(contexts[0])
        return {"n_kal": n_kal, "n_grid": [2, 4, 8, 16, 32], "c_grid": [0.0], "jaccard_min": 0.9,
                "passes": {2: False}, "jaccard": {}, "per_source": {}, "manifest": {"target": target}}

    return fake


def _calibration_doc(head, *, n_kal=4, c_at_n=None, other_c=None) -> dict:
    """Plik kalibracji n (wyjście I-D24 + `source_commit`, klucze n / m / k / q jako tekst): przy m = n_kal i m = 2·n_kal
    różne c, żeby c pomiaru wskazywało, z którego m pochodzi."""
    c_at_n = c_at_n or {"0": 1.25, "1": 0.5}
    other_c = other_c or {"0": 3.0, "1": 2.0}
    per = {}
    for src in SOURCES:
        per[src] = {}
        for m, c in ((n_kal or 4), c_at_n), (2 * (n_kal or 4), other_c):
            per[src][str(m)] = {"c": dict(c), "sigma": {"0": 0.1, "1": 0.1}, "p_plus": {"0": 3, "1": 3},
                                "edges": {"0": {}, "1": {}}}
    return {"n_kal": n_kal, "n_grid": [2, 4, 8, 16, 32], "c_grid": [i / 4 for i in range(33)], "jaccard_min": 0.9,
            "passes": {"2": False, "4": n_kal is not None}, "jaccard": {}, "per_source": per,
            "manifest": {"target": TARGET, "sources": list(SOURCES), "context_seed": 6060,
                         "context_generator": "x", "n_contexts_list": 64, "graph_replica": 777},
            "source_commit": head}


def _write_calibration(out: Path, doc: dict) -> Path:
    p = out / "n_kal__NB201.json"
    p.write_text(json.dumps(doc), encoding="utf-8")
    return p


def _no_writes_outside_out(env):
    """Żaden zapis poza `out_dir`: w katalogu tymczasowym nowe pliki tylko pod `out/` (poza repo), prawdziwe
    `results/v006/base` bez zmian."""
    stray = {f for f in _files(env["tmp"]) if not f.startswith(("out", "repo"))}
    assert not stray, stray
    assert _files(env["real_base"]) == env["real_base_before"]


# --- I-D26 / W-D23 (a): strażnik pomiaru przed pierwszym zapytaniem -------------------------------------------


@pytest.mark.parametrize("mode", ["calibrate", "measure"])
def test_W_D23_check_base_measurement_before_first_query(mode, env, monkeypatch):
    """I-D26 (§13.19): przed pierwszym zapytaniem `stages.check_base_measurement({"instances": [oba źródła NB201],
    "measured_at": teraz, "g6a_hash_at": None})` — w obu trybach; w chwili wywołania atrapy mają 0 zapytań."""
    led = env["ledger"]
    if mode == "measure":
        _write_calibration(env["out"], _calibration_doc(env["head"]))
    else:  # kalibracja na atrapie: wynik nieistotny, liczy się kolejność
        _patch_both(monkeypatch, _mb(), "calibrate_n", _fake_calibrate_n(4), env["script"])
    _call(env, mode)
    calls = _checks(led)
    assert calls, "brak wywołania stages.check_base_measurement"
    _, q_at_call, manifest = calls[0]
    assert q_at_call == 0, f"{q_at_call} zapytań przed strażnikiem"
    assert led.queries > 0, "atrapy nie dostały zapytań — test kolejności byłby pusty"
    assert sorted(manifest["instances"]) == sorted(SOURCES)
    assert manifest["g6a_hash_at"] is None
    datetime.fromisoformat(str(manifest["measured_at"]).replace("Z", "+00:00"))


@pytest.mark.parametrize("mode", ["calibrate", "measure"])
def test_W_D23_instance_outside_nb201_sources_refused_without_queries(mode, env):
    """W-D23 (I-D26: zawsze oba źródła `graph.NB201_SOURCES`): `substrates` z kluczem spoza źródeł NB201 (tu
    `cifar10-valid` = cel w miejscu ImageNet16-120) → `ValueError` bez żadnego zapytania i bez plików wyjścia (Q3-56)."""
    if mode == "measure":
        _write_calibration(env["out"], _calibration_doc(env["head"]))
    before = _files(env["out"])
    subs = _substrates(env["ledger"], ["cifar100", "cifar10-valid"])
    with pytest.raises(ValueError):
        _call(env, mode, substrates=subs)
    assert env["ledger"].queries == 0
    assert _files(env["out"]) == before


# --- (b): drzewo z niezatwierdzonymi zmianami (Q3-55 (a)) ----------------------------------------------------


@pytest.mark.parametrize("mode", ["calibrate", "measure"])
@pytest.mark.parametrize("change", ["tracked", "untracked"])
@pytest.mark.parametrize("d", FRONT_CODE_DIRS)
def test_W_D23_dirty_tree_refused(mode, change, d, env):
    """W-D23 (I-D26; §13.20 Q3-55 (a): `-dirty` dla zmian w `FRONT_CODE_DIRS`, pomocnik `source_commit(repo)`): zmiana
    pliku śledzonego albo nowy plik nieśledzony w jednym z 4 katalogów §13.11 → `ValueError`, 0 zapytań, żadnego
    nowego pliku w `out_dir` (plik kalibracji dla `measure` zapisany przed zmianą, z czystego commitu)."""
    if mode == "measure":
        _write_calibration(env["out"], _calibration_doc(env["head"]))
    before = _files(env["out"])
    code = env["repo"] / d
    if change == "tracked":
        (code / "mod.py").write_text("x = 2\n", encoding="utf-8")
    else:
        (code / "new_module.py").write_text("y = 1\n", encoding="utf-8")
    with pytest.raises(ValueError):
        _call(env, mode)
    assert env["ledger"].queries == 0
    assert _files(env["out"]) == before


@pytest.mark.parametrize("rel", OUTSIDE)
def test_W_D23_change_outside_code_dirs_not_refused(rel, env, monkeypatch):
    """§13.20 Q3-55 (a): zmiana poza 4 katalogami §13.11 (konfiguracje, wyniki, notatki, `implementation/library_notes`,
    README) nie daje odmowy: `calibrate` przechodzi, `source_commit` w pliku = sha HEAD bez `-dirty`."""
    _patch_both(monkeypatch, _mb(), "calibrate_n", _fake_calibrate_n(4), env["script"])
    (env["repo"] / rel).write_text("changed\n", encoding="utf-8")
    p = Path(_call(env, "calibrate"))
    assert json.loads(p.read_text(encoding="utf-8"))["source_commit"] == env["head"]


# --- (c): calibrate ----------------------------------------------------------------------------------------


@pytest.fixture(scope="module")
def calibrate_reference():
    """Odniesienie I-D24 liczone raz (§13.20: fixture modułu): `calibrate_n` na niezależnych atrapach obu źródeł,
    przestrzeń z `nb201_source_cifar100_v006.yaml`, target `NB201/cifar10-valid`, konteksty
    `context_lists(space, 64, seed=6060)`, `context_seed=6060`, `graph_replica=777` (Q1-68)."""
    mb = _mb()
    space = _space(SOURCES[0])
    ctx = mb.context_lists(space, 64, seed=6060)
    subs = {s: (AtrapaNB201(DATASET[s], seed=777), AtrapaNB201(DATASET[s], seed=888)) for s in SOURCES}
    return mb.calibrate_n(subs, space, target=TARGET, contexts=ctx, context_seed=6060, graph_replica=777)


def test_W_D23_calibrate_file_equals_calibrate_n_plus_source_commit(env, calibrate_reference):
    """I-D26 `calibrate` (§13.19, §13.20): plik `out_dir/n_kal__NB201.json` (ścieżka zwrócona) = wyjście `calibrate_n`
    dla obu źródeł + `"source_commit"` = sha HEAD czystego repo; odniesienie z niezależnych atrap (fixture modułu);
    żaden zapis poza `out_dir`."""
    p = Path(_call(env, "calibrate"))
    assert p == env["out"] / "n_kal__NB201.json" and p.is_file()
    got = json.loads(p.read_text(encoding="utf-8"))
    assert got.pop("source_commit") == env["head"]
    assert got == json.loads(json.dumps(calibrate_reference))
    _no_writes_outside_out(env)


def test_W_D23_calibrate_n_kal_none_writes_file(env, monkeypatch):
    """I-D26: `n_kal = None` (stop do decyzji autora, R9-B) → plik `n_kal__NB201.json` zapisany (z `"n_kal": null`
    i `"source_commit"`); `calibrate_n` podmieniony atrapą zwracającą `n_kal = None`. Kod wyjścia — test `main`."""
    _patch_both(monkeypatch, _mb(), "calibrate_n", _fake_calibrate_n(None), env["script"])
    p = Path(_call(env, "calibrate"))
    doc = json.loads(p.read_text(encoding="utf-8"))
    assert doc["n_kal"] is None and doc["source_commit"] == env["head"]


def test_W_D23_main_calibrate_exit_code(env, monkeypatch, tmp_path):
    """§13.20: cienki `main(["calibrate"])` woła `calibrate_nb201`; kod wyjścia ≠ 0 przy `n_kal = None` w zapisanym
    pliku, 0 przy `n_kal` ≠ `None`. `calibrate_nb201` podmieniony atrapą piszącą do katalogu tymczasowego (domyślne
    `out_dir` / `repo` = prawdziwe katalogi — nie wolno ich dotknąć)."""
    s = env["script"]
    for n_kal, ok in ((None, False), (4, True)):
        target = tmp_path / f"main_{n_kal}" / "n_kal__NB201.json"
        target.parent.mkdir()

        def fake(*a, _t=target, _n=n_kal, **kw):
            _t.write_text(json.dumps({"n_kal": _n, "source_commit": env["head"]}), encoding="utf-8")
            return _t

        monkeypatch.setattr(s, "calibrate_nb201", fake)
        rc = _rc(s.main, ["calibrate"])
        assert (rc == 0) == ok, (n_kal, rc)


def test_W_D23_main_measure_exit_code(env, monkeypatch, tmp_path):
    """§13.20: `main(["measure"])` woła `measure_nb201`; powodzenie → kod 0; `ValueError` z `measure_nb201` nie kończy się
    kodem 0 (wyjątek albo kod ≠ 0)."""
    s = env["script"]
    calls = []
    monkeypatch.setattr(s, "measure_nb201", lambda *a, **k: calls.append(k) or [tmp_path / "x.json"])
    assert _rc(s.main, ["measure"]) == 0 and len(calls) == 1

    def boom(*a, **k):
        raise ValueError("no calibration")

    monkeypatch.setattr(s, "measure_nb201", boom)
    try:
        rc = _rc(s.main, ["measure"])
    except ValueError:
        rc = "raised"
    assert rc != 0


# --- (d): measure — odmowy --------------------------------------------------------------------------------


@pytest.mark.parametrize("case", ["missing", "other_commit", "n_kal_none", "c_missing_at_n_kal"])
def test_W_D23_measure_refused_without_valid_calibration(case, env):
    """W-D23 / I-D26 `measure`: brak pliku `n_kal__NB201.json`, plik innego commitu (`"0"·40`), `n_kal = None` albo brak
    c dla (źródło, cel) przy m = n_kal (D-G4a; forma Q1-69: `c[k] = None`) → `ValueError`; zero plików `measure__*`
    i baz pilotażowych."""
    doc = _calibration_doc(env["head"])
    if case == "other_commit":
        doc["source_commit"] = "0" * 40
    elif case == "n_kal_none":
        doc = _calibration_doc(env["head"], n_kal=None)
    elif case == "c_missing_at_n_kal":
        doc = _calibration_doc(env["head"], c_at_n={"0": 1.25, "1": None})
    if case != "missing":
        _write_calibration(env["out"], doc)
    with pytest.raises(ValueError):
        _call(env, "measure")
    assert _files(env["out"]) == (set() if case == "missing" else {"n_kal__NB201.json"})


# --- (e): measure — c, konteksty, bazy pilotażowe ---------------------------------------------------------


@pytest.fixture
def measured(env, monkeypatch):
    """`measure_nb201` z plikiem kalibracji (n_kal = 4; c przy m = 4: {0: 1,25, 1: 0,5}, przy m = 8: {0: 3, 1: 2});
    rejestr wywołań `measure_source` (argumenty i wynik), wywołanie przepuszczane do prawdziwej funkcji."""
    mb = _mb()
    real = mb.measure_source
    calls = []

    def rec(rep1, rep2, space, contexts, **kw):
        out = real(rep1, rep2, space, contexts, **kw)
        calls.append({"contexts": [tuple(g.values) for g in contexts], "kw": kw, "out": out,
                      "datasets": (rep1.dataset, rep2.dataset), "seeds": (rep1.seed, rep2.seed)})
        return out

    _patch_both(monkeypatch, mb, "measure_source", rec, env["script"])
    _write_calibration(env["out"], _calibration_doc(env["head"]))
    paths = _call(env, "measure")
    return {**env, "calls": calls, "paths": [Path(p) for p in paths]}


def _call_for(calls, instance):
    found = [c for c in calls if c["kw"].get("instance") == instance]
    assert len(found) == 1, f"{instance}: {len(found)} wywołań measure_source"
    return found[0]


def test_W_D23_measure_c_from_calibration_at_n_kal(measured):
    """W-D23 (I-D26, I-D25): per źródło `measure_source(…, c={k: c_k z pliku kalibracji przy m = n_kal})` — c = {0: 1,25,
    1: 0,5}, nie c przy m = 2·n_kal; c jako mapa per cel (R9-G); repliki 777 / 888 tego samego zbioru."""
    for src in SOURCES:
        call = _call_for(measured["calls"], src)
        c = call["kw"]["c"]
        assert {int(k): float(v) for k, v in dict(c).items()} == {0: 1.25, 1: 0.5}
        assert call["datasets"] == (DATASET[src],) * 2 and call["seeds"] == (777, 888)


def test_W_D23_measure_contexts_are_prefix_of_list_6060(measured):
    """I-D26 (R9-H, SP2): konteksty pomiaru = `context_lists(space, 64, seed=6060)[:n_kal]` (n_kal = 4)."""
    for src in SOURCES:
        want = [tuple(g.values) for g in _mb().context_lists(_space(src), 64, seed=6060)[:4]]
        assert _call_for(measured["calls"], src)["contexts"] == want, src


def test_W_D23_measure_files_with_c_and_source_commit(measured):
    """I-D26: `out_dir/measure__NB201__<dataset>.json` dla obu źródeł (wśród zwróconych ścieżek), z `"c"` = c przy n_kal
    i `"source_commit"`; żaden zapis poza `out_dir`, także baz pilotażowych (§13.20)."""
    for src in SOURCES:
        p = measured["out"] / f"measure__NB201__{DATASET[src]}.json"
        assert p.is_file(), p.name
        assert p in measured["paths"], (p, measured["paths"])
        doc = json.loads(p.read_text(encoding="utf-8"))
        assert doc["source_commit"] == measured["head"]
        assert {int(k): float(v) for k, v in doc["c"].items()} == {0: 1.25, 1: 0.5}
    assert all(p.resolve().is_relative_to(measured["out"].resolve()) for p in measured["paths"])
    _no_writes_outside_out(measured)


def _norm_strengths(by_obj) -> dict:
    return {int(k): {tuple(int(x) for x in p): float(v) for p, v in dict(m).items()} for k, m in dict(by_obj).items()}


@pytest.mark.parametrize("pilot,other", [(SOURCES[0], SOURCES[1]), (SOURCES[1], SOURCES[0])])
def test_W_D23_pilot_base_holds_d_of_the_other_source(pilot, other, measured):
    """W-D23 (I-D26, A10 „baza z drugiego źródła”; §13.20: `base_strengths_path(..., root=out_dir)`): plik przechodzi
    `load_base_strengths(path, target=pilot)`; `sources = [drugie źródło]`, `q_star = q_r_star = None`; siły = D
    z `measure_source` drugiego źródła (oba cele, każda para)."""
    from p3net.v006.graph import load_base_strengths
    from scripts.run_experiment_v006 import base_strengths_path

    p = base_strengths_path(pilot, root=measured["out"])
    assert p.is_file(), p
    loaded = load_base_strengths(p, target=pilot)
    assert loaded["q_star"] is None and loaded["q_r_star"] is None
    raw = json.loads(p.read_text(encoding="utf-8"))
    assert raw["target"] == pilot and list(raw["sources"]) == [other]
    want = _norm_strengths(_call_for(measured["calls"], other)["out"]["D"])
    assert _norm_strengths(loaded["base_strengths"]) == want


# --- I-D27 / W-D24 (a): strażnik manifestu celów ----------------------------------------------------------


def _tgt_manifest(**over) -> dict:
    m = {"method": "v005_p3_canonical", "instances": list(SOURCES), "seeds": list(TGT_SEEDS), "b": 350}
    m.update(over)
    return m


def test_W_D24_targets_manifest_accepted():
    """I-D27 (§13.19): `stages.check_targets_manifest(m)` przyjmuje metodę `v005_p3_canonical`, oba źródła NB201,
    seedy 182–211, b = 350."""
    assert _stages().check_targets_manifest(_tgt_manifest()) is None


TGT_BAD = {
    "method_v005_p3": {"method": "v005_p3"},
    "method_v006_v0": {"method": "v006_v0"},
    "method_scalar": {"method": "canonical_p3_scalar_fihc"},
    "one_source": {"instances": [SOURCES[0]]},
    "plus_target": {"instances": [*SOURCES, TARGET]},
    "target_for_source": {"instances": [SOURCES[0], TARGET]},
    "nb201_cifar10": {"instances": [SOURCES[0], "NB201/cifar10"]},
    "seeds_missing_211": {"seeds": list(range(182, 211))},
    "seeds_shifted": {"seeds": list(range(183, 213))},
    "seeds_plus_181": {"seeds": [181, *TGT_SEEDS]},
    "seeds_v005": {"seeds": list(range(62, 92))},
    "seeds_test_pool": {"seeds": list(range(122, 152))},
    "b_100": {"b": 100},
    "b_349": {"b": 349},
    "b_351": {"b": 351},
}


@pytest.mark.parametrize("case", sorted(TGT_BAD))
def test_W_D24_targets_manifest_any_deviation_refused(case):
    """W-D24 (I-D27: „cokolwiek innego → `ValueError`”): każde odstępstwo w metodzie, instancjach, seedach albo b."""
    with pytest.raises(ValueError):
        _stages().check_targets_manifest(_tgt_manifest(**TGT_BAD[case]))


@pytest.mark.parametrize("field", ["method", "instances", "seeds", "b"])
def test_W_D24_targets_manifest_missing_field_refused(field):
    """W-D24: manifest bez jednego z pól → `ValueError`."""
    m = _tgt_manifest()
    del m[field]
    with pytest.raises(ValueError):
        _stages().check_targets_manifest(m)


# --- (b): plan i przestrzenie TGT ---------------------------------------------------------------------------


PLAN_TGT = H.CONFIGS / "pipeline" / "v006-nb201-targets.yaml"


def test_W_D24_targets_plan_60_runs():
    """I-D27 (A8-I, R2-D6): `configs/pipeline/v006-nb201-targets.yaml` — metoda wyłącznie `v005_p3_canonical`,
    przestrzenie `v006_tgt__NB201-cifar100` i `v006_tgt__NB201-ImageNet16-120`, b = 350, seedy 182–211; 60 różnych
    punktów (2 · 30)."""
    _, by_stage = G._points(PLAN_TGT)
    pts = set().union(*by_stage.values()) if by_stage else set()
    assert {m for m, *_ in pts} == {"v005_p3_canonical"}
    assert {s for _, s, _, _ in pts} == set(TGT_SPACES.values())
    assert {b for _, _, b, _ in pts} == {350}
    assert {sd for *_, sd in pts} == set(TGT_SEEDS)
    assert len(pts) == 60


@pytest.mark.parametrize("instance", SOURCES)
def test_W_D24_tgt_spaces_copy_source_config_with_item_tgt(instance):
    """I-D27: `v006_tgt__*` = kopie `nb201_source_*_v006.yaml` z `item: TGT` i `source_seed: null` (R7-A): pola poza
    `item` identyczne z konfiguracją źródła."""
    tgt = H._load(H.CONFIGS / "search_spaces" / f"{TGT_SPACES[instance]}.yaml")
    src = H._load(H.CONFIGS / "search_spaces" / f"{SPACE_FILE[instance]}.yaml")
    assert tgt.get("item") == "TGT"
    assert "source_seed" in tgt and tgt["source_seed"] is None
    assert tgt["instance"] == instance
    assert {k: v for k, v in tgt.items() if k != "item"} == {k: v for k, v in src.items() if k != "item"}


def test_W_D24_targets_plan_manifest_passes_guard():
    """I-D27, spójność planu i strażnika: manifest zbudowany z punktów planu (metoda, instancje przestrzeni, seedy, b)
    przechodzi `check_targets_manifest`."""
    _, by_stage = G._points(PLAN_TGT)
    pts = set().union(*by_stage.values())
    m = {"method": next(iter({p[0] for p in pts})), "instances": sorted({G._instance(p[1]) for p in pts}),
         "seeds": sorted({p[3] for p in pts}), "b": next(iter({p[2] for p in pts}))}
    _stages().check_targets_manifest(m)


def test_W_D24_targets_run_root_commit_tgt():
    """I-D27, §13.20 Q3-53: run root `<commit>-tgt` (małe litery, `run_root_for(*, commit, item)`, I-D21); `"tgt"`
    w `stages.RUN_ROOT_ITEMS`; `item: TGT` w konfiguracjach przestrzeni (test wyżej), jak `EX1` → `ex1`."""
    from scripts import run_pipeline_v006

    assert "tgt" in _stages().RUN_ROOT_ITEMS
    assert Path(run_pipeline_v006.run_root_for(commit="abc1234", item="tgt")).name == "abc1234-tgt"


# --- (c): ITEMS bez TGT -----------------------------------------------------------------------------------


def test_W_D24_items_without_tgt_and_unchanged():
    """W-D24 (I-D27: pozycja TGT nie należy do `ITEMS`, A11a: tylko ramiona toru G; `ITEMS` bez zmian): klucze
    EX1–EX6, żaden nie jest `TGT` (bez względu na wielkość liter); sha256 kanonicznego JSON `ITEMS` = stan przed R9
    (2026-11-29)."""
    items = _stages().ITEMS
    assert sorted(items) == ["EX1", "EX2", "EX3", "EX4", "EX5", "EX6"]
    assert not [k for k in items if str(k).upper() == "TGT"]
    s = json.dumps(items, sort_keys=True, separators=(",", ":"), default=list)
    assert hashlib.sha256(s.encode()).hexdigest() == ITEMS_SHA256_BEFORE_R9


# --- (d): skrypt celów na atrapie 60 runów ------------------------------------------------------------------


class FrontAtrapa:
    """Atrapa substratu źródła do frontu I-D23: `query` = `fake_objectives` (funkcja atrapy runów) przesunięte o stałą
    zależną od zbioru — fronty dwóch źródeł różnią się (I2-32)."""

    SHIFT = {"cifar100": 0.0, "ImageNet16-120": 1.0}

    def __init__(self, dataset):
        self.shift = self.SHIFT[dataset]

    def query(self, genotype):
        f1, f2 = H.fake_objectives(tuple(genotype.values))
        return (f1 + self.shift, f2 + self.shift)


@pytest.fixture(scope="module")
def tgt_world(tmp_path_factory):
    """Dwa runy `v005_p3_canonical` (b = 350, seed 182) na przestrzeniach `v006_tgt__*` z atrapą substratu, każdy
    utrwalony przez `persist_run_v006` pod 30 seedami 182–211 (60 plików); fronty I-D23 obu źródeł z
    `build_source_front` na atrapie w czystym repo tymczasowym."""
    from scripts.v006_build_source_fronts import build_source_front

    tmp = tmp_path_factory.mktemp("tgt")
    repo, head = _make_repo(tmp)
    front_dir = tmp / "fronts"
    fronts = {}
    for inst in SOURCES:
        cfg = H._load(H.CONFIGS / "search_spaces" / f"{SPACE_FILE[inst]}.yaml")
        fronts[inst] = build_source_front(DATASET[inst], space_config=cfg, substrate=FrontAtrapa(DATASET[inst]),
                                          out_dir=front_dir, repo=repo)
    mcfg = H._r5().load_method_config("v005_p3_canonical")
    runs = tmp / "runs"
    for inst, name in TGT_SPACES.items():
        cfg = H._load(H.CONFIGS / "search_spaces" / f"{name}.yaml")
        res = H._run(mcfg, cfg, 350, 182, H.FakeSubstrate(200), tmp / "base")
        for sd in TGT_SEEDS:
            H._rx().persist_run_v006(res, method_name="v005_p3_canonical", search_space_name=name, budget=350,
                                     seed=sd, out_dir=runs / name)
    return {"tmp": tmp, "repo": repo, "head": head, "front_dir": front_dir, "fronts": fronts, "runs": runs}


def _copy_runs(world, dst: Path) -> Path:
    import shutil

    shutil.copytree(world["runs"], dst)
    return dst


def _targets_script():
    return importlib.import_module("scripts.v006_nb201_targets")


def _run_targets(world, run_root, out_dir, monkeypatch, events=None, repo=None):
    ts = _targets_script()
    st = _stages()
    import analysis_v006.traces as tr

    events = [] if events is None else events
    real_check, real_ind = st.check_front_for_hash, tr.indicator_traces

    def rec_check(front_file):
        events.append(("check_front_for_hash", Path(front_file).name))
        return real_check(front_file)

    def rec_ind(history, space, **kw):
        events.append(("indicator_traces", space))
        return real_ind(history, space, **kw)

    _patch_both(monkeypatch, st, "check_front_for_hash", rec_check, ts)
    _patch_both(monkeypatch, tr, "indicator_traces", rec_ind, ts)
    return ts.build_nb201_targets(run_root, front_dir=world["front_dir"], out_dir=out_dir,
                                  repo=repo or world["repo"])


def test_W_D24_targets_check_fronts_before_traces(tgt_world, tmp_path, monkeypatch):
    """I-D27 skrypt celów (§13.20 Q3-54 (a)): `check_front_for_hash` obu frontów źródeł przed pierwszym `indicator_traces`; śladów =
    60 (po jednym na run)."""
    events = []
    _run_targets(tgt_world, _copy_runs(tgt_world, tmp_path / "runs"), tmp_path / "out", monkeypatch, events)
    kinds = [k for k, _ in events]
    first_ind = kinds.index("indicator_traces")
    checked = {n for k, n in events[:first_ind] if k == "check_front_for_hash"}
    assert checked == {Path(p).name for p in tgt_world["fronts"].values()}
    assert kinds.count("indicator_traces") == 60


def test_W_D24_targets_file_fields(tgt_world, tmp_path, monkeypatch):
    """I-D27: `targets__NB201_sources.json` z `"sha256"` (64 hex), `"seeds"` = 182–211, `"source_commit"` = sha HEAD
    czystego repo, `"front_sha256"` = mapa `{instancja: sha256}` obu źródeł (§13.21 I2-32; pole `sha256` plików I-D23, fronty
    atrapy różne per zbiór — zamiana źródeł byłaby wykryta)."""
    p = _run_targets(tgt_world, _copy_runs(tgt_world, tmp_path / "runs"), tmp_path / "out", monkeypatch)
    p = Path(p)
    assert p.name == "targets__NB201_sources.json" and p.parent == tmp_path / "out"
    doc = json.loads(p.read_text(encoding="utf-8"))
    assert re.fullmatch(r"[0-9a-f]{64}", doc["sha256"])
    assert list(doc["seeds"]) == list(TGT_SEEDS)
    assert doc["source_commit"] == tgt_world["head"]
    want = {inst: json.loads(Path(f).read_text(encoding="utf-8"))["sha256"] for inst, f in tgt_world["fronts"].items()}
    assert len(set(want.values())) == 2, "fronty atrapy są identyczne — test nie rozróżnia źródeł"
    assert doc["front_sha256"] == want


def _run_files(root: Path, space: str) -> list[Path]:
    return sorted((root / space).rglob("*.json"))


def _seed_of(p: Path) -> int:
    return int(json.loads(p.read_text(encoding="utf-8"))["seed"])


@pytest.mark.parametrize("instance", SOURCES)
def test_W_D24_targets_missing_run_refused_with_name(instance, tgt_world, tmp_path, monkeypatch):
    """I-D27: brakujący run (usunięty plik seeda 200 na jednej przestrzeni) → `ValueError` z nazwą przestrzeni
    (nazwa konfiguracji albo instancji); pliku celów brak."""
    root = _copy_runs(tgt_world, tmp_path / "runs")
    space = TGT_SPACES[instance]
    victim = [p for p in _run_files(root, space) if _seed_of(p) == 200]
    assert len(victim) == 1
    victim[0].unlink()
    with pytest.raises(ValueError) as ei:
        _run_targets(tgt_world, root, tmp_path / "out", monkeypatch)
    msg = str(ei.value)
    assert space in msg or instance in msg, msg
    assert not (tmp_path / "out" / "targets__NB201_sources.json").exists()


@pytest.mark.parametrize("instance", SOURCES)
def test_W_D24_targets_duplicate_run_refused_with_name(instance, tgt_world, tmp_path, monkeypatch):
    """I-D27: duplikat (przestrzeń, seed) — kopia pliku seeda 190 w podkatalogu tej samej przestrzeni → `ValueError`
    z nazwą przestrzeni; pliku celów brak."""
    root = _copy_runs(tgt_world, tmp_path / "runs")
    space = TGT_SPACES[instance]
    src = [p for p in _run_files(root, space) if _seed_of(p) == 190][0]
    dup = root / space / "dup" / src.name
    dup.parent.mkdir()
    dup.write_bytes(src.read_bytes())
    with pytest.raises(ValueError) as ei:
        _run_targets(tgt_world, root, tmp_path / "out", monkeypatch)
    msg = str(ei.value)
    assert space in msg or instance in msg, msg
    assert not (tmp_path / "out" / "targets__NB201_sources.json").exists()


# --- §13.21 I2-31: które pliki są runami celów -------------------------------------------------------------


def _targets_doc(world, root, out, monkeypatch) -> dict:
    with monkeypatch.context() as mp:
        p = _run_targets(world, root, out, mp)
    return json.loads(Path(p).read_text(encoding="utf-8"))


def _write_variant(src: Path, dst: Path, **over) -> None:
    doc = json.loads(src.read_text(encoding="utf-8"))
    for k, v in over.items():
        assert k in doc, k
        doc[k] = v
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(json.dumps(doc), encoding="utf-8")


def _file_of_seed(root: Path, space: str, seed: int) -> Path:
    found = [p for p in _run_files(root, space) if _seed_of(p) == seed]
    assert len(found) == 1
    return found[0]


SPACE_TGT = TGT_SPACES[SOURCES[0]]


def test_W_D24_targets_quarantine_and_other_json_ignored(tgt_world, tmp_path, monkeypatch):
    """§13.21 I2-31 (a): pliki w `quarantine/` pod run rootem są pomijane (kopia runu TGT = inaczej duplikat; run TGT
    ze złą metodą = inaczej odmowa), a pliki JSON spoza `search_space` ∈ `v006_tgt__*` (manifest, lista, run innej
    przestrzeni) ignorowane: plik celów ma to samo `sha256` i `seeds` co bez nich."""
    base = _targets_doc(tgt_world, _copy_runs(tgt_world, tmp_path / "clean"), tmp_path / "out0", monkeypatch)
    root = _copy_runs(tgt_world, tmp_path / "runs")
    src = _file_of_seed(root, SPACE_TGT, 190)
    _write_variant(src, root / "quarantine" / "dup.json")
    _write_variant(src, root / "quarantine" / "bad.json", method="v005_p3_elympus")
    _write_variant(src, root / SPACE_TGT / "other_space.json", search_space="nas_bench_201_v006", seed=62)
    (root / "manifest.json").write_text(json.dumps({"commit": "x", "seeds": [1, 2]}), encoding="utf-8")
    (root / "checks.json").write_text(json.dumps([1, 2, 3]), encoding="utf-8")
    got = _targets_doc(tgt_world, root, tmp_path / "out1", monkeypatch)
    assert got["sha256"] == base["sha256"] and got["seeds"] == base["seeds"]


def test_W_D24_targets_quarantined_run_does_not_fill_a_gap(tgt_world, tmp_path, monkeypatch):
    """§13.21 I2-31 (a): run przeniesiony do `quarantine/` nie liczy się jako run — pozostaje brak → `ValueError`."""
    root = _copy_runs(tgt_world, tmp_path / "runs")
    src = _file_of_seed(root, SPACE_TGT, 200)
    _write_variant(src, root / "quarantine" / src.name)
    src.unlink()
    with pytest.raises(ValueError):
        _run_targets(tgt_world, root, tmp_path / "out", monkeypatch)
    assert not (tmp_path / "out" / "targets__NB201_sources.json").exists()


@pytest.mark.parametrize("how", ["extra", "replaced"])
@pytest.mark.parametrize("over", [{"method": "v005_p3_elympus"}, {"budget": 100}, {"seed": 181}, {"seed": 212},
                                  {"seed": 62}], ids=lambda o: "-".join(f"{k}_{v}" for k, v in o.items()))
def test_W_D24_targets_bad_tgt_file_refused(over, how, tgt_world, tmp_path, monkeypatch):
    """§13.21 I2-31 (a): plik TGT z inną metodą, innym b albo seedem spoza 182–211 → `ValueError`, pliku celów brak.
    `extra` (60 dobrych + zły plik) wykrywa ciche pominięcie złego pliku; `replaced` (zły zamiast dobrego) wykrywa brak
    sprawdzenia metody / b — w każdym z nich osobno odmowę mógłby dać duplikat albo brak runu."""
    root = _copy_runs(tgt_world, tmp_path / "runs")
    src = _file_of_seed(root, SPACE_TGT, 190)
    _write_variant(src, root / SPACE_TGT / "bad.json" if how == "extra" else src, **over)
    with pytest.raises(ValueError):
        _run_targets(tgt_world, root, tmp_path / "out", monkeypatch)
    assert not (tmp_path / "out" / "targets__NB201_sources.json").exists()


# --- §13.21 I2-33 pkt 4: cele przy drzewie -dirty -----------------------------------------------------------


@pytest.mark.parametrize("change", ["clean", "tracked", "untracked"])
def test_W_D24_targets_dirty_repo_refused_before_reading(change, tgt_world, tmp_path, monkeypatch):
    """§13.21 I2-33 pkt 4: `source_commit(repo)` z `-dirty` → `ValueError` przed odczytem frontów i śladów (żaden plik
    frontu ani runu nie jest otwarty, strażnik frontów i `indicator_traces` niewywołane), pliku celów brak. Kontrola
    `clean`: ta sama kopia repo bez zmian → plik celów powstaje, a rejestr otwarć widzi fronty i runy."""
    import shutil

    repo = tmp_path / "repo"
    shutil.copytree(tgt_world["repo"], repo)
    if change == "tracked":
        (repo / FRONT_CODE_DIRS[0] / "mod.py").write_text("x = 2\n", encoding="utf-8")
    elif change == "untracked":
        (repo / FRONT_CODE_DIRS[0] / "new_module.py").write_text("y = 1\n", encoding="utf-8")
    root = _copy_runs(tgt_world, tmp_path / "runs")
    front_dir = tgt_world["front_dir"]
    events, rec = [], H.OpenRecorder()
    raised = None
    with monkeypatch.context() as mp:
        rec.install(mp)
        try:
            _run_targets(tgt_world, root, tmp_path / "out", mp, events, repo=repo)
        except ValueError as e:
            raised = e
    opened = {d: [p for p in rec.paths if Path(p).is_relative_to(d.resolve())] for d in (front_dir, root)}
    out = tmp_path / "out" / "targets__NB201_sources.json"
    if change == "clean":
        assert raised is None and out.exists()
        assert opened[front_dir] and opened[root]
    else:
        assert raised is not None, "drzewo -dirty przyjęte"
        assert events == [] and not opened[front_dir] and not opened[root]
        assert not out.exists()


# --- §13.21 I2-30: strażnik pojedynczego runu TGT (`run_item`) ------------------------------------------------


def _tgt_cfg(source=SOURCES[0], **over) -> dict:
    cfg = dict(H._load(H.CONFIGS / "search_spaces" / f"{TGT_SPACES[source]}.yaml"))
    cfg.update(over)
    return cfg


@pytest.mark.parametrize("instance", SOURCES)
@pytest.mark.parametrize("seed", [182, 211])
def test_I2_30_run_item_tgt_accepted(instance, seed):
    """§13.21 I2-30 (a), przypadek przyjęty: `item: TGT`, `v005_p3_canonical`, źródło NB201, seed na końcach 182–211,
    b = 350, bez `fold` → `run_item` zwraca `("TGT", None)`."""
    mcfg = H._r5().load_method_config("v005_p3_canonical")
    assert tuple(H._rx().run_item(mcfg, _tgt_cfg(instance), 350, seed)) == ("TGT", None)


TGT_RUN_BAD = {
    "method_mo_ls": {"method": "v005_mo_ls"},
    "method_random": {"method": "v005_random_search"},
    "method_v006_v0": {"method": "v006_v0"},
    "instance_target": {"cfg": {"instance": "NB201/cifar10-valid"}},
    "instance_nb201_cifar10": {"cfg": {"instance": "NB201/cifar10"}},
    "instance_jahs": {"cfg": {"instance": "JAHS-Bench-201/cifar10"}},
    "seed_181": {"seed": 181},
    "seed_212": {"seed": 212},
    "seed_dev_31": {"seed": 31},
    "seed_v005_62": {"seed": 62},
    "seed_test_122": {"seed": 122},
    "b_100": {"b": 100},
    "b_349": {"b": 349},
    "b_351": {"b": 351},
    "fold": {"cfg": {"fold": ["NB201/cifar10-valid", "NB201/cifar100"]}},
}


@pytest.mark.parametrize("via", ["run_item", "run_single_v006"])
@pytest.mark.parametrize("case", sorted(TGT_RUN_BAD))
def test_I2_30_run_item_tgt_refused(case, via, tmp_path):
    """§13.21 I2-30 (a): `item: TGT` z inną metodą, instancją, seedem, b albo z `fold` → `ValueError`; przez
    `run_single_v006` — przed pierwszym zapytaniem atrapy."""
    bad = TGT_RUN_BAD[case]
    mcfg = H._r5().load_method_config(bad.get("method", "v005_p3_canonical"))
    cfg, b, seed = _tgt_cfg(**bad.get("cfg", {})), bad.get("b", 350), bad.get("seed", 182)
    sub = H.FakeSubstrate()
    with pytest.raises(ValueError):
        if via == "run_item":
            H._rx().run_item(mcfg, cfg, b, seed)
        else:
            H._run(mcfg, cfg, b, seed, sub, tmp_path / "base")
    assert sub.f1_calls == 0
