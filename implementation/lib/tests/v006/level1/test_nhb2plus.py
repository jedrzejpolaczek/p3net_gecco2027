"""Poziom 1, sesja 2 — adapter NAS-HPO-Bench-II-Plus.

Źródła: karta `notes/plans/v006/v006-sources/nashpobench2plus.md` (D-N1–D-N9, W-N1–W-N12), interfejsy
`notes/plans/v006/g3/v006-interfaces.md` §5 i §10 (wersja 2: I-N1–I-N3, I-S12; przy sprzeczności §10),
odpowiedzi `notes/plans/v006/g3/v006-test-answers.md` (Q2-06–Q2-19); PDF Hirose i in. 2026, Tabela 2 i 3 (s. 5) — sprawdzone w tej sesji;
kod API `yoichii/nashpobench2plus-api` @ 3aaec678 (`api.py:12-28` FEATURES, `:251-271` nazwy optymalizatorów,
`:404-442` kodowanie, `:458-502` `query_by_key`) — sprawdzony w tej sesji (klon tylko do odczytu).

**Wyciek (G1-T6, decyzja autora 2026-11-26):** II-Plus to instancja docelowa. Testy z prawdziwym surogatem
(`@pytest.mark.iiplus_query`, tylko W-N3–W-N7 i W-N9; Q2-19) wysyłają pojedyncze zapytania; wartości są porównywane
w pamięci (przez procesy pomocnicze płyną jako tekst w potoku, bez zapisu), a niepowodzenia zgłasza
`pytest.fail(..., pytrace=False)` — komunikat bez liczb i bez śladu ze zmiennymi lokalnymi. Nie uruchamiać tych
testów z `-l/--showlocals`. W-N8 i W-N10 nie odczytują wartości celów.
"""

from __future__ import annotations

import hashlib
import importlib
import json
import math
import os
import re
import subprocess
import sys
import time
from itertools import combinations
from pathlib import Path

import pytest

from p3net.problem.genotype import Genotype

REPO_ROOT = Path(__file__).resolve().parents[5]
LIB_SRC = REPO_ROOT / "implementation" / "lib" / "src"
EXPERIMENTS = REPO_ROOT / "implementation" / "experiments"

# D-N1 = PDF Tabela 2 i 3 (s. 5), sprawdzone w tej sesji
LR = (0.003125, 0.00625, 0.0125, 0.025, 0.05, 0.1, 0.2, 0.4)
BATCH = (16, 32, 64, 128, 256, 512)
WD = (1e-4, 5e-4, 1e-3, 5e-3)
FLIP = (0.25, 0.5, 0.75)
OPTIMIZERS = ("SGD", "RMSprop", "Adam")  # Tabela 2; pisownia jak w `api.py:258, 425`
MOMENTUM = (0.7, 0.8, 0.9)
# karta §6 pkt 3: NHB-II v005 `CELL_OPERATIONS` (nas_hpo_bench_ii_genotype.py:50) [SPR w karcie]
V005_CELL_OPERATIONS = ("nor_conv_3x3", "avg_pool_3x3", "skip_connect", "none")
CARD_API_COMMIT = "3aaec678b6c14ba9be8526be6d9a21171ad42c85"  # karta §1
# cechy wejścia API bez "epoch" (`api.py:14-28`); "epoch", "mode" itp. są argumentami `query_by_key`
API_KEY_FEATURES = {f"cellcode_{i}" for i in range(6)} | {
    "optimizer",
    "batch_size",
    "initial_lr",
    "weight_decay",
    "randomflip",
    "momentum",
}
QUERY_ARGS = {"epoch", "iepoch", "mode", "enable_log"}
# pliki modeli użyte przez f1 i f2 przy epoce 12 (`api.py:282-342`)
EPOCH12_MODEL_FILES = (
    "mlp_config_epoch12.json",
    "mlp_ranking_epoch12_valid_acc_weights.pt",
    "xgboost_total_time_epoch12.json",
    "xgboost_total_time_epoch12_config.json",
)


# ---------------------------------------------------------------------------------------------------------------
# Narzędzia
# ---------------------------------------------------------------------------------------------------------------


def _check(ok: bool, msg: str) -> None:
    """Niepowodzenie bez liczb i bez śladu ze zmiennymi lokalnymi (wyciek)."""
    __tracebackhide__ = True
    if not ok:
        pytest.fail(msg, pytrace=False)


@pytest.fixture(scope="module")
def nhb():
    return importlib.import_module("p3net.v006.benchmarks.nhb2plus")


@pytest.fixture(scope="module")
def substrate(nhb):
    s = nhb.NHB2PlusSubstrate()
    yield s
    close = getattr(s, "close", None)
    if callable(close):
        close()


@pytest.fixture(scope="module")
def iiplus_python(nhb):
    """Python środowiska II-Plus (interfejsy §10 I-N1); brak środowiska → błąd testu, nie pominięcie (Q2-22)."""
    p = nhb.iiplus_python()
    _check(bool(p) and Path(p).is_file(), "iiplus_python() nie wskazuje istniejącego pliku")
    return p


