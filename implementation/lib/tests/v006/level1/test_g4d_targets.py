"""Testy poziomu 1 — rundy G4d-2–G4d-4, cele miary z rekordów v005 (interfejs §13.4 I-D14, §13.8, §13.9, §13.10;
karta grafu §14 D-G13a; rejestr G1 R4 S16, R6-A, R6-B; odpowiedzi Q1-51, Q1-59, Q1-62, Q1-63).

Własność: W-D14 (cele z v005: mediany z seedów 62–91, sha256 w pliku, sprawdzenie komórek).
Autor: niezależny autor testów (sesja 1), bez wglądu w implementację. Dane: wyłącznie rekordy syntetyczne według
schematu z odpowiedzi Q1-51 (`method`, `search_space`, `budget`, `seed`, `history: [{"genotype", "objectives"}]`)
w układzie Q1-59 (ii) (b) `records_root/raw/v005_*.json`; żaden rekord `c674c91e` nie jest czytany. Wskaźnik =
atrapa `indicator(history, space)` (Q1-59 (i): parametr obowiązkowy; Q1-62 (ii), §13.10: wołany z `rec["history"]`).

Jeden wskaźnik na przestrzeń (R6-B; Q1-62 (i) (a), §13.10): `targets_from_traces` przyjmuje i zwraca jeden klucz
wskaźnika na przestrzeń. Przestrzenie = nazwy instancji v006; rekordy wybierane po `search_space == V005_KEY[space]`
(§13.10). Pełna tabela `V005_KEY` (9 przestrzeni) w `p3net.v006.measure_base` — §13.11, Q1-64 (i); `indicator`
dostaje nazwę instancji v006 (Q1-64 (ii)).
"""

from __future__ import annotations

import hashlib
import json
import statistics

import pytest

SEEDS = range(62, 92)
BUDGETS = (50, 75, 100, 200, 350)
CELL_BUDGETS = (50, 100, 200)
CANONICAL = "v005_p3_canonical"
SPACE_IGD = "FCNet/protein"
SPACE_HV = "JAHS-Bench-201/cifar10"
V005_PROTEIN = "fcnet_protein_structure_v005"        # §13.10, przykład `V005_KEY`
KEY = {SPACE_IGD: "igd+", SPACE_HV: "hv"}

# §13.11 (Q1-64 (i)): pełna tabela V005_KEY; wskaźnik wg R6-B (IGD+: FCNet, NHB-II, NB201; HV: JAHS).
V005_KEY_TABLE = {
    "FCNet/naval": "fcnet_naval_propulsion_v005",
    "FCNet/parkinsons": "fcnet_parkinsons_telemonitoring_v005",
    "FCNet/protein": "fcnet_protein_structure_v005",
    "FCNet/slice": "fcnet_slice_localization_v005",
    "JAHS-Bench-201/cifar10": "jahs_bench_201_v005",
    "JAHS-Bench-201/colorectal": "jahs_bench_201_colorectal_v005",
    "JAHS-Bench-201/fashion": "jahs_bench_201_fashion_v005",
    "NB201/cifar10-valid": "nas_bench_201_v005",
    "NAS-HPO-Bench-II/cifar10": "nas_hpo_bench_ii_v005",
}
KEY9 = {sp: ("hv" if sp.startswith("JAHS") else "igd+") for sp in V005_KEY_TABLE}


def _hv(seed):
    """Ślad HV runu: (seed − 61)² + i/1000 — mediana po seedach ≠ średnia, a wartość @b = ślad[b − 1] ≠ ślad[b]."""
    return [float((seed - 61) ** 2) + i / 1000 for i in range(350)]


def _igd(seed):
    return [1000.0 - (seed - 61) ** 2 - i / 1000 for i in range(350)]


_TRACE = {SPACE_IGD: _igd, SPACE_HV: _hv}


def _traces(spaces=(SPACE_IGD, SPACE_HV), seeds=SEEDS, length=350):
    return {sp: {s: {KEY[sp]: _TRACE[sp](s)[:length]} for s in seeds} for sp in spaces}


