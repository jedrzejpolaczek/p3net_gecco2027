"""Testy poziomu 1 — runda R13, sesja 1: moduł oracle (interfejs §13.23 I-D37, I-D38, I-D40 w części biblioteki;
rejestr G1 R5-B, G1-O10, A7, R12-A, R12-C; karta grafu D-G4f, D-G10a).

Własności: W-D30 (`measure_oracle`), W-D31 (`save_oracle_strengths` / `load_oracle_strengths`), I-D40 (q_star pliku =
q_star wywołującego). W-D32, W-D33 (sterowniki, adapter, runy) — autor testów 3.

Autor: niezależny autor testów (sesja 1), bez wglądu w implementację v006. Dane: wyłącznie atrapy (tablice wymyślone
w teście); nazwy instancji docelowych są tu tylko napisami wejścia strażnika, żadna ich tablica nie jest czytana.

Sygnatury zapisu i odczytu: odpowiedź autora na Q1-77 (runda R13-2), w `_save` i `_load`. Odpowiedzi Q1-77–Q1-80 mają
pierwszeństwo przed §13.23.
"""

from __future__ import annotations

import inspect
import itertools
import json
from pathlib import Path

import pytest

from _v006_s1_support import all_pairs, close, d_rank_reference, random_table_function
from p3net.problem.genotype import CategoricalDomain, Genotype, SearchSpace

SRC, SRC2 = "NB201/cifar100", "NB201/ImageNet16-120"
TARGET = "NB201/cifar10-valid"

#: Hash G6b: 2026-12-20 11:00:00 UTC. Daty wymyślone.
G6B = "2026-12-20T12:00:00+01:00"
LATER = ("2026-12-20T12:00:01+01:00",
         "2026-12-20T11:30:00+00:00")        # później jako chwila, wcześniej jako napis
NOT_LATER = ("2026-12-19T12:00:00+01:00",
             "2026-12-20T12:00:00+01:00",    # dokładnie hash
             "2026-12-20T11:00:00+00:00",    # ta sama chwila, inna strefa
             "2026-12-20T12:30:00+03:00")    # wcześniej jako chwila (09:30 UTC), później jako napis

SP3 = SearchSpace(domains=tuple(CategoricalDomain(values=tuple(range(k))) for k in (3, 2, 4)))
PAIRS3 = all_pairs(3)
C = {0: 0.5, 1: 1.0}


def _grid():
    return [Genotype(values=v) for v in itertools.product(*(d.values for d in SP3.domains))]


class _Sub:
    """Atrapa substratu z `query(genotype) -> (f1, f2)`; liczy zapytania."""

    def __init__(self, *fs):
        self.fs, self.calls = fs, 0

    def query(self, g):
        self.calls += 1
        return tuple(f(g) for f in self.fs)


class _Untouchable:
    def __getattr__(self, name):
        raise AssertionError(f"substrat użyty przed odmową: {name}")


_F = [random_table_function(SP3, seed=s) for s in (21, 22)]
_NOISE = [random_table_function(SP3, seed=s) for s in (31, 32)]


def _subs():
    """Repliki 1 i 2 obu celów: replika 2 = replika 1 + mały szum nieaddytywny (σ > 0)."""
    return _Sub(*_F), _Sub(*(lambda g, k=k: _F[k](g) + 0.1 * _NOISE[k](g) for k in (0, 1)))


def _ctx_list():
    return _grid()[::5]


def _ctx_map():
    """Inna lista dla każdej pary (długości 1, 2, 3)."""
    ctx = _grid()
    return {p: ctx[5 * n:5 * n + n + 1] for n, p in enumerate(PAIRS3)}


def _ctx(form):
    return _ctx_map() if form == "map" else _ctx_list()


_BY_FORM = object()


def _prov(contexts, context_seed=_BY_FORM):
    """`context_seed`: mapa → `None`, lista → liczba (Q1-73 (ii), Q1-76)."""
    if context_seed is _BY_FORM:
        context_seed = None if isinstance(contexts, dict) else 6061
    return {"replicas": (777, 888), "context_seed": context_seed}


