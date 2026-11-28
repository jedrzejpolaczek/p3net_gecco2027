"""Testy poziomu 1 — rundy G4d-3 i G4d-4, ślady wskaźników `indicator_traces` (rejestr G1 R6-A, R6-B, R6-C;
interfejs §13.9, §13.10, I-D23; odpowiedzi Q1-56 (b), Q1-61, Q3-42).

Własność R6 W: „`indicator_traces` zwraca dokładnie jeden klucz (`"hv"` albo `"igd+"`) wg tabeli przestrzeni;
przestrzeń spoza tabeli → `ValueError`; dla przestrzeni v005 wynik równy wartościom `analysis_v005` na tym samym
rekordzie.” W-D20 (§13.10, Q3-42): odczyt pliku frontu I-D23 przez `indicator_traces` — test autora testów 1.

Interfejs (§13.10): `from analysis_v006.traces import indicator_traces` (katalog `implementation/experiments` na
`sys.path`, jak `analysis_v005`); `indicator_traces(history, space, *, front=None, bounds=None, front_dir=FRONT_DIR)`;
`space` = nazwa instancji v006; `V005_KEY` (9 przestrzeni v005); ponadto `NB201/cifar100`, `NB201/ImageNet16-120`
(IGD+, plik I-D23 w `front_dir`) i `NAS-HPO-Bench-II-Plus/cifar10` (HV, `load_hv_bounds`). IGD+ =
`metrics.IGDPlus(front)(punkty)`; HV = `metrics.hv_jahs(punkty, granice, spec.HV_REF)`; granice
`{"f1": [lo, hi], "f2": [lo, hi]}`; ślad[t] = wskaźnik `history[:t+1]`; HV bez zmiany znaku.

Autor: niezależny autor testów (sesja 1), bez wglądu w implementację. Dane: historia syntetyczna; front i granice =
atrapy podane parametrami `front` / `bounds` (§13.10: „podane → bez dostępu do plików”) albo plik atrapy I-D23
w `tmp_path`. Strażnik `_no_data_files` przerywa test, jeśli w trakcie wywołania zostanie otwarty plik inny niż `.py`
i spoza `tmp_path` — żaden front ani granice instancji docelowej nie są czytane.
"""

from __future__ import annotations

import builtins
import hashlib
import io
import json
import math
from pathlib import Path

import pytest

EXPERIMENTS = Path(__file__).resolve().parents[4] / "experiments"

V005_SPACES_IGD = ("FCNet/protein", "FCNet/slice", "FCNet/naval", "FCNet/parkinsons", "NAS-HPO-Bench-II/cifar10",
                   "NB201/cifar10-valid")
V005_SPACES_HV = ("JAHS-Bench-201/cifar10", "JAHS-Bench-201/colorectal", "JAHS-Bench-201/fashion")
NB201_SOURCES = ("cifar100", "ImageNet16-120")
IIPLUS = "NAS-HPO-Bench-II-Plus/cifar10"

# Atrapy (nie pochodzą z żadnego benchmarku): front trzech punktów i granice [0, 1]².
FAKE_FRONT = [[0.1, 0.9], [0.5, 0.5], [0.9, 0.1]]
FAKE_BOUNDS = {"f1": [0.0, 1.0], "f2": [0.0, 1.0]}


def _history():
    """Sześć punktów w [0, 1]²: poprawa, punkt zdominowany, duplikat, poprawa, punkt na froncie atrapy."""
    pts = [(0.8, 0.95), (0.6, 0.7), (0.7, 0.8), (0.6, 0.7), (0.3, 0.65), (0.5, 0.5)]
    return [{"genotype": [i, 0], "objectives": list(p)} for i, p in enumerate(pts)]


def _points(history):
    return [tuple(h["objectives"]) for h in history]


@pytest.fixture
def mods(monkeypatch):
    """Importy przed strażnikiem (§13.10: import jak `analysis_v005`)."""
    monkeypatch.syspath_prepend(str(EXPERIMENTS))
    import numpy as np
    from analysis_v005 import metrics, spec
    from analysis_v006 import traces
    return traces, metrics, spec, np