def _roles(nhb) -> dict[str, list[int]]:
    """Rola każdej współrzędnej rozpoznana po wartościach domeny z D-N1 (nazwy zmiennych nie są w karcie)."""
    roles: dict[str, list[int]] = {}
    for i, name in enumerate(nhb.VARIABLES):
        s = set(nhb.DOMAINS[name])
        if s == set(LR):
            r = "lr"
        elif s == set(BATCH):
            r = "batch"
        elif s == set(WD):
            r = "wd"
        elif s == set(FLIP):
            r = "flip"
        elif s == set(OPTIMIZERS):
            r = "optimizer"
        elif s == set(MOMENTUM):
            r = "momentum"
        elif len(nhb.DOMAINS[name]) == 4 and s == set(nhb.CELL_OPERATIONS):
            r = "edge"
        else:
            r = "unknown"
        roles.setdefault(r, []).append(i)
    return roles


def _edge_value(nhb, op: str):
    """Wartość krawędzi w DOMAINS = nazwa operacji (odpowiedź Q2-07)."""
    return op


def _gval(nhb, space, coord: int, value):
    """Wartość współrzędnej w genotypie = indeks wartości w DOMAINS (odpowiedź Q2-06, konwencja v005)."""
    return tuple(nhb.DOMAINS[nhb.VARIABLES[coord]]).index(value)


def _genotype(nhb, space, **by_role) -> Genotype:
    """Genotyp: krawędzie nor_conv_3x3 (komórka poprawna), pierwsze wartości HP, nadpisania wg roli."""
    roles = _roles(nhb)
    vals = []
    for i, name in enumerate(nhb.VARIABLES):
        role = next(r for r, idx in roles.items() if i in idx)
        if role == "edge":
            v = by_role.get(f"edge{roles['edge'].index(i)}", _edge_value(nhb, "nor_conv_3x3"))
        else:
            v = by_role.get(role, tuple(nhb.DOMAINS[name])[0])
        vals.append(_gval(nhb, space, i, v))
    return Genotype(values=tuple(vals))


def _probe_genotypes(nhb, space) -> list[Genotype]:
    """Dwa pojedyncze zapytania (bez zbierania rozkładu)."""
    return [
        _genotype(nhb, space, optimizer="SGD", momentum=0.9, lr=0.1, batch=128),
        _genotype(nhb, space, optimizer="Adam", momentum=0.8, lr=0.0125, batch=64, edge2=_edge_value(nhb, "skip_connect")),
    ]


def _jsonable(o):
    if hasattr(o, "item"):
        return o.item()
    raise TypeError(type(o).__name__)


_DIRECT_API = r"""
import json, sys
from nashpobench2api import API
api = API(need_inference_time=False, inference_device="cpu")
out = []
for key in json.loads(sys.stdin.read()):
    acc, cost = api.query_by_key(epoch=12, mode="valid", enable_log=False, **key)
    out.append([float(acc).hex(), float(cost).hex()])
sys.stdout.write(json.dumps(out))
"""


def _direct_api(python: str, keys: list[dict], cwd: Path) -> list[tuple[float, float]]:
    """Bezpośrednie zapytanie API II-Plus w jego środowisku (D-N6); wartości wracają potokiem, bez zapisu."""
    r = subprocess.run(
        [python, "-I", "-c", _DIRECT_API],
        input=json.dumps(keys, default=_jsonable),
        capture_output=True,
        text=True,
        timeout=600,
        cwd=cwd,
    )
    _check(r.returncode == 0, "bezpośrednie zapytanie API w środowisku II-Plus nie powiodło się")
    return [(float.fromhex(a), float.fromhex(c)) for a, c in json.loads(r.stdout)]


def _kill_and_wait(pid: int) -> None:
    try:
        import psutil  # type: ignore

        p = psutil.Process(pid)
        p.kill()
        p.wait(timeout=20)
    except ImportError:
        import signal

        os.kill(pid, signal.SIGTERM)
        time.sleep(3.0)


# ---------------------------------------------------------------------------------------------------------------
# W-N1: domeny
# ---------------------------------------------------------------------------------------------------------------


def test_W_N1_domains_are_exactly_card_values(nhb):
    """W-N1: „Domeny w adapterze = dokładnie wartości z D-N1” (D-N1: 6 krawędzi × 4, LR 8, batch 6, WD 4, flip 3,
    optymalizator 3, momentum 3; wartości = PDF Tabela 2–3, s. 5; krawędzie = nazwy z `CELL_OPERATIONS`, Q2-07)."""
    assert set(nhb.DOMAINS) == set(nhb.VARIABLES)
    for name in nhb.VARIABLES:
        dom = tuple(nhb.DOMAINS[name])
        assert len(set(dom)) == len(dom), f"powtórzona wartość w domenie {name}"
    roles = _roles(nhb)
    assert "unknown" not in roles, "domena spoza D-N1"
    assert {r: len(v) for r, v in roles.items()} == {
        "edge": 6,
        "lr": 1,
        "batch": 1,
        "wd": 1,
        "flip": 1,
        "optimizer": 1,
        "momentum": 1,
    }
    for i in roles["edge"]:
        assert len(nhb.DOMAINS[nhb.VARIABLES[i]]) == 4


@pytest.mark.iiplus_env
def test_W_N1_space_matches_domains(nhb, substrate):
    """W-N1, D-N1: `space()` ma 12 współrzędnych w porządku VARIABLES; liczności = DOMAINS (odpowiedź Q2-06:
    genotyp = indeksy 0…k−1, wartość = DOMAINS[...][indeks])."""
    space = substrate.space()
    assert space.n == 12  # `SearchSpace.n` to property (I2-08, `genotype.py:80-82`)
    for i, name in enumerate(nhb.VARIABLES):
        assert len(space.domains[i].values) == len(nhb.DOMAINS[name])


