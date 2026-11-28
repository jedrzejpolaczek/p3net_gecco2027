# v006 — publiczne interfejsy dla testów poziomu 1 (G3)

Status: **ZATWIERDZONY, wersja 2** (2026-11-26, autor projektu; §10 z odpowiedzi na pytania autorów testów). Wersja 1 ZATWIERDZONA 2026-11-26. Sygnatury zamrożone: zmiana = nowa wersja tego
dokumentu i ponowne zatwierdzenie (zmiany z odpowiedzi na pytania autorów testów → sekcja „Wersja 2”).
~~Status: **PROJEKT** (2026-11-26, Claude) — do zatwierdzenia przez autora.~~ Wzór: `notes/archive/v005/plans/v005-interfaces.md`.

Po co: autor testów (niezależna sesja) widzi **karty + ten dokument, bez implementacji** (`CLAUDE.md` §4). Każda
własność W z kart v006 musi mieć publiczną, testowalną funkcję lub klasę o ustalonej sygnaturze.

Karty (źródło własności): `../v006-sources/elympus-domain-graph.md` (W-G1–W-G22), `../v006-sources/p3net-gate-quantile.md`
(W-Q1–W-Q12), `../v006-sources/nashpobench2plus.md` (W-N1–W-N12), `../v006-sources/domain-graph-pairs.md` (W-P1–W-P11).
Decyzje: `../g1/v006-g1-decisions.md`, `../g2/v006-g2-decisions.md` (przy sprzeczności obowiązuje karta).

## 0. Konwencje i części wspólne (istnieją — bez zmian)

- Python 3.13, pakiet `p3net` (`implementation/lib/src/p3net`); nowy kod w **`p3net.v006.*`**. Kod v005 jest zamrożony
  (AST = `c674c91e`, R2-D17): v006 go importuje, nie modyfikuje.
- Cele minimalizowane: `Objectives = tuple[float, float]`. Losowość: `rng: random.Random` (lub
  `numpy.random.Generator`, gdzie wymaga tego biblioteka); żaden moduł nie używa globalnego stanu losowego.
- Istniejące i używane bez zmian: `p3net.harness.runner` (`Observation`, `RunState`, `Method`, `Runner`),
  `p3net.problem.genotype` (`Genotype` z polem `values`, `CategoricalDomain`, `SearchSpace`), `p3net.problem.objectives`,
  `p3net.v005.common` (`is_valid`, `cardinalities`, `EvalCache`, `Budget`, `ElitistArchive`, `online_minmax`),
  `p3net.v005.p3.mixing.mogomea_accept`, `p3net.v005.bartnik.AlphaSchedule`, `p3net.v005.elympus` (`ELyMPuS`,
  `OneOverX`, `vig_known`, `P3ELyMPuS`), `p3net.v005.baselines.mo_ls.MOLS`, `p3net.v005.methods.P3NetGate`,
  `p3net.v005.surrogates.pairwise.PairwiseSurrogate`. Sygnatury i zdarzenia obserwatora — jak w
  `v005-interfaces.md` §0–§7 (Q-02: `observer(event: str, payload: dict)`, synchronicznie po rozstrzygnięciu kroku).
- Metody v006: `__init__(space, budget: int, rng, *, observer=None, **params)`, `.config() -> dict` (z kluczem `seed`).

## 1. Graf zależności: baza, filtr B, selekcja q (karta grafu D-G1–D-G10; W-G5–W-G12, W-G18)