def _oracle(contexts, *, instance=SRC, subs=None, c=None, context_seed=_BY_FORM,
            measured_at="2026-12-01T10:00:00+01:00", **hash_kw):
    from p3net.v006.oracle import measure_oracle
    s1, s2 = subs or _subs()
    return measure_oracle(s1, s2, SP3, contexts, c=dict(C) if c is None else c, instance=instance,
                          measured_at=measured_at, **_prov(contexts, context_seed), **hash_kw)


def _source(contexts, *, instance=SRC):
    from p3net.v006.measure_base import measure_source
    s1, s2 = _subs()
    return measure_source(s1, s2, SP3, contexts, c=dict(C), instance=instance, target=TARGET, **_prov(contexts))


def _same_results(a, b):
    assert a["D"] == b["D"]
    assert a["N"] == b["N"]
    for k in (0, 1):
        assert close(a["sigma"][k], b["sigma"][k], tol=1e-12), k


# ---------------------------------------------------------------------------
# W-D30 — strażnik
# ---------------------------------------------------------------------------

def test_W_D30_signature():
    """I-D37 (§13.23): `measure_oracle(rep1, rep2, space, contexts, *, c, instance, replicas, context_seed, measured_at,
    g6b_hash_at=None)`; domyślnie tylko `g6b_hash_at`; bez parametru `target`."""
    from p3net.v006.oracle import measure_oracle
    p = inspect.signature(measure_oracle).parameters
    assert list(p)[:4] == ["rep1", "rep2", "space", "contexts"]
    named = {"c", "instance", "replicas", "context_seed", "measured_at", "g6b_hash_at"}
    assert set(p) == {"rep1", "rep2", "space", "contexts"} | named
    assert all(p[n].kind is inspect.Parameter.KEYWORD_ONLY for n in named)
    assert p["g6b_hash_at"].default is None
    assert all(p[n].default is inspect.Parameter.empty for n in named - {"g6b_hash_at"})


@pytest.mark.parametrize("instance", [TARGET, "JAHS-Bench-201/cifar10", "JAHS-Bench-201/fashion", "FCNet/protein",
                                      "FCNet/parkinsons", "G1-15/cifar100", "NAS-HPO-Bench-II/cifar10",
                                      "NAS-HPO-Bench-II-Plus/cifar10"])
def test_W_D30_target_without_g6b_hash_refused_before_query(instance):
    """W-D30 (I-D37 (3); R5-B, R12-A: „Przed G6b tylko źródła NB201”): każda inna instancja bez hasha G6b → `ValueError`
    przed pierwszym zapytaniem — gdy `g6b_hash_at` pominięte i gdy podane `None`."""
    for kw in ({}, {"g6b_hash_at": None}):
        with pytest.raises(ValueError):
            _oracle(_ctx_list(), instance=instance, subs=(_Untouchable(), _Untouchable()),
                    measured_at="2027-06-01T10:00:00+01:00", **kw)


@pytest.mark.parametrize("measured_at", NOT_LATER)
@pytest.mark.parametrize("instance", [TARGET, "FCNet/protein", "NAS-HPO-Bench-II/cifar10",
                                      "NAS-HPO-Bench-II-Plus/cifar10"])
def test_W_D30_target_measured_not_after_hash_refused_before_query(instance, measured_at):
    """W-D30 („`measured_at` nie później niż hash → odmowa”): wcześniej, dokładnie w chwili hasha, ta sama chwila w innej
    strefie, i chwila wcześniejsza mimo późniejszego napisu → `ValueError`, obie repliki 0 zapytań."""
    subs = _subs()
    with pytest.raises(ValueError):
        _oracle(_ctx_list(), instance=instance, subs=subs, measured_at=measured_at, g6b_hash_at=G6B)
    assert [s.calls for s in subs] == [0, 0]


@pytest.mark.parametrize("measured_at", LATER)
@pytest.mark.parametrize("instance", [TARGET, "JAHS-Bench-201/fashion", "FCNet/protein",
                                      "NAS-HPO-Bench-II/cifar10", "NAS-HPO-Bench-II-Plus/cifar10"])