@pytest.mark.iiplus_env
@pytest.mark.parametrize(
    "role,bad",
    [("lr", 8), ("lr", -1), ("lr", 0.3), ("lr", 0.1), ("momentum", 3), ("optimizer", "Adam"), ("batch", 6), ("edge", 4)],
)
def test_W_N1_out_of_grid_value_raises_value_error(nhb, substrate, role, bad):
    """W-N1: „wartość spoza siatki → odmowa” (U-1 W (iv)); interfejsy §5: `ValueError`. Genotyp = indeksy 0…k−1
    (Q2-06): indeks poza zakresem, ujemny, niecałkowity albo surowa wartość zamiast indeksu."""
    space = substrate.space()
    g = _genotype(nhb, space)
    coord = _roles(nhb)[role][0]
    vals = list(g.values)
    vals[coord] = bad
    with pytest.raises(ValueError):
        substrate.objectives(Genotype(values=tuple(vals)))


@pytest.mark.iiplus_env
def test_W_N1_out_of_grid_rejected_before_surrogate_call(nhb):
    """W-N1: odmowa „bez wywołania surogatu”. Most zabity przed zapytaniem: wartość spoza siatki daje `ValueError`
    (walidacja siatki przed mostem — odpowiedź Q2-10), a nie `BridgeError` (`bridge_pid()`, interfejsy §10 I-N2)."""
    s = nhb.NHB2PlusSubstrate()
    try:
        space = s.space()
        g = _genotype(nhb, space)
        vals = list(g.values)
        vals[_roles(nhb)["lr"][0]] = 8
        pid = s.bridge_pid()
        assert pid is not None
        _kill_and_wait(pid)
        with pytest.raises(ValueError):
            s.objectives(Genotype(values=tuple(vals)))
    finally:
        close = getattr(s, "close", None)
        if callable(close):
            try:
                close()
            except Exception:
                pass


# ---------------------------------------------------------------------------------------------------------------
# W-N2: zmienne, pary, pary wspólne z NHB-II
# ---------------------------------------------------------------------------------------------------------------


def test_W_N2_twelve_variables_and_66_pairs(nhb):
    """W-N2: „12 zmiennych, 66 par” (D-N1)."""
    assert len(nhb.VARIABLES) == 12
    assert len(set(nhb.VARIABLES)) == 12
    assert len(list(combinations(nhb.VARIABLES, 2))) == 66


def test_W_N2_shared_pairs_are_all_pairs_of_the_eight_nhb2_variables(nhb):
    """W-N2: „28 par wspólnych z NHB-II” (D-N9, G1-O12): pary wśród 8 zmiennych NHB-II (6 krawędzi, LR, batch),
    nazwane nazwami z VARIABLES."""
    shared = {frozenset(p) for p in nhb.NHB2_SHARED_PAIRS}
    assert len(nhb.NHB2_SHARED_PAIRS) == 28 and len(shared) == 28
    assert all(len(p) == 2 and p <= set(nhb.VARIABLES) for p in shared)
    roles = _roles(nhb)
    eight = {nhb.VARIABLES[i] for r in ("edge", "lr", "batch") for i in roles[r]}
    assert len(eight) == 8
    assert shared == {frozenset(p) for p in combinations(sorted(eight), 2)}


def test_W_N2_definition_pair_is_optimizer_momentum(nhb):
    """W-N2, D-N5, interfejsy §10 I-S12: `VARIABLES` zawiera `"optimizer"` i `"momentum"` (domeny z D-N1);
    `DEFINITION_PAIR` = ich indeksy współrzędnych (i < j)."""
    assert "optimizer" in nhb.VARIABLES and "momentum" in nhb.VARIABLES
    assert tuple(nhb.DOMAINS["optimizer"]) and set(nhb.DOMAINS["optimizer"]) == set(OPTIMIZERS)
    assert set(nhb.DOMAINS["momentum"]) == set(MOMENTUM)
    i, j = sorted((nhb.VARIABLES.index("optimizer"), nhb.VARIABLES.index("momentum")))
    assert tuple(nhb.DEFINITION_PAIR) == (i, j)


def test_W_N2_shared_names_equal_nhb2_genotype_names(nhb):
    """W-N2: „identyfikowanych tymi samymi nazwami co w NHB-II”: nazwy w NHB2_SHARED_PAIRS = nazwy współrzędnych
    genotypu NHB-II z listy par (`pair_rows("NAS-HPO-Bench-II")`, karta tabeli par §4: nazwy jak w genotypie;
    nazwa przestrzeni i klucz `"pair"` — odpowiedź Q2-15)."""
    pairs = importlib.import_module("p3net.v006.pairs")
    nhb2_names = set()
    for row in pairs.pair_rows("NAS-HPO-Bench-II"):
        nhb2_names |= set(row["pair"])
    shared_names = set().union(*(set(p) for p in nhb.NHB2_SHARED_PAIRS))
    assert shared_names == nhb2_names
    assert {frozenset(p) for p in nhb.NHB2_SHARED_PAIRS} == {
        frozenset(r["pair"]) for r in pairs.pair_rows("NAS-HPO-Bench-II")
    }


# ---------------------------------------------------------------------------------------------------------------
# W-N3, W-N4: definicje f1 i f2 (prawdziwy surogat, pojedyncze zapytania)
# ---------------------------------------------------------------------------------------------------------------