```python
# p3net.v006.graph
Pair = tuple[int, int]                                   # (i, j), i < j, indeksy współrzędnych genotypu

@dataclass(frozen=True)
class DomainGraph:                                        # D-G1: tylko krawędzie ("zależna"); reszta = "nieznana"
    edges_f1: frozenset[Pair]
    edges_f2: frozenset[Pair]
    definition_edges: frozenset[Pair] = frozenset()      # D-N5 / R3-N6 (II-Plus: momentum–optymalizator)
    def edges(self, objective: int) -> frozenset[Pair]   # krawędzie bazy ∪ definition_edges dla celu 0 (f1) / 1 (f2)
    def is_empty(self) -> bool                            # brak krawędzi bazy i definicji dla obu celów
EMPTY_GRAPH: DomainGraph

def pair_strength(f: Callable[[Genotype], float], space, i: int, j: int, contexts: Sequence[Genotype], *,
                  c: float | None = None, sigma: float = 0.0) -> float
    # D-G3: D_rank = odsetek przypadków (para wartości u, w zmiennej i; para wartości b, b' zmiennej j; kontekst),
    # w których zmienia się kolejność u vs w; max symetryczne (i↔j), średnia po parach wartości. Komórki niepoprawne
    # pomijane (G0-6). c=None → bez filtra; c, sigma → filtr B (D-G4): zmiana liczy się tylko przy |Δ| > c·2σ.
def filter_b_counts(delta: float, c: float, sigma: float) -> bool         # W-G5: True ⇔ |Δ| > c·2σ; sigma = 0 → |Δ| > 0
def calibrate_c(noise_pairs: Sequence[tuple[float, ...]], grid: Sequence[float], alpha: float = 0.05) -> float
    # W-G7: najmniejsze c z siatki, przy którym odsetek par z D > 0 na samym szumie ≤ alpha
def noise_level(f_seed_a, f_seed_b, space, i, j, contexts) -> float       # N (D-G3, opis szumu; W-G9)
def top_k_edges(strength: Mapping[Pair, float], q: int) -> frozenset[Pair]
    # D-G5: tylko pary z D > 0 (P⁺); k = 0 dla q = 0, k = max(ceil(q·|P⁺|/100), min(3, |P⁺|)); remis na progu → wszystkie z D ≥ D_progu
def combine_sources(strengths: Sequence[Mapping[Pair, float]]) -> dict[Pair, float]   # D-G6: średnia D ze źródeł
Q_GRID: tuple[int, ...] = (0, 5, 10, 20, 30, 50, 75, 100)                 # D-G7
def select_q(score: Callable[[int], float], grid: Sequence[int] = (5, 10, 20, 30, 50, 75)) -> int   # D-G7: min score; remis → mniejsze q
def transfer_q(scores_by_q: Mapping[int, float]) -> int                  # D-G9: max plateau (reguła z G1-O11)
def random_graph(n_vars: int, density_f1: float, density_f2: float, rng) -> DomainGraph          # W-G12
def perturbed_graph(g: DomainGraph, swap_fraction: float, n_vars: int, rng) -> DomainGraph       # W-G11: zamiany krawędź ↔ para nieznana, gęstość stała
def arm_rng(seed: int) -> random.Random                                  # W-G11, W-G12: strumień seed + 10**6
```

Uwagi do testów: `pair_strength`, `top_k_edges`, `calibrate_c` — czyste funkcje (testowalne na pułapkach
`p3net.problem.synthetic_kary` i funkcjach ręcznych). Liczba zamian w `perturbed_graph` wg R2-D12 (zaokrąglenie
w karcie / rejestrze).

## 2. V0 i KG w eLyMPuS (karta grafu D-G11 i „—” w §4; W-G1–W-G4, W-G13, W-G14, W-G21, W-G22)

```python
# p3net.v006.elympus
class P3ELyMPuSV6(Method):
    def __init__(self, space, budget: int, rng, *, graph: DomainGraph | None = None,
                 value_order: Literal["full", "v005"] = "full", shadow: Literal["off", "all", "first100"] = "off",
                 observer=None): ...
    # graph=None ≡ EMPTY_GRAPH → ramię V0; value_order="v005" → ramię V0-v005-order (R2-D8);
    # V0 = eLyMPuS v005 + pomijanie komórek niepoprawnych (G0-6) + pełny porządek wartości (G1-V12) + leniwa dominacja (G1-V10, R2-D7)
    elympus: tuple[ELyMPuS, ELyMPuS]          # po jednym na cel (jak v005 Q-17)
    pyramid: "Pyramid"                         # Pyramid.known = vig_known(self.elympus) ∪ krawędzie grafu (W-G2)
    mechanism_log: list[dict]                  # W-G21 (schemat niżej)
    def empty_vig_rule_active(self, call_no: int) -> bool
        # W-G4: reguła „VIG pusty” wyłączona od 3. wywołania 1/x tylko przy niepustym grafie
```