@pytest.fixture
def _no_data_files(monkeypatch, tmp_path):
    """Strażnik: w trakcie testu wolno otworzyć tylko pliki `.py` (importy leniwe) i pliki w `tmp_path`."""
    real_open = builtins.open
    allowed = str(tmp_path.resolve())

    def guarded(file, *a, **k):
        name = str(file)
        if not name.endswith(".py") and not str(Path(name).resolve()).startswith(allowed):
            raise AssertionError(f"test nie może czytać plików danych: {name}")
        return real_open(file, *a, **k)

    monkeypatch.setattr(builtins, "open", guarded)
    monkeypatch.setattr(io, "open", guarded)


def _expected_igd(metrics, np, front, pts):
    ind = metrics.IGDPlus(np.asarray(front, dtype=float))
    return [float(ind(pts[:t])) for t in range(1, len(pts) + 1)]


def _expected_hv(metrics, spec, bounds, pts):
    return [float(metrics.hv_jahs(pts[:t], bounds, spec.HV_REF)) for t in range(1, len(pts) + 1)]


# ---------------------------------------------------------------------------
# Tabela przestrzeni
# ---------------------------------------------------------------------------

def test_R6_W_v005_key_covers_nine_v005_spaces(mods):
    """§13.11 (Q1-64 (i)): `V005_KEY` z `p3net.v006.measure_base` — 9 przestrzeni v005 (R6-B: FCNet ×4, NHB-II,
    NB201 cifar10-valid, JAHS ×3); każdy klucz istnieje w `analysis_v005.spec.SPACES` (pełna tabela wartości — test
    `test_W_D14_v005_key_full_table` w `test_g4d_targets.py`)."""
    from p3net.v006.measure_base import V005_KEY
    _, _, spec, _ = mods
    assert set(V005_KEY) == set(V005_SPACES_IGD) | set(V005_SPACES_HV)
    assert all(v in spec.SPACES for v in V005_KEY.values())
    assert len(set(V005_KEY.values())) == 9


@pytest.mark.parametrize("space,key,kw", [(s, "igd+", "front") for s in V005_SPACES_IGD]
                         + [(s, "hv", "bounds") for s in V005_SPACES_HV + (IIPLUS,)])
def test_R6_W_indicator_traces_one_key_per_space(mods, _no_data_files, space, key, kw):
    """R6 W (R6-B: jeden wskaźnik na przestrzeń; §13.9 `-> {"hv": [...]} | {"igd+": [...]}`): dokładnie jeden klucz
    wg tabeli R6-B; ślad długości historii; wartości skończone. Atrapa podana parametrem (`front` dla IGD+, `bounds`
    dla HV) — bez dostępu do plików (strażnik). Źródła NB201 — testy z plikiem I-D23 niżej."""
    traces, _, _, np = mods
    hist = _history()
    arg = {"front": np.asarray(FAKE_FRONT, dtype=float)} if kw == "front" else {"bounds": FAKE_BOUNDS}
    out = traces.indicator_traces(hist, space, **arg)
    assert set(out) == {key}
    assert len(out[key]) == len(hist)
    assert all(math.isfinite(float(v)) for v in out[key])


@pytest.mark.parametrize("space", [
    "NB201/cifar10",                 # „Wykluczone wszędzie”, poza tabelą
    "NB201/no-such-set",
    "FCNet/no-such-set",
    "fcnet_protein_structure_v005",  # klucz v005 zamiast nazwy instancji v006 (§13.10: `space` = nazwa v006)
    "synthetic_space",
    "",
])
def test_R6_W_indicator_traces_space_outside_table_raises(mods, _no_data_files, space):
    """R6 W („przestrzeń spoza tabeli → `ValueError`”, §13.10: „inne → `ValueError`”): odmowa bez czytania
    jakiegokolwiek pliku danych (strażnik)."""
    traces, _, _, _ = mods
    with pytest.raises(ValueError):
        traces.indicator_traces(_history(), space)