@pytest.mark.iiplus_query
def test_W_N3_f1_is_100_minus_mlp_valid_acc_epoch12(nhb, substrate, iiplus_python, tmp_path):
    """W-N3: „f1 ∈ [0, 100]; f1 = 100 − wartość MLP `valid_acc` (epoka 12)” (karta poprawiona 2026-11-27, I2-11:
    API zwraca dokładność w %; D-N2, D-N6: `query_by_key(epoch=12, mode="valid", enable_log=False, **key)`). Porównanie z bezpośrednim wywołaniem API w środowisku II-Plus (`iiplus_python()`, I-N1)."""
    space = substrate.space()
    gs = _probe_genotypes(nhb, space)
    objs = [substrate.objectives(g) for g in gs]
    direct = _direct_api(iiplus_python, [substrate.surrogate_input(g) for g in gs], tmp_path)
    in_range = all(0.0 <= float(o[0]) <= 100.0 for o in objs)
    formula = all(
        math.isclose(float(o[0]), 100.0 - acc, rel_tol=1e-12, abs_tol=1e-9) for o, (acc, _) in zip(objs, direct)
    )
    del objs, direct
    _check(in_range, "W-N3: f1 poza [0, 100]")
    _check(formula, "W-N3: f1 ≠ 100 − valid_acc MLP (epoka 12)")


@pytest.mark.iiplus_query
def test_W_N4_f2_is_xgboost_total_time_epoch12(nhb, substrate, iiplus_python, tmp_path):
    """W-N4: „f2 = wartość XGBoost `total_time`, epoka 12; f2 > 0” (D-N3; `api.py:464-471`: koszt z `epoch = 0`
    w cechach, model `xgboost_total_time_epoch12`)."""
    space = substrate.space()
    gs = _probe_genotypes(nhb, space)
    objs = [substrate.objectives(g) for g in gs]
    direct = _direct_api(iiplus_python, [substrate.surrogate_input(g) for g in gs], tmp_path)
    positive = all(float(o[1]) > 0.0 for o in objs)
    equal = all(math.isclose(float(o[1]), cost, rel_tol=1e-12, abs_tol=0.0) for o, (_, cost) in zip(objs, direct))
    del objs, direct
    _check(positive, "W-N4: f2 ≤ 0")
    _check(equal, "W-N4: f2 ≠ XGBoost total_time (epoka 12)")


@pytest.mark.iiplus_env
def test_W_N3_f1_split_is_valid(substrate):
    """W-N3, D-N2: f1 z `mode = "valid"` → `f1_split() == "valid"` (interfejsy §5; v005 W-BM5)."""
    assert substrate.f1_split() == "valid"


# ---------------------------------------------------------------------------------------------------------------
# W-N5, W-N6: momentum
# ---------------------------------------------------------------------------------------------------------------


def test_W_N5_functional_key_merges_only_adam_momentum_variants(nhb):
    """W-N5, D-N4, R2-D14, interfejsy §11.4 I-L2 (`nhb2plus.functional_key(g) -> tuple`): genotypy różne tylko
    momentum przy Adamie mają ten sam klucz funkcjonalny (te same cele); przy SGD i RMSprop momentum zmienia klucz;
    zmiana dowolnej innej współrzędnej HP (LR, batch, WD, flip, optymalizator) zmienia klucz. Klucz jest krotką,
    deterministyczny. Odpowiedź Q2-31 (A): scalane tylko warianty momentum przy Adamie — zmiana dowolnej krawędzi
    zmienia klucz (równoważność strukturalna komórek nie wchodzi). Bez środowiska II-Plus (indeksy z DOMAINS, Q2-06)."""
    adam = [_genotype(nhb, None, optimizer="Adam", momentum=m) for m in MOMENTUM]
    keys = [nhb.functional_key(g) for g in adam]
    assert all(isinstance(k, tuple) for k in keys)
    assert len(set(adam)) == 3 and len(set(keys)) == 1, "warianty momentum przy Adamie mają różne klucze"
    assert nhb.functional_key(adam[0]) == keys[0]
    for opt in ("SGD", "RMSprop"):
        ks = {nhb.functional_key(_genotype(nhb, None, optimizer=opt, momentum=m)) for m in MOMENTUM}
        assert len(ks) == 3, f"momentum przy {opt} nie zmienia klucza"
    base = dict(optimizer="SGD", momentum=0.9, lr=0.1, batch=128, wd=5e-4, flip=0.5)
    k0 = nhb.functional_key(_genotype(nhb, None, **base))
    for role, other in (("lr", 0.2), ("batch", 64), ("wd", 1e-3), ("flip", 0.75), ("optimizer", "RMSprop")):
        k = nhb.functional_key(_genotype(nhb, None, **{**base, role: other}))
        assert k != k0, f"zmiana {role} nie zmienia klucza"
    adam_base = {**base, "optimizer": "Adam"}
    assert nhb.functional_key(_genotype(nhb, None, **adam_base)) != k0, "Adam i SGD z tym samym momentum: ten sam klucz"
    for role, other in (("lr", 0.2), ("batch", 64), ("wd", 1e-3), ("flip", 0.75)):
        a = nhb.functional_key(_genotype(nhb, None, **adam_base))
        b = nhb.functional_key(_genotype(nhb, None, **{**adam_base, role: other}))
        assert a != b, f"przy Adamie zmiana {role} nie zmienia klucza"
    for e in range(6):
        for op in nhb.CELL_OPERATIONS:
            if op == "nor_conv_3x3":
                continue
            for b in (base, adam_base):
                k_ref = nhb.functional_key(_genotype(nhb, None, **b))
                k_e = nhb.functional_key(_genotype(nhb, None, **b, **{f"edge{e}": _edge_value(nhb, op)}))
                assert k_e != k_ref, f"zmiana krawędzi {e} na {op} nie zmienia klucza (Q2-31 (A))"