Zdarzenia obserwatora (oprócz v005 Q-02): `evaluation` po każdej prawdziwej ewaluacji z ładunkiem
`{"genotype", "objectives", "source": "fihc"|"rll"|"mixing", "call_no", "verified": bool}`; `oneoverx_call` z
`{"call_no", "verify": bool, "vig_empty": bool, "empty_rule_active": bool}`; `lazy_skip` (pominięcie f1);
`shadow_check` (pomiar cieniowy, poza budżetem i cache: `{"genotype", "answer_from_memory", "true_answer"}`).
`mechanism_log` = te same zdarzenia w kolejności; na końcu runu wpis `{"event": "final_vig", "vig_f1", "vig_f2"}`
(G1-O8) i licznik duplikatów funkcjonalnych (II-Plus, R2-D14).

Gwarancje do testów: W-G1 (graph=EMPTY ⇒ historia = V0 przy tym samym seedzie), W-G3 (harmonogram 1/x, RLL,
CheckCircuits identyczne poza regułą „VIG pusty”), W-G14 (historia z `shadow` = bez), W-G22 (ramiona różnią się tylko
`graph` / `value_order`).

## 3. Konfiguracje ramion i strażniki (karta grafu §2; W-G10, W-G12, W-G18–W-G20, W-G22)

```python
# p3net.v006.arms
ARMS: tuple[str, ...] = ("V0", "V0-v005-order", "KG", "KG-random", "weak", "bad", "oracle-KG", "MO-LS")
def arm_config(arm: str, space_name: str, *, q_star: int | None, q_r_star: int | None, seed: int,
               base_strengths: Mapping[Pair, float] | None) -> dict
    # zwraca słownik konfiguracji (klucze: "arm", "method", "graph", "value_order", "seed", "space", "budget", ...)
    # W-G22: dla ramion z grafem różni się od arm_config("V0", ...) tylko kluczem "graph"; V0-v005-order tylko "value_order"
    # W-G18: na II-Plus "graph" zawiera krawędź momentum–optymalizator w KG, KG-random, oracle-KG; nie w V0
    # W-G19: "MO-LS" → konfiguracja v005 MOLS bajtowo poza seed, space, budget
    # W-G12: KG-random przy q_r_star == q_star → ta sama konfiguracja co KG (liczone raz, R2-D20)
def build_method(config: dict, space, rng) -> Method
def guard_no_nkg(config: dict) -> None                  # W-G20: ValueError dla ramienia NKG (dowolna pisownia "NKG*")
```

## 4. Bramka kwantylowa (karta `p3net-gate-quantile.md` D-Q1–D-Q10; W-Q1–W-Q12)

```python
# p3net.v006.gate
def quantile_threshold(log_predictions: Sequence[float], alpha: float) -> float
    # W-Q4: numpy.quantile(log_predictions, 1 - alpha, method="linear")
def gate_passes(candidate_log_pred: tuple[float, float], history_log_preds: Sequence[tuple[float, float]],
                alpha: float) -> bool
    # W-Q1–W-Q3: przechodzi ⇔ dla obu celów candidate < quantile_threshold(historia tego celu, alpha) (ściśle)
class P3NetQuantileGate(Method):
    def __init__(self, space, budget: int, rng, *, observer=None): ...
    surrogate: PairwiseSurrogate              # jak P3NetGate v005 (runda 10): fit(history, clusters), predict_chain(anchor, chain)
    alpha: float                              # bieżące α (W-Q8)
    stop_reason: str | None                   # "budget" | "exploration_collapse" (W-Q10)
```