def test_W_D30_target_measured_after_hash_accepted(instance, measured_at):
    """W-D30, kontrola (I-D37 (3)): po hashu G6b znana instancja przechodzi, D, N, σ = te same wejścia na źródle
    (atrapa); odmowa nie jest bezwarunkowa. NHB-II i II-Plus jak pozostałe cele (Q1-79: `EXCLUDED_EVERYWHERE` tu nie
    obowiązuje)."""
    out = _oracle(_ctx_list(), instance=instance, measured_at=measured_at, g6b_hash_at=G6B)
    assert out["oracle"] is True
    _same_results(out, _source(_ctx_list()))


@pytest.mark.parametrize("form", ["list", "map"])
@pytest.mark.parametrize("kw", [{}, {"g6b_hash_at": None}, {"g6b_hash_at": G6B}],
                         ids=["default", "none", "before_hash"])
@pytest.mark.parametrize("instance", [SRC, SRC2])
def test_W_D30_nb201_sources_always_accepted(instance, kw, form):
    """W-D30 (I-D37 (2): „źródła NB201 (cifar100, ImageNet16-120) → zawsze”): bez hasha, z `None` i z hashem późniejszym
    niż `measured_at`."""
    out = _oracle(_ctx(form), instance=instance, measured_at="2026-12-01T10:00:00+01:00", **kw)
    assert set(out["D"]) == {0, 1}


@pytest.mark.parametrize("after_g6b", [False, True])
@pytest.mark.parametrize("instance", ["NB201/cifar10", "NB201/cifar100-valid", "NB201/no-such-set", "FCNet/Protein",
                                      "JAHS/cifar10", "cifar100", "nb201/cifar100", ""])
def test_W_D30_cifar10_and_unknown_always_refused_before_query(instance, after_g6b):
    """W-D30 (I-D37 (1); „`cifar10` zawsze”): `NB201/cifar10` i nazwy spoza listy instancji → `ValueError` przed
    zapytaniem także z ważnym hashem G6b."""
    kw = {"measured_at": LATER[0], "g6b_hash_at": G6B} if after_g6b else {}
    with pytest.raises(ValueError):
        _oracle(_ctx_list(), instance=instance, subs=(_Untouchable(), _Untouchable()), **kw)


@pytest.mark.parametrize("instance", [TARGET, "FCNet/protein"])
def test_W_D30_unparsable_measured_at_refused_for_target(instance):
    """W-D30 (I-D37 (3): „tylko z `g6b_hash_at` i `measured_at` później niż hash …, inaczej `ValueError`”): czas, którego
    nie da się odczytać, nie przepuszcza celu."""
    with pytest.raises(ValueError):
        _oracle(_ctx_list(), instance=instance, subs=(_Untouchable(), _Untouchable()), measured_at="zzz",
                g6b_hash_at=G6B)


# ---------------------------------------------------------------------------
# W-D30 — wynik i wspólny rdzeń
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("form", ["list", "map"])
@pytest.mark.parametrize("instance", [SRC, SRC2])
def test_W_D30_equals_measure_source_on_sources(instance, form):
    """W-D30 („D, N, σ na cifar100 = `measure_source` przy tych samych wejściach”; I-D34): lista i mapa kontekstów. D
    sprawdzone też z definicji (c[k], σ_k z wyniku), więc wspólny błąd obu funkcji w D nie przejdzie."""
    ctx = _ctx(form)
    out = _oracle(ctx, instance=instance)
    _same_results(out, _source(ctx, instance=instance))
    for k in (0, 1):
        assert out["sigma"][k] > 0
        for p in PAIRS3:
            ref = d_rank_reference(_F[k], SP3, *p, ctx[p] if form == "map" else ctx, c=C[k], sigma=out["sigma"][k])
            assert close(out["D"][k][p], ref, tol=1e-9), (k, p)