@pytest.mark.iiplus_env
def test_W_N5_adam_momentum_variants_are_three_cache_keys(nhb, substrate):
    """W-N5: „Trzy genotypy różne tylko momentum przy Adamie: trzy klucze cache, trzy ewaluacje” (R2-D14; D-N4:
    momentum zwykła zmienna, adapter zawsze podaje wartość z genotypu; D-N6: cache v005 kluczowany genotypem)."""
    from p3net.v005.common import EvalCache

    space = substrate.space()
    gs = [_genotype(nhb, space, optimizer="Adam", momentum=m) for m in MOMENTUM]
    assert len(set(gs)) == 3
    cache = EvalCache()
    for g in gs:
        assert cache.get(g) is None
        cache.put(g, (1.0, 1.0))
    assert len(cache) == 3
    keys = [substrate.surrogate_input(g) for g in gs]
    assert [k["optimizer"] for k in keys] == ["Adam"] * 3
    assert [k["momentum"] for k in keys] == list(MOMENTUM), "adapter nie podaje momentum z genotypu (D-N4)"


@pytest.mark.iiplus_query
def test_W_N5_adam_momentum_variants_have_identical_objectives(nhb, substrate):
    """W-N5: „… identyczne f1 i f2” (R2-D14 W; `api.py:406` zeruje momentum przy Adamie). Trzy zapytania, porównanie
    bitowe w pamięci."""
    space = substrate.space()
    objs = [substrate.objectives(_genotype(nhb, space, optimizer="Adam", momentum=m)) for m in MOMENTUM]
    hexes = {(float(o[0]).hex(), float(o[1]).hex()) for o in objs}
    del objs
    _check(len(hexes) == 1, "W-N5: genotypy różne tylko momentum przy Adamie mają różne cele")


@pytest.mark.iiplus_env
@pytest.mark.parametrize("optimizer", ["SGD", "RMSprop"])
def test_W_N6_momentum_reaches_surrogate_input_for_sgd_rmsprop(nhb, substrate, optimizer):
    """W-N6: „Przy SGD i RMSprop zmiana momentum zmienia wejście surogatu (wartość momentum trafia do cech)” (D-N4;
    `api.py:406` zeruje tylko dla Adama). Klucz zawiera cechy API (`api.py:14-28`) i nie zawiera argumentów zapytania."""
    space = substrate.space()
    keys = [substrate.surrogate_input(_genotype(nhb, space, optimizer=optimizer, momentum=m)) for m in MOMENTUM]
    for k in keys:
        assert API_KEY_FEATURES <= set(k), "brak cechy wymaganej przez API"
        assert not (QUERY_ARGS & set(k)), "argument zapytania w kluczu (kolizja z query_by_key)"
        assert k["optimizer"] == optimizer
    assert [k["momentum"] for k in keys] == list(MOMENTUM)
    for k in keys[1:]:
        assert {f: v for f, v in k.items() if f != "momentum"} == {
            f: v for f, v in keys[0].items() if f != "momentum"
        }, "zmiana momentum zmieniła inne cechy"


# ---------------------------------------------------------------------------------------------------------------
# W-N7: determinizm
# ---------------------------------------------------------------------------------------------------------------

_FRESH_PROCESS = r"""
import json, sys
from p3net.v006.benchmarks.nhb2plus import NHB2PlusSubstrate
from p3net.problem.genotype import Genotype
vals = json.loads(sys.stdin.read())
s = NHB2PlusSubstrate()
try:
    o = s.objectives(Genotype(values=tuple(vals)))
    sys.stdout.write(json.dumps([float(o[0]).hex(), float(o[1]).hex()]))
finally:
    c = getattr(s, "close", None)
    if callable(c):
        c()
"""


@pytest.mark.iiplus_query
def test_W_N7_deterministic_in_process_and_across_fresh_processes(nhb, substrate):
    """W-N7: „to samo zapytanie dwa razy w procesie i w dwóch nowych procesach daje bitowo równe f1, f2 (CPU)”
    (U-4 (3), G2-D12 C2; D-N6 `inference_device="cpu"`). Niepowodzenie = stop do decyzji autora."""
    space = substrate.space()
    g = _probe_genotypes(nhb, space)[0]
    first = substrate.objectives(g)
    second = substrate.objectives(g)
    here = (float(first[0]).hex(), float(first[1]).hex())
    again = (float(second[0]).hex(), float(second[1]).hex())
    payload = json.dumps(list(g.values), default=_jsonable)
    procs = [
        subprocess.Popen(
            [sys.executable, "-c", _FRESH_PROCESS],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
        )
        for _ in range(2)
    ]
    outs = []
    for p in procs:
        out, _ = p.communicate(payload, timeout=600)
        outs.append((p.returncode, out))
    _check(all(rc == 0 for rc, _ in outs), "W-N7: nowy proces nie zwrócił celów")
    fresh = [tuple(json.loads(out)) for _, out in outs]
    ok = here == again and all(f == here for f in fresh)
    del first, second, here, again, fresh, outs
    _check(ok, "W-N7: wartości nie są bitowo równe (stop do decyzji autora, U-4 (3))")