Zdarzenia: `cluster_step` (v005 runda 10) rozszerzone o `alpha`, `thresholds` (po jednym na cel), `candidate_log_pred`,
`reference_log_preds` (predykcje dla całej H_t względem tej samej kotwicy — W-Q5), `gate_passed: bool`,
`real_evaluation: bool` (W-Q6, W-Q7); `surrogate_fit` przy każdym przeuczeniu (W-Q9); `iteration` z
`archive_changed` (W-Q8); `stop` z `reason` (W-Q10). Podmiana `surrogate.fit` / `surrogate.predict_chain` na instancji
po konstrukcji dozwolona w testach (jak v005 runda 10); W-Q12: predykcja (−1e9, −1e9) → bramka przyjmuje wszystko.

## 5. Adapter NAS-HPO-Bench-II-Plus (karta `nashpobench2plus.md` D-N1–D-N9; W-N1–W-N12)

```python
# p3net.v006.benchmarks.nhb2plus
VARIABLES: tuple[str, ...]                 # 12 nazw współrzędnych genotypu, w tym 8 nazw jak w NHB-II v005 (W-N2)
DOMAINS: dict[str, tuple]                  # dokładnie wartości z D-N1 (W-N1)
CELL_OPERATIONS: tuple[str, ...]           # cyfra kodu komórki → operacja (W-N10)
NHB2_SHARED_PAIRS: frozenset[tuple[str, str]]   # 28 par wspólnych z NHB-II (W-N2, W-P4)
class NHB2PlusSubstrate:                   # interfejs jak Substrate v005 (experiments/substrates/base.py)
    def __init__(self, *, bridge: bool = True): ...
    def space(self) -> SearchSpace
    def objectives(self, g: Genotype) -> Objectives          # (f1, f2) wg D-N2, D-N3; wartość spoza DOMAINS → ValueError bez wywołania surogatu (W-N1)
    def surrogate_input(self, g: Genotype) -> dict           # klucz przekazywany do API (W-N5, W-N6; momentum przy Adamie wg D-N4)
    def manifest(self) -> dict                               # {"api_commit", "model_sha256": {...}} (W-N12)
    def f1_split(self) -> Literal["valid"]
def verify_pinning(manifest: dict, expected: dict) -> None   # W-N12: ValueError przy innym hashu
def check_objective_ranges(substrate, genotypes) -> bool      # W-N8: tylko pass/fail, bez zwracania wartości
HV_BOUNDS_FILE: str; HV_BOUNDS_SHA256: str                    # W-N11: granice HV z hashem
class BridgeError(RuntimeError): ...                          # W-N9: awaria mostu = wyjątek, nie wartość domyślna
```

Uwaga (wyciek): testy W-N10 i W-N8 nie odczytują wartości celów II-Plus (instancja docelowa, G1-T6). W-N3–W-N7 wolno
sprawdzać pojedynczymi zapytaniami do **prawdziwego** surogatu jako test mechanizmu adaptera (decyzja autora
2026-11-26); test nie zbiera rozkładu wyników, nie zapisuje wartości celów w raportach, plikach ani komunikatach
(asercje porównują wartości w pamięci; komunikat błędu bez liczb).

## 6. Tabela par (karta `domain-graph-pairs.md`; W-P1–W-P7)