@pytest.mark.parametrize("form", ["list", "map"])
def test_W_D30_output_keys_and_oracle_flag(form):
    """I-D37 („Wyjście jak `measure_source` z `"oracle": true`”): klucze `measure_source` + `"oracle"`, wartość dokładnie
    `True`; `measure_source` flagi nie ma."""
    out, src = _oracle(_ctx(form)), _source(_ctx(form))
    assert "oracle" not in src
    assert set(out) == set(src) | {"oracle"}
    assert out["oracle"] is True


@pytest.mark.parametrize("form", ["list", "map"])
def test_W_D30_manifest_context_fields_as_measure_source(form):
    """I-D37 („Wyjście jak `measure_source`”): pola manifestu o kontekstach, c, instancji i replikach = jak w
    `measure_source` przy tych samych wejściach."""
    a, b = _oracle(_ctx(form))["manifest"], _source(_ctx(form))["manifest"]
    for name in ("instance", "replicas", "c", "context_mode", "context_seed", "context_generator", "n_contexts"):
        assert name in a and a[name] == b[name], name


@pytest.mark.parametrize("instance,measured_at,kw,hash_at", [
    (SRC, "2026-12-01T10:00:00+01:00", {}, None),
    (SRC, "2026-12-01T10:00:00+01:00", {"g6b_hash_at": G6B}, G6B),
    (TARGET, LATER[0], {"g6b_hash_at": G6B}, G6B)], ids=["source_no_hash", "source_hash", "target"])
def test_W_D30_manifest_target_and_times(instance, measured_at, kw, hash_at):
    """W-D30 (Q1-80: „manifest oracle zawiera target, measured_at, g6b_hash_at”): czasy z wejścia (brak hasha = `None`, pole
    obecne); `target` = instancja mierzona (oracle mierzy sam cel, G1-O10)."""
    man = _oracle(_ctx_list(), instance=instance, measured_at=measured_at, **kw)["manifest"]
    assert man["target"] == instance
    assert man["measured_at"] == measured_at
    assert "g6b_hash_at" in man and man["g6b_hash_at"] == hash_at


@pytest.mark.parametrize("form", ["list", "map"])
def test_W_D30_uses_shared_core_without_source_guard(form, monkeypatch):
    """W-D30 / I-D34, I-D37 („= `_measure_core` + strażnik; bez `SOURCE_ONLY_GUARD`”): liczenie idzie przez
    `_measure_core` (dokładnie jedno wywołanie), a `SOURCE_ONLY_GUARD` nie jest wołany."""
    import p3net.v006.analysis as analysis_mod
    import p3net.v006.measure_base as mb
    import p3net.v006.oracle as oracle_mod
    real, seen = mb._measure_core, []

    def spy(*a, **k):
        seen.append(1)
        return real(*a, **k)

    def boom(*a, **k):
        raise AssertionError("SOURCE_ONLY_GUARD wywołany w measure_oracle")

    for mod in (mb, oracle_mod):
        monkeypatch.setattr(mod, "_measure_core", spy, raising=False)
    for mod in (analysis_mod, mb, oracle_mod):
        monkeypatch.setattr(mod, "SOURCE_ONLY_GUARD", boom, raising=False)
    assert _oracle(_ctx(form))["D"]
    assert len(seen) == 1


@pytest.mark.parametrize("bad_c", [1.0, {0: 1.0}, {1: 1.0}])
@pytest.mark.parametrize("form", ["list", "map"])
def test_W_D30_c_must_be_map_of_both_objectives(form, bad_c):
    """W-D30 (I-D34, R9-G: c = mapa `{0, 1}`): liczba albo brak klucza → `ValueError`. Kontrola: pełna mapa przechodzi."""
    with pytest.raises(ValueError):
        _oracle(_ctx(form), c=bad_c)
    assert _oracle(_ctx(form), c={0: 1.0, 1: 1.0})["manifest"]["c"] == {0: 1.0, 1: 1.0}