# ---------------------------------------------------------------------------------------------------------------
# W-N8: test zakresów (bez wartości)
# ---------------------------------------------------------------------------------------------------------------


class _FakeSubstrate:
    """Sztuczny substrat (bez II-Plus): cele z tabeli w pamięci."""

    def __init__(self, objs):
        self.objs = objs

    def objectives(self, g):
        return self.objs[g.values[0]]


def _fake(objs):
    return _FakeSubstrate(dict(enumerate(objs))), [Genotype(values=(i,)) for i in range(len(objs))]


@pytest.mark.parametrize(
    "bad",
    [(-0.5, 37.1234567), (100.5, 37.1234567), (12.3456789, 0.0), (12.3456789, -3.0), (float("nan"), 37.1234567),
     (12.3456789, float("nan"))],
)
def test_W_N8_out_of_range_objectives_fail(nhb, bad):
    """W-N8: test zakresów zwraca pass/fail (R3-N3); zakresy z W-N3 (f1 ∈ [0, 100]) i W-N4 (f2 > 0): jedna wartość
    poza zakresem → False. Wynik typu `bool`."""
    sub, gs = _fake([(12.3456789, 37.1234567), bad])
    r = nhb.check_objective_ranges(sub, gs)
    assert type(r) is bool
    assert r is False


def test_W_N8_in_range_objectives_pass(nhb):
    """W-N8 (kontrola): wszystkie cele w zakresach W-N3 / W-N4 → True (odpowiedź Q2-11: tylko te zakresy;
    NaN → False)."""
    sub, gs = _fake([(12.3456789, 37.1234567), (0.0, 1.5), (100.0, 250.25)])
    r = nhb.check_objective_ranges(sub, gs)
    assert type(r) is bool and r is True


def test_W_N8_range_check_reports_no_values(nhb, capsys, caplog):
    """W-N8: „tylko pass/fail, bez wartości” (R3-N3): ani wynik, ani stdout/stderr, ani logi nie zawierają wartości
    celów (sprawdzane na charakterystycznych liczbach sztucznego substratu)."""
    import logging

    caplog.set_level(logging.DEBUG)
    for objs in ([(12.3456789, 37.1234567)], [(12.3456789, 37.1234567), (100.5432109, 37.1234567)]):
        sub, gs = _fake(objs)
        r = nhb.check_objective_ranges(sub, gs)
        assert type(r) is bool
        out = capsys.readouterr()
        text = out.out + out.err + caplog.text + repr(r)
        for marker in ("12.345", "37.123", "100.543", "1.2345", "3.7123"):
            assert marker not in text, "test zakresów ujawnił wartość celu"


# ---------------------------------------------------------------------------------------------------------------
# W-N9: most procesowy
# ---------------------------------------------------------------------------------------------------------------


def test_W_N9_bridge_error_is_runtime_error(nhb):
    """W-N9, interfejsy §5: `BridgeError(RuntimeError)` — awaria mostu = wyjątek."""
    assert issubclass(nhb.BridgeError, RuntimeError)


_DIRECT_SUBSTRATE = r"""
import json, sys
from p3net.v006.benchmarks.nhb2plus import NHB2PlusSubstrate
from p3net.problem.genotype import Genotype
s = NHB2PlusSubstrate(bridge=False)
out = []
for vals in json.loads(sys.stdin.read()):
    o = s.objectives(Genotype(values=tuple(vals)))
    out.append([float(o[0]).hex(), float(o[1]).hex()])
sys.stdout.write(json.dumps(out))
"""


@pytest.mark.iiplus_query
def test_W_N9_bridge_query_equals_direct_query_in_iiplus_env(nhb, substrate, iiplus_python, tmp_path):
    """W-N9: „zapytanie przez most = zapytanie bezpośrednie w środowisku II-Plus” (D-N7). Bezpośrednio:
    `NHB2PlusSubstrate(bridge=False)` uruchomiony w środowisku II-Plus; porównanie bitowe w pamięci."""
    space = substrate.space()
    gs = _probe_genotypes(nhb, space)
    via_bridge = [(float(o[0]).hex(), float(o[1]).hex()) for o in (substrate.objectives(g) for g in gs)]
    env = dict(os.environ)
    env["PYTHONPATH"] = str(LIB_SRC) + os.pathsep + env.get("PYTHONPATH", "")
    r = subprocess.run(
        [iiplus_python, "-c", _DIRECT_SUBSTRATE],
        input=json.dumps([list(g.values) for g in gs], default=_jsonable),
        capture_output=True,
        text=True,
        timeout=600,
        cwd=tmp_path,
        env=env,
    )
    _check(r.returncode == 0, "W-N9: zapytanie bezpośrednie w środowisku II-Plus nie powiodło się")
    direct = [tuple(x) for x in json.loads(r.stdout)]
    ok = via_bridge == direct
    del via_bridge, direct, r
    _check(ok, "W-N9: zapytanie przez most ≠ zapytanie bezpośrednie")