```python
# p3net.v006.pairs
def pair_rows(space_name: str) -> list[dict]
    # W-P1–W-P4: wiersze (przestrzeń, zbiór, para, cel) w porządku: pary (i, j), i < j wg współrzędnych genotypu, f1 przed f2;
    # kolumna "definition_edge" (II-Plus: momentum–optymalizator); "shared_with_nhb2" dla 28 par; nie otwiera tablic ani surogatów
def mark_target_rows(rows: list[dict], target: tuple[str, str]) -> list[dict]     # W-P5: puste kolumny pomiaru dla instancji docelowej
def literature_assessment(D: float | None, N: float | None, lit_state: str) -> str
    # W-P6 (G2-D8): "zależna*" i D > N → "zgodne", D ≤ N → "sprzeczne"; "niezależna" i D ≤ N → "zgodne", D > N → "sprzeczne";
    # brak źródła / brak D → "brak źródła"
def cohen_kappa(codes_a: Sequence[str], codes_b: Sequence[str]) -> float        # W-P7 (przed dyskusją)

@dataclass(frozen=True)
class Claim:                               # jedno twierdzenie z pracy (ekstrakcja, protokół §5)
    paper: str; pair: tuple[str, str]; objective: Literal["f1", "f2"]
    type: Literal["measurement", "analytic_rule", "both"]
    state: Literal["dependent", "dependent_nonlinear", "independent", "unclear"]
    r6: bool = False; llm_only: bool = False
def claim_rule_state(c: Claim) -> str | None
    # W-P11: measurement/both + dependent* → "zależna (nieliniowo)"; analytic_rule + dependent* → "zależna";
    # independent → "niezależna"; unclear → None
def aggregate_literature(claims: Sequence[Claim]) -> dict
    # W-P8–W-P11: {"state", "n_dependent", "n_independent", "flag", "papers", "r6_papers", "llm_papers", "state_without_llm"};
    # głosy po pracach; remis → "brak źródła"; R-6 pominięte w stanie; flaga "źródła sprzeczne (k z n)"
```

## 7. Miary i analiza (karta grafu D-G12–D-G16; W-G13, W-G15–W-G17)

```python
# p3net.v006.measures
HORIZON: int = 350; MISSING: int = 351
def budget_to_target(indicator_trace: Sequence[float], target: float, *, higher_is_better: bool) -> int
    # W-G13: pierwsza ewaluacja (1-based), przy której wskaźnik osiąga cel; brak → MISSING
def main_measure(traces: Mapping[str, Sequence[float]], targets: Mapping[int, float]) -> float
    # D-G12: średnia budżetów do celu dla celów @100/@200/@350 (HV ≥ cel albo IGD+ ≤ cel)
def prefix_values(trace: Sequence[float], budgets=(50, 75, 100)) -> dict[int, float]   # W-G13: zgodne z A8-I

# p3net.v006.analysis
def h2_mode(h1_rejected: bool, h1_direction_kg_better: bool) -> Literal["confirmatory", "descriptive"]   # W-G15
def interpretation_sentence(h1_verdict: str, h2_verdict: str | None, ex4_class: str) -> str   # W-G16: wyłącznie z tych trzech wejść (tabela §9)
def filter_validation(edges_with_b, edges_without_b, reference) -> dict    # D-G15: {"jaccard", "false", "missing"} per cel, bez p-value (W-G17)
def leave_one_source_out(edges_by_source) -> dict                          # D-G16: bez p-value (W-G17)
SOURCE_ONLY_GUARD: Callable[[str], None]                                    # W-G17: ValueError dla nazwy instancji docelowej
```

## 8. Logi i miary obiecane w kartach (Z-4)

Każda miara z kart musi być w rekordzie runu od pierwszego runu: log mechanizmu (§2), zdarzenia bramki (§4), manifest
II-Plus (§5), konfiguracja ramienia (§3, `config()`), `stop_reason`. Rekord runu v006: pola v005 + `arm`, `graph_hash`,
`mechanism_log`, `shadow` (jeśli włączony).

## 9. Rozstrzygnięte 2026-11-26 (decyzje autora)

1. G2-D14 → własności W-P8–W-P11 dopisane do karty tabeli par; funkcje `claim_rule_state`, `aggregate_literature` (§6).
   Razem 57 własności.
2. W-N3–W-N7: pojedyncze zapytania do prawdziwego surogatu II-Plus jako test mechanizmu, bez zapisu wartości (§5).
3. Dwie sesje autora testów: **sesja 1** — karta grafu (W-G1–W-G22; moduły §1–§3, §7, §8); **sesja 2** — bramka,
   adapter II-Plus, tabela par (W-Q1–W-Q12, W-N1–W-N12, W-P1–W-P11; moduły §4–§6).

## 10. Wersja 2 — zmiany z odpowiedzi na pytania autorów testów (2026-11-26; `v006-test-answers.md`)