@pytest.mark.parametrize("changed", [0, 1])
def test_W_D30_c_k_filters_only_d_k(changed):
    """W-D30 / W-D22 przy oracle: c celu z 0 na 1000 zmienia D tylko tego celu."""
    other = 1 - changed
    lo = _oracle(_ctx_list(), c={0: 0.0, 1: 0.0})
    hi = _oracle(_ctx_list(), c={changed: 1000.0, other: 0.0})
    assert hi["D"][other] == lo["D"][other]
    assert hi["D"][changed] != lo["D"][changed]


def test_W_D30_does_not_calibrate(monkeypatch):
    """I-D37 (c jest wejściem; wspólny rdzeń nie kalibruje, R11-D): podmiana `calibrate_c_quantile` na wyjątek nie
    przeszkadza pomiarowi."""
    import p3net.v006.graph as graph_mod
    import p3net.v006.measure_base as mb
    import p3net.v006.oracle as oracle_mod

    def boom(*a, **k):
        raise AssertionError("kalibracja wywołana w measure_oracle")

    for mod in (graph_mod, mb, oracle_mod):
        monkeypatch.setattr(mod, "calibrate_c_quantile", boom, raising=False)
    assert _oracle(_ctx_list())["manifest"]["c"] == C


def test_W_D30_single_replica_sigma_zero_c_zero():
    """W-D30 (R12-C: bez drugiej repliki σ = 0, c = 0; Q1-80: wywołujący podaje rep2 = rep1): ten sam substrat jako obie
    repliki i c = 0 → σ = 0, N = 0, D bez filtra (definicja)."""
    sub = _Sub(*_F)
    out = _oracle(_ctx_list(), subs=(sub, sub), c={0: 0.0, 1: 0.0})
    for k in (0, 1):
        assert out["sigma"][k] == 0
        assert all(v == 0 for v in out["N"][k].values())
        for p in PAIRS3:
            assert close(out["D"][k][p], d_rank_reference(_F[k], SP3, *p, _ctx_list()), tol=1e-9), (k, p)
    assert any(v > 0 for v in out["D"][0].values())


@pytest.mark.parametrize("edit", ["missing", "foreign", "empty_list", "map_numeric_seed", "list_none_seed"])
def test_W_D30_context_errors_refused_before_query(edit):
    """W-D30 (Q1-80; I-D33, Q1-76, I1-18 (b)): te same odmowy kontekstów co w `measure_source`:
    brak pary, obca para, pusta lista pary, mapa z liczbowym seedem, lista z `None` → `ValueError`, 0 zapytań."""
    ctx, kw = _ctx_map(), {}
    if edit == "missing":
        del ctx[(1, 2)]
    elif edit == "foreign":
        ctx[(0, 3)] = _grid()[:1]
    elif edit == "empty_list":
        ctx[(0, 2)] = []
    elif edit == "map_numeric_seed":
        kw = {"context_seed": 6061}
    else:
        ctx, kw = _ctx_list(), {"context_seed": None}
    subs = _subs()
    with pytest.raises(ValueError):
        _oracle(ctx, subs=subs, **kw)
    assert [s.calls for s in subs] == [0, 0]


# ---------------------------------------------------------------------------
# W-D31 — plik; I-D40 — q_star
# ---------------------------------------------------------------------------

_STRENGTHS = {0: {(1, 2): 0.25, (0, 1): 0.5, (0, 2): 0.0}, 1: {(0, 2): 0.125, (1, 2): 0.75}}
_MANIFEST = {"instance": SRC, "replicas": [777, 888], "context_mode": "all"}


def _path(tmp_path, target=SRC, sub="oracle"):
    """`oracle__<przestrzeń>__<zbiór>.json` (Q1-77); katalog i nazwę wybiera wywołujący."""
    root = tmp_path / "v006" / sub
    root.mkdir(parents=True, exist_ok=True)
    return root / f"oracle__{target.replace('/', '__')}.json"