# ---------------------------------------------------------------------------
# Równość z analysis_v005
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("space", ["FCNet/protein", "NAS-HPO-Bench-II/cifar10", "NB201/cifar10-valid"])
def test_R6_W_indicator_traces_igd_equals_analysis_v005(mods, _no_data_files, space):
    """R6 W („dla przestrzeni v005 wynik równy wartościom `analysis_v005` na tym samym rekordzie”; R6-A; §13.10):
    ślad IGD+ = [IGDPlus(front)(punkty[:t]) dla t = 1…n] z tym samym frontem atrapy, porównanie dokładne.
    Kontrola: ślad zmienia się w krokach 2, 5 i 6, więc test rozróżnia indeksowanie od 0 i od 1."""
    traces, metrics, _, np = mods
    hist = _history()
    expected = _expected_igd(metrics, np, FAKE_FRONT, _points(hist))
    assert len(set(round(v, 12) for v in expected)) > 1
    out = traces.indicator_traces(hist, space, front=np.asarray(FAKE_FRONT, dtype=float))
    assert [float(v) for v in out["igd+"]] == expected


@pytest.mark.parametrize("space", ["JAHS-Bench-201/cifar10", "JAHS-Bench-201/fashion", IIPLUS])
def test_R6_W_indicator_traces_hv_equals_analysis_v005(mods, _no_data_files, space):
    """R6 W (HV z granic, R6-B; §13.10: `hv_jahs(punkty, granice, spec.HV_REF)`, granice `{"f1": [lo, hi], "f2":
    [lo, hi]}`, HV bez zmiany znaku; II-Plus: HV z podanymi `bounds` zamiast `load_hv_bounds`): ślad HV =
    [hv_jahs(punkty[:t], granice, HV_REF) dla t = 1…n], porównanie dokładne; ślad niemalejący i niestały."""
    traces, metrics, spec, _ = mods
    hist = _history()
    expected = _expected_hv(metrics, spec, FAKE_BOUNDS, _points(hist))
    out = traces.indicator_traces(hist, space, bounds=FAKE_BOUNDS)
    got = [float(v) for v in out["hv"]]
    assert got == expected
    assert all(a <= b for a, b in zip(got, got[1:]))
    assert got[-1] > got[0]


# ---------------------------------------------------------------------------
# Źródła NB201: plik frontu I-D23 w front_dir (W-D20, Q3-42)
# ---------------------------------------------------------------------------

def _write_front_file(front_dir, dataset, front):
    """Plik atrapy w formacie I-D23 (§13.9, §13.10): `oracle__nb201_<dataset>_v006.json`, pola v005 + `dataset`,
    `source_seed`, `substrate`, `source_commit`, `sha256` (kanoniczny JSON `front`, jak `strengths_hash`)."""
    canon = json.dumps(front, sort_keys=True, separators=(",", ":"))
    payload = {
        "search_space": f"NB201/{dataset}",
        "front": front,
        "n_enumerated": 15625,
        "n_valid": 15625,
        "objectives": "NB201SourceSubstrate.query: (100 − x-valid accuracy @200, edgegpu_energy)",
        "seconds": 0.0,
        "dataset": dataset,
        "source_seed": 777,
        "substrate": "NB201SourceSubstrate",
        "source_commit": "0" * 40,                 # 40 znaków hex (§13.11); sprawdza go `check_front_for_hash` (T3)
        "sha256": hashlib.sha256(canon.encode("utf-8")).hexdigest(),
    }
    path = Path(front_dir) / f"oracle__nb201_{dataset}_v006.json"
    path.write_text(json.dumps(payload), encoding="utf-8")
    return path


@pytest.mark.parametrize("dataset", NB201_SOURCES)
def test_W_D20_indicator_traces_reads_source_front_file(mods, _no_data_files, tmp_path, dataset):
    """W-D20 (§13.10, Q3-42: „odczyt pliku przez `indicator_traces` testuje autor testów 1”; R6-C, I-D23):
    `indicator_traces(history, "NB201/<dataset>", front_dir=tmp_path)` czyta plik atrapy I-D23 i daje IGD+ =
    [IGDPlus(front z pliku)(punkty[:t])], porównanie dokładne. Dwa zbiory mają różne fronty atrapy, więc pomylenie
    plików zmienia wynik."""
    traces, metrics, _, np = mods
    fronts = {"cifar100": FAKE_FRONT, "ImageNet16-120": [[0.2, 0.8], [0.4, 0.6], [0.7, 0.3]]}
    for ds, fr in fronts.items():
        _write_front_file(tmp_path, ds, fr)
    hist = _history()
    pts = _points(hist)
    expected = _expected_igd(metrics, np, fronts[dataset], pts)
    other = _expected_igd(metrics, np, fronts[[d for d in fronts if d != dataset][0]], pts)
    assert expected != other
    out = traces.indicator_traces(hist, f"NB201/{dataset}", front_dir=tmp_path)
    assert set(out) == {"igd+"}
    assert [float(v) for v in out["igd+"]] == expected