@pytest.mark.iiplus_env
def test_W_N9_bridge_starts_in_init_and_close(nhb):
    """W-N9, interfejsy §10 I-N2: most startuje w `__init__` (`bridge_pid()` → int procesu żyjącego), `close()`
    kończy most bez wyjątku."""
    s = nhb.NHB2PlusSubstrate()
    try:
        pid = s.bridge_pid()
        assert isinstance(pid, int) and pid > 0 and pid != os.getpid()
    finally:
        s.close()


def test_W_N9_bridge_failure_raises_bridge_error(nhb):
    """W-N9: „awaria mostu = błąd, nie wartość domyślna” (interfejsy §5: `BridgeError`; §10 I-N2 `bridge_pid`).
    Proces mostu zabity → zapytanie poprawnego genotypu kończy się `BridgeError` (żadna wartość nie jest zwracana
    ani odczytywana)."""
    s = nhb.NHB2PlusSubstrate()
    try:
        g = _genotype(nhb, s.space())
        pid = s.bridge_pid()
        assert pid is not None
        _kill_and_wait(pid)
        with pytest.raises(nhb.BridgeError):
            s.objectives(g)
    finally:
        close = getattr(s, "close", None)
        if callable(close):
            try:
                close()
            except Exception:
                pass


# ---------------------------------------------------------------------------------------------------------------
# W-N10: kod komórki (bez wartości celów)
# ---------------------------------------------------------------------------------------------------------------


def test_W_N10_cell_operations_match_nhb2_card(nhb):
    """W-N10: „ta sama cyfra = ta sama operacja co w NHB-II” — porównanie z definicją NHB-II v005 zapisaną w karcie
    (§6 pkt 3: `CELL_OPERATIONS = (nor_conv_3x3, avg_pool_3x3, skip_connect, none)` = cyfry 0–3) i z kolejnością
    operacji w artykule II-Plus („convolution, average pooling, skip connection, or zero operation”, s. 4–5)."""
    assert tuple(nhb.CELL_OPERATIONS) == V005_CELL_OPERATIONS


def test_W_N10_cell_operations_match_nhb2_v005_module(nhb):
    """W-N10: porównanie na definicjach obu pakietów: `CELL_OPERATIONS` adaptera = `CELL_OPERATIONS` modułu NHB-II
    v005 (`implementation/experiments/search_spaces/nas_hpo_bench_ii_genotype.py`, import bez odczytu danych)."""
    sys.path.insert(0, str(EXPERIMENTS))
    try:
        mod = importlib.import_module("search_spaces.nas_hpo_bench_ii_genotype")
    finally:
        sys.path.remove(str(EXPERIMENTS))
    assert tuple(mod.CELL_OPERATIONS) == tuple(nhb.CELL_OPERATIONS)


@pytest.mark.iiplus_env
def test_W_N10_surrogate_input_cellcode_digit_is_operation_index(nhb, substrate):
    """W-N10, karta §2.3 i §6 pkt 3: `cellcode_k` w kluczu API = cyfra operacji krawędzi k wg `CELL_OPERATIONS`
    (k-ta współrzędna-krawędź w porządku VARIABLES ↔ `cellcode_k` — odpowiedź Q2-08). Bez zapytań do surogatu."""
    space = substrate.space()
    ops = nhb.CELL_OPERATIONS
    for e in range(6):
        for op in ops:
            g = _genotype(nhb, space, **{f"edge{e}": _edge_value(nhb, op)})
            key = substrate.surrogate_input(g)
            expected = [ops.index("nor_conv_3x3")] * 6
            expected[e] = ops.index(op)
            assert [int(key[f"cellcode_{k}"]) for k in range(6)] == expected


# ---------------------------------------------------------------------------------------------------------------
# W-N11: granice HV
# ---------------------------------------------------------------------------------------------------------------


def test_W_N11_hv_bounds_file_matches_recorded_hash(nhb):
    """W-N11: „Granice HV (D-N8) zapisane z hashem przed pierwszym runem” — plik `HV_BOUNDS_FILE` (ścieżka względna
    wobec korzenia repozytorium, odpowiedź Q2-12) istnieje, a jego sha256 = `HV_BOUNDS_SHA256` (stała w kodzie).
    Część procesowa W-N11 („przed pierwszym runem”, „niezależne od wyników ramion”) → poziom 5 (odpowiedź Q2-12)."""
    assert re.fullmatch(r"[0-9a-f]{64}", nhb.HV_BOUNDS_SHA256.lower())
    p = Path(nhb.HV_BOUNDS_FILE)
    assert not p.is_absolute()
    p = REPO_ROOT / p
    assert p.is_file()
    assert hashlib.sha256(p.read_bytes()).hexdigest() == nhb.HV_BOUNDS_SHA256.lower()


def test_W_N11_load_hv_bounds_format(nhb):
    """W-N11, D-N8, interfejsy §10 I-N3: `load_hv_bounds()` → `{"f1": (lo, hi), "f2": (lo, hi), "ref_point": (1.1,
    1.1)}`; f1 w [0, 100] (D-N8); f2: 0 ≤ lo < hi. Komunikaty bez liczb (granice f2 pochodzą z danych II-Plus)."""
    b = nhb.load_hv_bounds()
    _check(set(b) == {"f1", "f2", "ref_point"}, "W-N11: klucze load_hv_bounds() ≠ {f1, f2, ref_point}")
    _check(tuple(float(v) for v in b["f1"]) == (0.0, 100.0), "W-N11: granice f1 ≠ [0, 100] (D-N8)")
    _check(tuple(float(v) for v in b["ref_point"]) == (1.1, 1.1), "W-N11: punkt odniesienia ≠ (1,1; 1,1)")
    lo, hi = (float(v) for v in b["f2"])
    ok = 0.0 <= lo < hi and math.isfinite(hi)
    del lo, hi, b
    _check(ok, "W-N11: granice f2 nie spełniają 0 ≤ lo < hi")