def _save(path, *, strengths=None, target=SRC, q_star=30, manifest=None):
    """`save_oracle_strengths(base_strengths, path, *, target, q_star, manifest)` (Q1-77)."""
    from p3net.v006.oracle import save_oracle_strengths
    save_oracle_strengths(_STRENGTHS if strengths is None else strengths, path, target=target, q_star=q_star,
                          manifest=dict(_MANIFEST) if manifest is None else manifest)
    return path


def _load(path, *, target=SRC):
    """`load_oracle_strengths(path, *, target)` (Q1-77)."""
    from p3net.v006.oracle import load_oracle_strengths
    return load_oracle_strengths(path, target=target)


def _read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _edit(path, fn):
    doc = _read(path)
    fn(doc)
    Path(path).write_text(json.dumps(doc), encoding="utf-8")


def _norm(bs):
    return {k: {tuple(p): v for p, v in m.items()} for k, m in bs.items()}


def _save_base(path, *, target=SRC, sources=(SRC2,), q_star=30, q_r_star=30):
    from p3net.v006.graph import save_base_strengths
    save_base_strengths(_STRENGTHS, path, target=target, sources=list(sources), q_star=q_star, q_r_star=q_r_star)
    return path


def test_W_D31_signatures():
    """W-D31 (Q1-77): `save_oracle_strengths(base_strengths, path, *, target, q_star, manifest)`,
    `load_oracle_strengths(path, *, target)`; bez `root`, parametry nazwane bez wartości domyślnych (I-D40: q_star podaje
    wywołujący)."""
    from p3net.v006.oracle import load_oracle_strengths, save_oracle_strengths
    for fn, pos, named in ((save_oracle_strengths, ["base_strengths", "path"], ["target", "q_star", "manifest"]),
                           (load_oracle_strengths, ["path"], ["target"])):
        p = inspect.signature(fn).parameters
        assert list(p)[:len(pos)] == pos and set(p) == set(pos) | set(named), fn
        assert all(p[n].kind is inspect.Parameter.KEYWORD_ONLY for n in named), fn
        assert all(v.default is inspect.Parameter.empty for v in p.values()), fn


def test_W_D31_roundtrip(tmp_path):
    """W-D31 (I-D38 „zapis i odczyt”; Q1-77: wynik `{"base_strengths", "q_star"}`): siły per cel 0 / 1 i pary (i, j) oraz
    `q_star` odtwarzają się dokładnie."""
    got = _load(_save(_path(tmp_path)))
    assert set(got) == {"base_strengths", "q_star"}
    assert _norm(got["base_strengths"]) == _STRENGTHS
    assert got["q_star"] == 30


def test_W_D31_roundtrip_of_measure_oracle_result(tmp_path):
    """W-D31: D i manifest z `measure_oracle` (klucze całkowite, krotka replik) dają się zapisać i odczytać bez zmiany D."""
    out = _oracle(_ctx_map())
    got = _load(_save(_path(tmp_path), strengths=out["D"], manifest=out["manifest"]))
    assert _norm(got["base_strengths"]) == out["D"]


def test_W_D31_file_fields(tmp_path):
    """W-D31 (I-D38: pola `"oracle": true`, `"target"`, `"strengths"`, `"strengths_hash"`, `"q_star"`, manifest): flaga
    dokładnie `true`; `strengths` jak I-B6 (f1 / f2, posortowane po (i, j)); manifest pod `"manifest"`; bez `sources`
    (oracle nie ma źródeł)."""
    doc = _read(_save(_path(tmp_path)))
    assert {"oracle", "target", "strengths", "strengths_hash", "q_star", "manifest"} <= set(doc)
    assert "sources" not in doc
    assert doc["oracle"] is True
    assert doc["target"] == SRC
    assert doc["strengths"] == {"f1": [[0, 1, 0.5], [0, 2, 0.0], [1, 2, 0.25]], "f2": [[0, 2, 0.125], [1, 2, 0.75]]}
    assert isinstance(doc["strengths_hash"], str) and len(doc["strengths_hash"]) == 64
    assert doc["manifest"] == _MANIFEST