@pytest.mark.parametrize("dataset", NB201_SOURCES)
def test_W_D20_indicator_traces_missing_source_front_file_fails(mods, _no_data_files, tmp_path, dataset):
    """W-D20 / R6-C („bez frontu brak IGD+”; §13.11, Q1-64 (iii): brak pliku → `FileNotFoundError`): pusty
    `front_dir` → `FileNotFoundError`, także gdy w katalogu leży plik drugiego zbioru."""
    traces, _, _, _ = mods
    with pytest.raises(FileNotFoundError):
        traces.indicator_traces(_history(), f"NB201/{dataset}", front_dir=tmp_path)
    other = [d for d in NB201_SOURCES if d != dataset][0]
    _write_front_file(tmp_path, other, FAKE_FRONT)
    with pytest.raises(FileNotFoundError):
        traces.indicator_traces(_history(), f"NB201/{dataset}", front_dir=tmp_path)


@pytest.mark.parametrize("dataset", NB201_SOURCES)
def test_W_D20_indicator_traces_search_space_mismatch_raises(mods, _no_data_files, tmp_path, dataset):
    """W-D20 (§13.11, Q1-64 (iv): `search_space != space` → `ValueError`): plik pod właściwą nazwą, ale z polem
    `search_space` drugiego zbioru — odmowa zamiast śladu. Kontrola: ten sam plik z poprawnym polem jest przyjęty."""
    traces, _, _, _ = mods
    path = _write_front_file(tmp_path, dataset, FAKE_FRONT)
    data = json.loads(path.read_text(encoding="utf-8"))
    other = [d for d in NB201_SOURCES if d != dataset][0]
    data["search_space"] = f"NB201/{other}"
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(ValueError):
        traces.indicator_traces(_history(), f"NB201/{dataset}", front_dir=tmp_path)
    _write_front_file(tmp_path, dataset, FAKE_FRONT)
    assert set(traces.indicator_traces(_history(), f"NB201/{dataset}", front_dir=tmp_path)) == {"igd+"}


@pytest.mark.parametrize("dataset", NB201_SOURCES)
@pytest.mark.parametrize("tamper", ["front", "sha256"])
def test_W_D20_indicator_traces_front_sha256_mismatch_raises(mods, _no_data_files, tmp_path, dataset, tamper):
    """W-D20 (§13.11, Q1-64 (iv): sha256 kanonicznego JSON `front` (`sort_keys=True`, `separators=(",", ":")`) ≠
    zapisanemu → `ValueError`): (a) front zmieniony o 1e-9 w jednym punkcie przy starym sha256; (b) sha256 zmieniony
    w jednym znaku przy niezmienionym froncie."""
    traces, _, _, _ = mods
    path = _write_front_file(tmp_path, dataset, FAKE_FRONT)
    data = json.loads(path.read_text(encoding="utf-8"))
    if tamper == "front":
        data["front"][1][0] += 1e-9
    else:
        h = data["sha256"]
        data["sha256"] = ("0" if h[0] != "0" else "1") + h[1:]
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(ValueError):
        traces.indicator_traces(_history(), f"NB201/{dataset}", front_dir=tmp_path)


def test_R6_W_guard_blocks_data_files(_no_data_files, tmp_path):
    """Kontrola strażnika: otwarcie pliku `.json` spoza `tmp_path` → AssertionError; w `tmp_path` dozwolone — dowód,
    że testy wyżej nie mogą po cichu przeczytać prawdziwego frontu ani granic."""
    with pytest.raises(AssertionError):
        open(EXPERIMENTS / "results" / "reference_fronts" / "x.json")
    (tmp_path / "front.json").write_text("{}")
    assert (tmp_path / "front.json").read_text() == "{}"