Przy sprzeczności z §1–§8 obowiązuje ta sekcja. Doprecyzowania merytoryczne: karta grafu §14 (D-G11a, D-G4a, D-G12a),
karta tabeli par W-P8 (dopisek), karta N-1 §6 p. 3.

**Ramiona, graf, miary (sesja 1)**
- I-S1: `p3net.v006.arms.SPACES = ("NB201", "JAHS-Bench-201", "FCNet", "NAS-HPO-Bench-II", "NAS-HPO-Bench-II-Plus")`;
  `arm_config(arm, space_name, *, dataset: str, q_star, q_r_star, seed, base_strengths)`.
- I-S2: `base_strengths: Mapping[int, Mapping[Pair, float]] | None` (klucze 0 = f1, 1 = f2).
- I-S3: `random_graph(n_vars: int, k_f1: int, k_f2: int, rng) -> DomainGraph` (liczby krawędzi, nie gęstości).
- I-S4: `main_measure(traces: Mapping[str, Sequence[float]], targets: Mapping[int, Mapping[str, float]]) -> float`;
  `traces` klucze `"hv"` i opcjonalnie `"igd+"`; cel osiągnięty przy HV ≥ cel_HV albo IGD+ ≤ cel_IGD+ (D-G12a);
  `budget_to_target_any(traces, target_by_indicator) -> int` (W-G13a).
- I-S5: `interpretation_sentence(h1_verdict, h2_verdict, ex4_class) -> tuple[str, str]` (klucz wiersza §9, tekst PL);
  słownik werdyktów wg `v006-test-answers.md` Q1-10; niespójne wejście → `ValueError`.
- I-S6: formaty `filter_validation` / `leave_one_source_out` wg Q1-11.
- I-S7: nazwy instancji `"<przestrzeń>/<zbiór>"` (Q1-12); `SOURCE_ONLY_GUARD` odrzuca instancje docelowe i `"NB201/cifar10"`.
- I-S8: `P3ELyMPuSV6(..., shadow_objective: Callable[[Genotype], Objectives] | None = None)`; `build_method(config,
  space, rng, *, shadow_objective=None)`; `config()["shadow"]`.
- I-S9: `transfer_q(q_sel: int, p_plus: Mapping[tuple[str, int], int], grid: Sequence[int] = (5, 10, 20, 30, 50, 75))
  -> int | None` (A3).
- I-S10: `p3net.v006.arms.graph_hash(g: DomainGraph | None) -> str` (SHA-256 kanonicznej postaci);
  `run_record(config: dict, method, state: RunState) -> dict`; `p3net.v006.analysis.h2_report(...) -> dict` (bez
  p-value w trybie opisowym).
- I-S11: `calibration_plan() -> list[dict]` (`calibrate_on`, `validate_on`, `seeds`); `selection_config(fold, q,
  which: Literal["q_star", "q_r_star"]) -> dict` (`arm`, `budget`, `seeds`, `sources`).
- I-S12: `nhb2plus.VARIABLES` zawiera `"optimizer"`, `"momentum"`; `nhb2plus.DEFINITION_PAIR: tuple[int, int]`.
- I-S13: wpis `final_vig` ma `"functional_duplicates": int | None`.
- `calibrate_c(...) -> float | None` (None = brak c, D-G4a).

**Bramka (sesja 2)**
- I-G1: `P3NetQuantileGate.predict_history(anchor: Observation, history: Sequence[Genotype]) -> list[tuple[float,
  float]]` (domyślnie `predict_chain(anchor, [h])` dla każdego h), podmienialne na instancji. Zdanie §4 o (−1e9, −1e9)
  zastąpione: W-Q12 = historia +∞, kandydat −∞.
- I-G2: `cluster_step` także dla kroku bez zmiany / z niepoprawnym kandydatem (`gate_passed=None`,
  `real_evaluation=False`, `thresholds=None`, `reference_log_preds=None`).
- I-G3: `iteration` emitowane po każdej iteracji (α po aktualizacji); zatrzymanie wyłącznie: budżet albo
  `"exploration_collapse"`.