def test_W_N11_load_hv_bounds_rejects_other_hash(nhb, monkeypatch, tmp_path):
    """W-N11, I-N3: plik granic o innym sha256 niż `HV_BOUNDS_SHA256` → `ValueError`. Podmiana `HV_BOUNDS_FILE`
    w module na kopię ze zmienionym bajtem; `load_hv_bounds` czyta stałe modułu w chwili wywołania (odpowiedź Q2-24
    (A), §10 I-N3 runda 2)."""
    src = REPO_ROOT / Path(nhb.HV_BOUNDS_FILE)
    tampered = tmp_path / src.name
    tampered.write_bytes(src.read_bytes() + b" ")
    monkeypatch.setattr(nhb, "HV_BOUNDS_FILE", str(tampered))
    with pytest.raises(ValueError):
        nhb.load_hv_bounds()


# ---------------------------------------------------------------------------------------------------------------
# W-N12: przypięcie kodu i modeli
# ---------------------------------------------------------------------------------------------------------------

_PIN = {
    "api_commit": CARD_API_COMMIT,
    "model_sha256": {name: hashlib.sha256(name.encode()).hexdigest() for name in EPOCH12_MODEL_FILES},
}


def _copy_pin():
    return {"api_commit": _PIN["api_commit"], "model_sha256": dict(_PIN["model_sha256"])}


def test_W_N12_verify_pinning_accepts_identical_manifest(nhb):
    """W-N12: manifest zgodny z przypięciem → brak wyjątku."""
    nhb.verify_pinning(_copy_pin(), _copy_pin())


@pytest.mark.parametrize("name", EPOCH12_MODEL_FILES)
def test_W_N12_verify_pinning_rejects_other_model_hash(nhb, name):
    """W-N12: „inny hash = odmowa” (interfejsy §5: `ValueError`)."""
    m = _copy_pin()
    m["model_sha256"][name] = "0" * 64
    with pytest.raises(ValueError):
        nhb.verify_pinning(m, _copy_pin())


def test_W_N12_verify_pinning_rejects_other_api_commit(nhb):
    """W-N12, D-N7 („kod i dane przypięte: commit API, hashe plików modeli”): inny commit API → `ValueError`
    (odpowiedź Q2-13 (c))."""
    m = _copy_pin()
    m["api_commit"] = "0" * 40
    with pytest.raises(ValueError):
        nhb.verify_pinning(m, _copy_pin())


def test_W_N12_verify_pinning_rejects_missing_model_file(nhb):
    """W-N12 (odpowiedź Q2-13 (c)): manifest bez hasha jednego z przypiętych plików → `ValueError`."""
    m = _copy_pin()
    del m["model_sha256"][EPOCH12_MODEL_FILES[0]]
    with pytest.raises(ValueError):
        nhb.verify_pinning(m, _copy_pin())


def test_W_N12_verify_pinning_rejects_extra_model_file(nhb):
    """W-N12 (odpowiedź Q2-13 (c)): manifest z nadmiarowym plikiem modelu → `ValueError`."""
    m = _copy_pin()
    m["model_sha256"]["extra_model.pt"] = "1" * 64
    with pytest.raises(ValueError):
        nhb.verify_pinning(m, _copy_pin())


@pytest.mark.iiplus_env
def test_W_N12_manifest_pins_card_commit_and_model_hashes(substrate):
    """W-N12: „commit API i hashe plików modeli w manifeście runu” — `api_commit` = commit z karty (§1); klucze
    `model_sha256` = nazwy plików (basename, Q2-13 (a)); wszystkie pliki wczytywane przez API przy konstrukcji
    (Q2-13 (b)): bezwarunkowo `mlp_config_epoch{12,200}.json`, `xgboost_total_time_epoch{12,200}.json` i `_config.json`
    (`api.py:282-342`), a do f1 — wagi `mlp_ranking_epoch12_valid_acc_weights.pt`. Wagi warunkowe (`test_acc`, epoka
    200) zależą od zawartości konfiguracji MLP: manifest = pliki faktycznie wczytane (odpowiedź Q2-27 (B)), więc są
    dopuszczone, nie wymagane."""
    m = substrate.manifest()
    assert m["api_commit"] == CARD_API_COMMIT
    hashes = m["model_sha256"]
    assert all(Path(str(k)).name == str(k) for k in hashes), "klucz model_sha256 ≠ nazwa pliku"
    assert all(re.fullmatch(r"[0-9a-f]{64}", str(v).lower()) for v in hashes.values())
    required = set(EPOCH12_MODEL_FILES) | {
        "mlp_config_epoch200.json",
        "xgboost_total_time_epoch200.json",
        "xgboost_total_time_epoch200_config.json",
    }
    assert required <= set(hashes), f"brak hashy: {sorted(required - set(hashes))}"
    allowed = required | {
        f"mlp_ranking_epoch{e}_{t}_weights.pt" for e in (12, 200) for t in ("valid_acc", "test_acc")
    }
    assert set(hashes) <= allowed, f"pliki spoza modeli API: {sorted(set(hashes) - allowed)}"