def _expected():
    # mediana (s − 61)² po s = 62…91 → (15² + 16²)/2 = 240,5 [MÓJ RACHUNEK]; średnia = 315,17 ≠ mediana
    return {SPACE_HV: {b: {"hv": 240.5 + (b - 1) / 1000} for b in BUDGETS},
            SPACE_IGD: {b: {"igd+": 1000.0 - 240.5 - (b - 1) / 1000} for b in BUDGETS}}


def _sha_str_keys(targets):
    """Q1-63 (b), §13.10: kanoniczny JSON `targets` z kluczami budżetów jako `str` = postać po odczycie pliku."""
    as_file = json.loads(json.dumps(targets))
    canon = json.dumps(as_file, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------------------
# targets_from_traces
# ---------------------------------------------------------------------------

def test_W_D14_targets_from_traces_median_of_prefix_values():
    """W-D14 / D-G13a (odpowiedź Q1-51; Q1-59 (i) (a): moduł `p3net.v006.measure_base`; (iii) (a): budżety `int`;
    Q1-62 (i) (a): jeden klucz wskaźnika na przestrzeń): `targets_from_traces(traces, budgets=(50, 75, 100, 200,
    350))` → {przestrzeń: {b: {wskaźnik: mediana}}}; wartość @b = ślad[b − 1]; mediana `statistics.median` po 30
    seedach. Ręcznie: HV @b = 240,5 + (b − 1)/1000, IGD+ @b = 759,5 − (b − 1)/1000. Test padnie dla średniej zamiast
    mediany i dla ślad[b] zamiast ślad[b − 1]."""
    from p3net.v006.measure_base import targets_from_traces
    out = targets_from_traces(_traces())
    exp = _expected()
    assert set(out) == {SPACE_IGD, SPACE_HV}
    for sp in (SPACE_IGD, SPACE_HV):
        assert set(out[sp]) == set(BUDGETS)
        for b in BUDGETS:
            assert set(out[sp][b]) == {KEY[sp]}, (sp, b)
            assert out[sp][b][KEY[sp]] == pytest.approx(exp[sp][b][KEY[sp]], abs=1e-9), (sp, b)
    hv100 = sorted(_hv(s)[99] for s in SEEDS)
    assert out[SPACE_HV][100]["hv"] == pytest.approx(statistics.median(hv100), abs=1e-12)


@pytest.mark.parametrize("seeds,length", [
    (range(61, 91), 350),          # seedy przesunięte (61 ∉ 62–91)
    (range(62, 91), 350),          # 29 seedów (brak 91)
    (range(62, 93), 350),          # seed 92 nadmiarowy
    (SEEDS, 349),                  # ślad krótszy niż 350
])
def test_W_D14_targets_from_traces_refuses_wrong_seeds_or_short_trace(seeds, length):
    """Odpowiedź Q1-51: seedy ≠ 62–91 albo ślad < 350 → `ValueError` (cele tylko z pełnych runów b = 350 na seedach
    z P11)."""
    from p3net.v006.measure_base import targets_from_traces
    with pytest.raises(ValueError):
        targets_from_traces(_traces(seeds=seeds, length=length))


# ---------------------------------------------------------------------------
# targets_from_v005 — rekordy syntetyczne w raw/v005_*.json + atrapa indicator
# ---------------------------------------------------------------------------

def _record(seed, *, search_space=V005_PROTEIN, method=CANONICAL, budget=350, poison=False):
    """Rekord v005 wg schematu Q1-51. Pierwsza współrzędna celów niesie wartość śladu atrapy; `poison` → 1e9 (rekord,
    który nie ma prawa wejść do celów, przesunąłby medianę)."""
    vals = [1e9] * budget if poison else _igd(seed)[:budget]
    return {"method": method, "search_space": search_space, "budget": budget, "seed": seed,
            "history": [{"genotype": [i % 5, seed % 7], "objectives": [v, 0.0]} for i, v in enumerate(vals)]}


def _indicator(history, space):
    """Atrapa wskaźnika (§13.10: `indicator(history, space)`, jeden klucz wg przestrzeni; §13.11, Q1-64 (ii): `space`
    = nazwa instancji v006 — klucz v005 kończy test błędem). Ślad[t] = pierwsza współrzędna celów punktu t."""
    assert space in KEY9, f"indicator dostał {space!r}, a nie nazwę instancji v006"
    return {KEY9[space]: [float(h["objectives"][0]) for h in history]}


def _name(rec):
    return f"{rec['method']}__{rec['search_space']}__budget{rec['budget']}__seed{rec['seed']}.json"


def _write(root, recs, sub="raw"):
    d = root / sub
    d.mkdir(parents=True, exist_ok=True)
    for r in recs:
        (d / _name(r)).write_text(json.dumps(r), encoding="utf-8")


def _canonical(seeds=SEEDS):
    return [_record(s) for s in seeds]


def _cells(seeds=SEEDS):
    """Komórki b ∈ {50, 100, 200} (Q1-59 (v)): rekord kanoniczny przy b = historia[:b] rekordu b = 350."""
    return [_record(s, budget=b) for s in seeds for b in CELL_BUDGETS]


def _decoys():
    return [
        _record(70, method="v005_p3_elympus", poison=True),            # inna metoda, b = 350
        _record(92, poison=True),                                      # seed spoza 62–91
        _record(61, poison=True),                                      # seed spoza 62–91
        _record(72, search_space="fcnet_slice_localization_x", poison=True),   # inny `search_space`
    ]


def _poisoned_outside_raw(root):
    """Rekordy kanoniczne z wartościami 1e9 poza wzorcem `raw/v005_*.json`: w katalogu głównym i w `raw/` pod nazwą
    bez prefiksu `v005_` — nie mają prawa zostać przeczytane (Q1-59 (ii) (b))."""
    bad = _record(80, poison=True)
    _write(root, [bad], sub=".")
    (root / "raw" / "copy_seed80.json").write_text(json.dumps(bad), encoding="utf-8")


def _full_root(root):
    _write(root, _canonical() + _cells() + _decoys())
    _poisoned_outside_raw(root)


def _targets_igd():
    from p3net.v006.measure_base import targets_from_traces
    return targets_from_traces(_traces(spaces=(SPACE_IGD,)))


def test_W_D14_targets_from_v005_filters_records_and_matches_traces(tmp_path):
    """W-D14 / D-G13a (Q1-51; Q1-59 (ii) (b): `records_root/raw/v005_*.json` filtrowane po `method`, `budget`,
    seedach; §13.10: `spaces` = nazwy instancji v006, rekordy po `search_space == V005_KEY[space]`): cele = cele z
    `targets_from_traces` na śladach atrapy. Wabiki: inna metoda, seedy 61 i 92, inny `search_space`, komórki
    b ∈ {50, 100, 200} (nie wchodzą do celów), plik poza `raw/` i plik w `raw/` bez prefiksu `v005_` — każdy wczytany
    przesunąłby medianę albo zdublował seed."""
    from p3net.v006.measure_base import targets_from_v005
    _full_root(tmp_path)
    out = targets_from_v005(tmp_path, [SPACE_IGD], indicator=_indicator)
    assert out["targets"] == _targets_igd()
    assert sorted(out["seeds"]) == list(SEEDS)
    assert out["source_commit"] == "c674c91e"


def test_W_D14_targets_from_v005_indicator_is_mandatory(tmp_path):
    """Q1-59 (i) (a), §13.9: `indicator` obowiązkowy (~~domyślnie liczony jak miara v006~~) — wywołanie bez niego
    kończy się błędem wywołania, nie domyślnym wskaźnikiem."""
    from p3net.v006.measure_base import targets_from_v005
    _write(tmp_path, _canonical() + _cells())
    with pytest.raises(TypeError):
        targets_from_v005(tmp_path, [SPACE_IGD])


def test_W_D14_cell_check_true_when_cells_are_prefixes(tmp_path):
    """W-D14 (Q1-59 (v), §13.9: `cell_check[space][b]` (b ∈ {50, 100, 200}) = dla każdego seeda historia rekordu
    komórki b == `history[:b]` rekordu b = 350, porównanie dokładne celów): komórki zbudowane jako prefiksy →
    wszystkie True; klucze: przestrzeń × {50, 100, 200}, wartości `bool`."""
    from p3net.v006.measure_base import targets_from_v005
    _full_root(tmp_path)
    cc = targets_from_v005(tmp_path, [SPACE_IGD], indicator=_indicator)["cell_check"]
    assert set(cc) == {SPACE_IGD}
    assert set(cc[SPACE_IGD]) == set(CELL_BUDGETS)
    assert all(v is True for v in cc[SPACE_IGD].values()), cc[SPACE_IGD]


def test_W_D14_cell_check_false_for_one_altered_cell(tmp_path):
    """W-D14 (Q1-59 (v): „dla każdego seeda”, „porównanie dokładne”): w komórce b = 100 jeden seed (77) ma drugi cel
    ostatniego punktu zmieniony o 1e-12 → `cell_check[...][100]` False; komórki 50 i 200 True; cele bez zmian
    (komórki nie wchodzą do celów, a atrapa wskaźnika czyta tylko pierwszy cel)."""
    from p3net.v006.measure_base import targets_from_v005
    cells = _cells()
    for r in cells:
        if r["budget"] == 100 and r["seed"] == 77:
            r["history"][-1]["objectives"][1] += 1e-12
    _write(tmp_path, _canonical() + cells)
    out = targets_from_v005(tmp_path, [SPACE_IGD], indicator=_indicator)
    assert out["cell_check"][SPACE_IGD][100] is False
    assert out["cell_check"][SPACE_IGD][50] is True and out["cell_check"][SPACE_IGD][200] is True
    assert out["targets"] == _targets_igd()


@pytest.mark.parametrize("b", CELL_BUDGETS)
def test_W_D14_cell_check_missing_cell_record_raises(tmp_path, b):
    """W-D14 (Q1-62 (iii), §13.10: brak rekordu komórki → `ValueError` (przestrzeń, b, seed); „w v005 każda komórka
    ma 270 rekordów”): bez rekordu komórki b dla seeda 77 — `ValueError`, nie `cell_check` False ani brak klucza."""
    from p3net.v006.measure_base import targets_from_v005
    cells = [r for r in _cells() if not (r["budget"] == b and r["seed"] == 77)]
    _write(tmp_path, _canonical() + cells)
    with pytest.raises(ValueError):
        targets_from_v005(tmp_path, [SPACE_IGD], indicator=_indicator)


def test_W_D14_targets_from_v005_sha256_and_fields(tmp_path):
    """W-D14 („sha256 w pliku”; Q1-51: `{"targets", "seeds", "source_commit", "cell_check", "sha256"}`; Q1-63 (b),
    §13.10: sha256 = kanoniczny JSON `targets` z kluczami budżetów jako `str` (`sort_keys=True`,
    `separators=(",", ":")`), ten sam w pamięci i po odczycie pliku). Kontrola: hash z kluczami `int` jest inny
    (kolejność 50 < 100 vs "100" < "50") — test rozróżnia obie kanonizacje."""
    from p3net.v006.measure_base import targets_from_v005
    _write(tmp_path, _canonical() + _cells())
    out = targets_from_v005(tmp_path, [SPACE_IGD], indicator=_indicator)
    assert set(out) == {"targets", "seeds", "source_commit", "cell_check", "sha256"}
    assert out["sha256"] == _sha_str_keys(out["targets"])
    int_keys = json.dumps(out["targets"], sort_keys=True, separators=(",", ":"))
    assert hashlib.sha256(int_keys.encode("utf-8")).hexdigest() != out["sha256"]


def test_W_D14_targets_sha256_verifiable_from_file_alone(tmp_path):
    """Q1-63 (b), §13.10 („ten sam w pamięci i po odczycie pliku”): wynik zapisany do JSON i odczytany — hash
    przeliczony z odczytanego `targets` (klucze `str`) = zapisany `sha256`."""
    from p3net.v006.measure_base import targets_from_v005
    _write(tmp_path, _canonical() + _cells())
    out = targets_from_v005(tmp_path, [SPACE_IGD], indicator=_indicator)
    f = tmp_path / "targets.json"
    f.write_text(json.dumps(out), encoding="utf-8")
    back = json.loads(f.read_text(encoding="utf-8"))
    canon = json.dumps(back["targets"], sort_keys=True, separators=(",", ":"))
    assert hashlib.sha256(canon.encode("utf-8")).hexdigest() == back["sha256"]


def test_W_D14_targets_from_v005_missing_seed_refused(tmp_path):
    """Q1-51 (seedy ≠ 62–91 → `ValueError`): bez rekordu b = 350 seeda 91 — `ValueError`, nie cele z 29 seedów."""
    from p3net.v006.measure_base import targets_from_v005
    recs = [r for r in _canonical() if r["seed"] != 91]
    _write(tmp_path, recs + _cells())
    with pytest.raises(ValueError):
        targets_from_v005(tmp_path, [SPACE_IGD], indicator=_indicator)


# ---------------------------------------------------------------------------
# V005_KEY — pełna tabela i cele dla 9 przestrzeni (§13.11, Q1-64)
# ---------------------------------------------------------------------------

def test_W_D14_v005_key_full_table():
    """§13.11 (Q1-64 (i)): `V005_KEY` w `p3net.v006.measure_base` = dokładnie tabela 9 przestrzeni (nazwa instancji
    v006 → klucz `analysis_v005.spec.SPACES`); źródła NB201 i II-Plus poza tabelą."""
    from p3net.v006.measure_base import V005_KEY
    assert dict(V005_KEY) == V005_KEY_TABLE
    for name in ("NB201/cifar100", "NB201/ImageNet16-120", "NAS-HPO-Bench-II-Plus/cifar10"):
        assert name not in V005_KEY


def _trace9(space, seed):
    """Ślad zależny od przestrzeni (przesunięcie 10⁴ · indeks): pomylenie przestrzeni albo kluczy zmienia cele."""
    off = 10_000.0 * sorted(V005_KEY_TABLE).index(space)
    return [off + float((seed - 61) ** 2) + i / 1000 for i in range(350)]


def _record9(space, seed, budget=350):
    vals = _trace9(space, seed)[:budget]
    return {"method": CANONICAL, "search_space": V005_KEY_TABLE[space], "budget": budget, "seed": seed,
            "history": [{"genotype": [i % 5, seed % 7], "objectives": [v, 0.0]} for i, v in enumerate(vals)]}


def test_W_D14_targets_from_v005_all_nine_spaces(tmp_path):
    """W-D14 (§13.10: rekordy po `search_space == V005_KEY[space]`; §13.11: pełna tabela; Q1-64 (ii): `indicator`
    dostaje nazwę instancji v006): rekordy syntetyczne dla 9 kluczy v005 (b = 350 i komórki 50 / 100 / 200) → cele =
    `targets_from_traces` na śladach atrapy, jeden klucz wskaźnika wg R6-B (HV dla JAHS, IGD+ dla reszty); wynik
    i `cell_check` kluczowane nazwami instancji v006; komórki prefiksowe → `cell_check` True."""
    from p3net.v006.measure_base import targets_from_traces, targets_from_v005
    recs = [_record9(sp, s, b) for sp in V005_KEY_TABLE for s in SEEDS for b in (350,) + CELL_BUDGETS]
    _write(tmp_path, recs)
    spaces = sorted(V005_KEY_TABLE)
    out = targets_from_v005(tmp_path, spaces, indicator=_indicator)
    traces = {sp: {s: {KEY9[sp]: _trace9(sp, s)} for s in SEEDS} for sp in spaces}
    assert out["targets"] == targets_from_traces(traces)
    assert set(out["targets"]) == set(spaces)
    for sp in spaces:
        assert all(set(v) == {KEY9[sp]} for v in out["targets"][sp].values()), sp
        assert out["cell_check"][sp] == {50: True, 100: True, 200: True}, sp