@pytest.mark.parametrize("instance,name", [(SRC, "oracle__NB201__cifar100.json"),
                                           (SRC2, "oracle__NB201__ImageNet16-120.json"),
                                           ("FCNet/protein", "oracle__FCNet__protein.json"),
                                           (SRC, "inna_nazwa.json")])
def test_W_D31_writes_exactly_to_path(tmp_path, monkeypatch, instance, name):
    """W-D31 (Q1-77: zapis trafia dokładnie w `path`, nazwę i katalog wybiera wywołujący): po zapisie jedynym plikiem
    w drzewie testu (z katalogiem bieżącym i sąsiednim `base/`) jest `path`; plik da się odczytać."""
    path = _path(tmp_path).with_name(name)
    (path.parent.parent / "base").mkdir()
    cwd = tmp_path / "cwd"
    cwd.mkdir()
    monkeypatch.chdir(cwd)
    _save(path, target=instance)
    assert [p for p in tmp_path.rglob("*") if p.is_file()] == [path]
    assert _load(path, target=instance)["q_star"] == 30


def test_W_D31_two_instances_side_by_side(tmp_path):
    """W-D31: pliki dwóch instancji nie nadpisują się."""
    a = _save(_path(tmp_path), target=SRC, q_star=20)
    b = _save(_path(tmp_path, SRC2), target=SRC2, q_star=50, strengths={0: {(0, 1): 1.0}, 1: {(0, 1): 0.5}})
    assert _load(a)["q_star"] == 20 and _load(b, target=SRC2)["q_star"] == 50
    assert _norm(_load(a)["base_strengths"]) == _STRENGTHS


def _bump_hash(doc):
    h = doc["strengths_hash"]
    doc["strengths_hash"] = ("0" if h[0] != "0" else "1") + h[1:]


@pytest.mark.parametrize("edit", [
    pytest.param(lambda d: d["strengths"]["f1"][0].__setitem__(2, 0.9), id="d_f1"),
    pytest.param(lambda d: d["strengths"]["f2"][0].__setitem__(2, 0.9), id="d_f2"),
    pytest.param(lambda d: d["strengths"]["f1"].pop(), id="pair_removed"),
    pytest.param(_bump_hash, id="stored_hash"),
    pytest.param(lambda d: d.__setitem__("q_star", 50), id="q_star"),
])
def test_W_D31_wrong_checksum_refused(tmp_path, edit):
    """W-D31 („zła suma → odmowa”): zmiana D, usunięcie pary, zmiana sumy albo `q_star` w pliku → `ValueError`.
    Suma obejmuje `q_star` (Q1-78). Kontrola: plik przed zmianą przechodzi."""
    path = _save(_path(tmp_path))
    _load(path)
    _edit(path, edit)
    with pytest.raises(ValueError):
        _load(path)


def test_W_D31_checksum_depends_on_strengths_and_q_star(tmp_path):
    """W-D31 (Q1-78: suma „jak w bazie” i obejmuje `q_star`): te same siły i q_star (inna kolejność par) → ta sama suma;
    inne q_star albo inna siła → inna. SHA-256: 64 cyfry szesnastkowe małe."""
    def h(name, **kw):
        return _read(_save(_path(tmp_path, sub=name), **kw))["strengths_hash"]

    ref = h("a")
    assert len(ref) == 64 and set(ref) <= set("0123456789abcdef")
    assert h("b", strengths={k: dict(reversed(list(m.items()))) for k, m in _STRENGTHS.items()}) == ref
    assert h("c", q_star=20) != ref
    assert h("d", strengths={**_STRENGTHS, 1: {**_STRENGTHS[1], (0, 2): 0.5}}) != ref


def test_W_D31_load_refuses_other_target(tmp_path):
    """W-D31 (I-D38 pole `"target"`; jak I-B6): odczyt pliku dla innej instancji → `ValueError`."""
    path = _save(_path(tmp_path))
    with pytest.raises(ValueError):
        _load(path, target=SRC2)