**II-Plus (sesja 2)**
- I-N1: `nhb2plus.iiplus_python() -> str`.
- I-N2: `NHB2PlusSubstrate.bridge_pid() -> int | None` (most startuje w `__init__`), `close() -> None`.
- I-N3: `nhb2plus.load_hv_bounds() -> dict` (`{"f1": (lo, hi), "f2": (lo, hi), "ref_point": (1.1, 1.1)}`, sha256).
- Genotyp II-Plus: indeksy 0…k−1; `DOMAINS` krawędzie = nazwy z `CELL_OPERATIONS`; współrzędna-krawędź k ↔ `cellcode_k`.

**Tabela par (sesja 2)**
- I-P1: `aggregate_literature` zwraca dodatkowo `"flag_papers"`; reguły głosowania wg Q2-18 (praca: większość
  własnych twierdzeń, remis → nie głosuje).
- `mark_target_rows`: kolumny `"D"`, `"N"`, `"edge_in_base"` → `None`, zwraca kopię. `cohen_kappa`: różne długości
  → `ValueError`; p_e = 1 → 1.0 przy pełnej zgodności, inaczej `ValueError`.

**Runda 2 (2026-11-26; `v006-test-answers.md` „Runda 2”)**
- I-S1: `dataset` = sam zbiór; `config["space"]`, `config["dataset"]` osobno.
- I-S8: `arm_config` ustawia `config["shadow"]` wg przestrzeni (JAHS → `"first100"`, inne → `"all"`, MO-LS → `"off"`).
- I-S10: `run_record` w `p3net.v006.arms`; MO-LS: `mechanism_log = None`, `graph_hash = graph_hash(EMPTY_GRAPH)`;
  `h2_report(h1_rejected: bool, h1_direction_kg_better: bool, contrast: dict) -> dict`.
- I-S11: `calibration_plan` w `p3net.v006.graph`; `selection_config(fold: tuple[str, str], q, which)` w
  `p3net.v006.arms`, `fold = (T, S)`.
- I-S5: niespójne także V0 szybszy z h2 ≠ None, KG szybszy z h2 = None, wartości spoza słownika.
- `calibrate_c`: brak c → WARNING w loggerze `p3net.v006`.
- I-G2: `real_evaluation = False` dla kandydata odczytanego z H_t; I-G3: `iteration` także po iteracji przerwanej
  budżetem.
- I-N3: `load_hv_bounds()` czyta stałe modułu w chwili wywołania.
- I-P1: flaga „k z n”: n = prace głosujące, k = mniejszość (remis: n/2); `flag_papers` = mniejszość (remis: wszystkie
  głosujące); typ pracy „zależna”: pomiarowa, gdy twierdzeń pomiarowych ≥ analitycznych.
- I-S7: `SOURCE_ONLY_GUARD: Callable[[str, str], None]` — `(name, target)`; odrzuca `target` i `"NB201/cifar10"` (Q1-32, decyzja autora).
- W-G7: rozłączne jednostki (zbiór, seed) (Q1-29, decyzja autora).

**Runda 3 (2026-11-26)**
- I-S7: `SOURCE_ONLY_GUARD(name, target)` odrzuca `target`, `"NB201/cifar10"`, `"NAS-HPO-Bench-II/cifar10"`,
  `"NAS-HPO-Bench-II-Plus/cifar10"` i nazwy spoza listy instancji; źródło NHB = `"G1-15/cifar100"`. Zbiory JAHS:
  `cifar10`, `colorectal`, `fashion`; FCNet: `protein`, `slice`, `naval`, `parkinsons`.
- `leave_one_source_out(edges_by_source, target: str) -> dict`.
- `h2_report`: `contrast` z kluczami `"delta"`, `"raw_diff"`, `"iqr_kg"`, `"iqr_random"`, `"n_runs"`, `"n_ok"`,
  `"p_value"`; opisowo bez `"p_value"`; wynik z `"mode"`.
- I-P1: typ pracy „zależna” tylko z jej twierdzeń „zależna”.