@pytest.mark.parametrize("flag", ["absent", False])
def test_W_D31_load_refuses_file_without_flag(tmp_path, flag):
    """W-D31 (I-D38, I-D2): plik oracle z usuniętą albo fałszywą flagą → `ValueError`. Kontrola: z flagą przechodzi."""
    path = _save(_path(tmp_path))
    _load(path)
    _edit(path, lambda d: d.pop("oracle") if flag == "absent" else d.__setitem__("oracle", flag))
    with pytest.raises(ValueError):
        _load(path)


def test_W_D31_base_file_refused_by_load_oracle(tmp_path):
    """W-D31 (polecenie R13: „plik bazy nie przechodzi przez `load_oracle_strengths`”): poprawny plik I-B6 tego samego celu
    (`load_base_strengths` go przyjmuje) → `ValueError`."""
    from p3net.v006.graph import load_base_strengths
    path = _save_base(tmp_path / "NB201__cifar100.json")
    assert load_base_strengths(path, target=SRC)["q_star"] == 30
    with pytest.raises(ValueError):
        _load(path)


@pytest.mark.parametrize("q_r_star", [30, None])
def test_W_D31_base_file_with_added_flag_refused_by_load_oracle(tmp_path, q_r_star):
    """W-D31 (Q1-78: „plik bazy z dopisanym "oracle": true odrzucany (zła suma → `ValueError`)”): sam dopisek flagi, i dopisek
    flagi z manifestem (więc odmowa nie wynika z braku pola), przy q_r_star liczbowym i `None`."""
    path = _save_base(tmp_path / "base.json", q_r_star=q_r_star)
    _edit(path, lambda d: d.__setitem__("oracle", True))
    with pytest.raises(ValueError):
        _load(path)
    _edit(path, lambda d: d.__setitem__("manifest", dict(_MANIFEST)))
    with pytest.raises(ValueError):
        _load(path)


def test_W_D31_oracle_file_refused_by_load_base(tmp_path):
    """W-D31 („plik oracle nie przechodzi przez `load_base_strengths`”; Q1-78: `ValueError`, nie `KeyError`). Kontrola: te
    same siły zapisane jako baza przechodzą."""
    from p3net.v006.graph import load_base_strengths
    path = _save(_path(tmp_path))
    load_base_strengths(_save_base(tmp_path / "base.json"), target=SRC)
    with pytest.raises(ValueError):
        load_base_strengths(path, target=SRC)


def test_W_D31_base_functions_still_refuse_source_equal_target(tmp_path):
    """W-D31 (I-D38: „`save_base_strengths` / `load_base_strengths` bez zmian (dalej odrzucają źródło równe celowi)”): siły
    celu nie dadzą się zapisać i odczytać jako baza tego celu."""
    from p3net.v006.graph import load_base_strengths
    with pytest.raises(ValueError):
        path = _save_base(tmp_path / "base.json", target=SRC, sources=(SRC,))
        load_base_strengths(path, target=SRC)


@pytest.mark.parametrize("q_star", [5, 30, 75])
def test_I_D40_q_star_in_file_is_the_callers(tmp_path, q_star):
    """I-D40 (G1-O10: oracle przy q* głównej bazy celu): `q_star` w pliku i z odczytu = podany przez wywołującego; te
    same siły przy różnych q_star dają te same `strengths`."""
    path = _save(_path(tmp_path), q_star=q_star)
    doc = _read(path)
    assert doc["q_star"] == q_star and type(doc["q_star"]) is int
    assert _load(path)["q_star"] == q_star
    other = _read(_save(_path(tmp_path, sub="other"), q_star=20))
    assert doc["strengths"] == other["strengths"]


def test_I_D40_q_star_copied_from_base_file(tmp_path):
    """I-D40 („`q_star` pliku oracle = `q_star` głównej bazy tego celu”), część biblioteki: q* odczytane z pliku bazy celu
    i podane dalej jest takie samo w pliku oracle."""
    from p3net.v006.graph import load_base_strengths
    q = load_base_strengths(_save_base(tmp_path / "base.json", q_star=50), target=SRC)["q_star"]
    assert q == 50
    assert _read(_save(_path(tmp_path), q_star=q))["q_star"] == 50
