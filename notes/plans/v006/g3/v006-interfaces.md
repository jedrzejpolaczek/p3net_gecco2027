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
    # ~~W-G12: KG-random przy q_r_star == q_star → ta sama konfiguracja co KG (liczone raz, R2-D20)~~
    # → R2-D20a (2026-11-28): KG-random zawsze losuje k(q_r_star) krawędzi, także przy q_r_star == q_star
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

## 11. G4b — adaptery źródeł NB201, tablice energii, konfiguracja przebiegu (ZATWIERDZONY 2026-11-26, autor projektu)

Zakres z planu G4 (`v006-plan.md:33`, decyzja autora 2026-11-26: G4b). Testy poziomu 1 pisze autor testów (sesja 3),
potem implementacja. Fakty pod sygnaturami:

- `nats_bench` (`.venv/.../nats_bench/api_utils.py:876-880, 909-915`) [SPR]: `get_metrics(..., is_random=<int>)` zwraca
  wynik konkretnego seeda, a dla seeda spoza listy rzuca `ValueError`; `is_random=False` uśrednia po seedach.
- Dla `cifar100` i `ImageNet16-120` nazwa zbioru w API jest bez sufiksu `-valid`, a walidacja = zbiór `x-valid`
  (`api_utils.py:867-872`; `api_topology.py:311-317`) [SPR]. Adapter v005 buduje nazwę `f"{dataset}-valid"`
  (`substrates/nas_bench_201.py:127`) [SPR], więc **nie obsługuje tych zbiorów** — potrzebny nowy adapter.
- `api_topology.py:311-317` [SPR]: brak `x-valid` daje po cichu `valid_info = None` → adapter v006 musi to odrzucić.
- HW-NAS-Bench (`HW-NAS-Bench-v1_0.pickle`, `["nasbench201"]`) ma klucze `cifar10`, `cifar100`, `ImageNet16-120`, każdy z
  `edgegpu_energy` i 15 625 konfiguracjami; `num_classes` 10 / 100 / 120 [SPR: odczyt kluczy i metadanych, bez wartości
  2026-11-26]. Artykuł: „three datasets (i.e., CIFAR-10, CIFAR-100 …, and ImageNet16-120 …)” (Li i in. 2021, s. 4,
  `notes/articles/NAS/hardware cost/…`) [SPR].
- Budowniczy v005 `build_energy_table_hwnasbench(..., dataset=...)` (`p3net/v005/benchmarks.py:100-147`) [SPR] wpisuje do
  metadanych stałe `"input_resolution": 32` i jeden `DEFAULT_TABLE`; dla ImageNet16-120 rozdzielczość to 16
  ~~[MÓJ WNIOSEK z nazwy zbioru; NIESPRAWDZONE w pickle — pole `config` nie było czytane]~~ → sprawdzone 2026-11-26: config nie ma pola rozdzielczości (§11.4). v006 go nie zmienia (R2-D17),
  tylko woła z własną ścieżką i własnymi metadanymi.

### 11.1 `p3net.v006.benchmarks.nb201_source`

```python
SOURCE_DATASETS = ("cifar100", "ImageNet16-120")          # G1-O6; "cifar10", "cifar10-valid" → ValueError
SOURCE_SEEDS = (777, 888)                                  # G1-O6, G2-D12 D1; inne → ValueError
EPOCHS = 200                                               # G1-O6 (wersje 12-epokowe odrzucone)

def energy_table_path(dataset: str) -> Path               # results/benchmark_tables/nb201_energy_<dataset>.json
def build_source_energy_table(dataset: str, pickle_path=HWNASBENCH_FILE) -> dict
    # woła v005 build_energy_table_hwnasbench(dataset=...), out = energy_table_path(dataset);
    # metadane nadpisane: "dataset", "input_resolution" z config pickla (→ §11.4 I-B3: None), "decision": "G1-O6"
class NB201SourceSubstrate:                               # interfejs Substrate jak v005 NASBench201Substrate
    def __init__(self, dataset: str, *, seed: int | None = None, data_dir=DEFAULT_DATA_DIR, energy_table=None)
        # seed=None → średnia po seedach (is_random=False) — tylko dla runów selekcji;
        # seed ∈ SOURCE_SEEDS → wynik tego seeda (is_random=seed) — dla pomiaru D (777) i N (777 vs 888)
    def query(self, genotype) -> tuple[float, float]       # (100 − valid-accuracy przy x-valid, edgegpu_energy zbioru)
    def instance_name(self) -> str                         # "NB201/<dataset>" (I-S7)
```

| ID | Własność | Źródło |
|---|---|---|
| W-B1 | Tylko `cifar100`, `ImageNet16-120`; `cifar10` i `cifar10-valid` → `ValueError` przed jakimkolwiek odczytem danych | G1-O6, rejestr „Wykluczone wszędzie” |
| W-B2 | f1 = 100 − `valid-accuracy` ze zbioru `x-valid` po 200 epokach; brak `x-valid` (None) → wyjątek, nigdy wartość domyślna | G1-O6; `api_topology.py:311-317` |
| W-B3 | `seed=s` zwraca wynik seeda s (`is_random=s`); seed spoza `SOURCE_SEEDS` → `ValueError`; `seed=None` = średnia | G1-O6, G1-V6 (v), G2-D12 D1 |
| W-B4 | f2 = `edgegpu_energy` **tego samego zbioru** z tablicy `energy_table_path(dataset)`; metadane tablicy mają `dataset` zgodny z adapterem, inaczej `ValueError` | G1-O6 (Li i in. §3) |
| W-B5 | Tablica: 15 625 wpisów, 0 niezgodności indeksów z NATS, sha256 pickla = `HWNASBENCH_SHA256` v005 | v005 BM-2 |
| W-B6 | Determinizm: dwa zapytania o ten sam genotyp i seed dają te same wartości; brak globalnego `random` (`is_random=True` nigdy) | `substrates/nas_bench_201.py:117-125` |
| W-B7 | Adapter nie importuje ani nie otwiera danych instancji docelowej (`cifar10-valid`) — test na atrapie API rejestrującej wywołania | G1-T6 |

### 11.2 Ramiona v006 w potoku (`implementation/experiments/methods/v006_adapter.py`, `configs/methods/v006_*.yaml`, `configs/search_spaces/*_v006.yaml`)

```python
def build_v006_method(method_config: dict, space, budget: int, rng, *, instance: str, base_graph_file: Path | None)
    # most z potoku do p3net.v006.arms.build_method; graf czytany z pliku bazy (manifest z hashem, §8 graph_hash)
```

| ID | Własność | Źródło |
|---|---|---|
| W-C1 | Konfiguracja metody v006 → `arm_config` (§3) bez utraty pól; `graph_hash` w rekordzie = hash grafu z pliku bazy | §3, §8 |
| W-C2 | Plik bazy z innego foldu / innej instancji docelowej → odmowa (`ValueError`) | G1-T6, D-G10 |
| W-C3 | MO-LS przez adapter v005 bez zmian, seedy 122–181 | G2-D1 |

### 11.3 `configs/pipeline/v006.yaml` — tor G, runy główne

Klucze jak `v005.yaml` (`name`, `search_spaces`, `budgets`, `method_groups`, `parallel`, `stages`); konsument
`scripts/run_pipeline.py` (istniejący, bez zmian).

| ID | Własność (sprawdzana parserem YAML, bez uruchamiania) | Źródło |
|---|---|---|
| W-C4 | `search_spaces` = 10 instancji docelowych: NB201 cifar10-valid, JAHS ×3, FCNet ×4, NAS-HPO-Bench-II, II-Plus; żadnej instancji źródłowej | karta grafu §2, G1-10 |
| W-C5 | `budgets: [350]`; seedy testowe 122–181 (60) | G1-V3, G1-V11 |
| W-C6 | Macierz ramię × przestrzeń = karta §2: V0, KG, KG-losowy, oracle KG, MO-LS na 10; V0-v005-order, słaba, zła na 9 (bez II-Plus); runy główne = 4 620 [MÓJ RACHUNEK: (4×10 + 3×9) × 60 + 10 × 60] | karta grafu §2, Q1-22 |
| W-C7 | `stages` zaczyna się od `checks` z testami poziomu 1 v006 i testem AST v005 (W-C8) | v005-verification-protocol §5 |
| W-C8 | AST modułów `p3net/v005/` bez docstringów = AST z commitu `c674c91e`; różnica → błąd | R2-D17 |

**Q-G4b-1 — decyzja autora 2026-11-26: osobne pliki.** ~~[otwarte]~~ Czy `v006.yaml` obejmuje także (a) runy selekcji q\* i krzywe P4 na źródłach (EX1–EX6, seedy
deweloperskie, b = 100) oraz (b) baseline'y N-5 / Q-3 na II-Plus (seedy 62–91, osobny run root) — czy są to osobne pliki
`v006-selection.yaml` i `v006-nhb2plus-baselines.yaml`. Rekomendacja: osobne pliki — inny etap (G6a vs G7), inne seedy
i inny run root; jeden plik = jeden plan = jeden run root (`v005.yaml:9`).

**Q-G4b-2 — decyzja autora 2026-11-26: osobny moduł `p3net.v006.oracle`, pomiar ~~po G6b~~ → na instancjach docelowych po G6b; moduł przed EX5, na instancjach nie-docelowych przed G6b (R5-B, 2026-11-28).** ~~[otwarte]~~ Ramię oracle KG (G1-O10, karta §2) wymaga pomiaru D tą samą procedurą **na instancji
docelowej** (NB201 `cifar10-valid` per seed, JAHS, FCNet, II-Plus 28 par). §11.1 celowo tego nie robi (W-B1, W-B7).
Rekomendacja: osobny moduł `p3net.v006.oracle` z jawną flagą w nazwie i w rekordzie (`"oracle": true`), wyłączony
z W ochrony przed wyciekiem tylko w tym module; pomiar oracle dopiero po zamrożeniu prerejestracji (G6b), bo to
nowe spojrzenie na instancję docelową (`CLAUDE.md` §3). Alternatywa: flaga `oracle=True` w `NB201SourceSubstrate` —
prostsze, ale strażnik i adapter źródeł przestają być jednoznaczne.

**Zakres rundy testów G4b (sesja 3):** W-B1–W-B7, W-C1–W-C8. Poza rundą (osobne punkty §11 przed etapem, który ich
używa): `v006-selection.yaml` (przed G6a), `v006-nhb2plus-baselines.yaml` i `p3net.v006.oracle` (przed G6b / G7).

### 11.4 Runda G4-1 (2026-11-26; `g4/v006-g4-answers.md`) — §11.4–§11.6 i §12.3–§12.5 zatwierdzone przez autora 2026-11-28 (z poprawką D-G4b)

- **Poprawka §11.1 (mój błąd):** ~~„`input_resolution` z config pickla”~~ → config ma tylko `name`, `C`, `N`,
  `num_classes` [SPR]; I-B3: `"input_resolution": None`.
- I-B1: `NB201SourceSubstrate(dataset, *, seed=None, data_dir=DEFAULT_DATA_DIR, energy_table: str | Path | None = None,
  api=None)`; `api=None` → `nats_bench.create(data_dir, "tss", fast_mode=True, verbose=False)`.
- I-B2: `build_source_energy_table(dataset, pickle_path=HWNASBENCH_FILE, *, nats_index: Callable[[str], int],
  out_path: Path | None = None) -> dict`; metadane `"index_mismatches_vs_nats": int`.
- I-B4: `p3net.v006.graph.save_base_graph(g, path, *, target: str, sources: Sequence[str]) -> dict` (manifest: `target`,
  `sources`, `graph_hash`); `load_base_graph(path, *, target: str) -> DomainGraph` — `ValueError` przy innym celu,
  niezgodnym hashu, źródle = cel lub z „Wykluczone wszędzie”.
- I-C1: `build_v006_method(kind: str, params: dict, *, search_space, budget: int, seed: int, instance: str,
  base_graph_file: Path | None)`; `config()` = `arm_config(...)`; ramię grafowe bez pliku bazy → `ValueError`.
- I-C2: `params.arm` = nazwa ramienia; `configs/search_spaces/*_v006.yaml` z polem `instance`; seed determinizmu
  w `checks` z puli 1–60.
- I-L1: `evaluation["source"] ∈ {"init", "fihc", "rll", "mixing"}` (`"init"` = losowy start, `call_no = 0`).
- I-L2: `run_record(config, method, state, *, functional_key=None)`; `nhb2plus.functional_key(g) -> tuple`;
  `final_vig["functional_duplicates"]` liczy `run_record` (w logu metody `None`).
- I-L3: `calibration_plan() -> list[dict]` z kluczami `target`, `calibrate_on`, `validate_on`, `seeds` albo
  `c_from` (D-G4b): NB201 jak dotąd; FCNet 4 wpisy (~~seedy (2, 3)~~ → szum połówek A = seedy (0, 1) vs B = (2, 3), poprawka D-G4b 2026-11-28); NHB-II, II-Plus `c_from = "NB201/cifar10-valid"`.

### 11.5 Runda G4-2 (2026-11-27)

- I-B5: plik bazy grafu = JSON `{"target", "sources", "graph_hash", "edges_f1", "edges_f2", "definition_edges"}`,
  krawędzie jako posortowane listy `[i, j]` (`graph.py:226-234`).
- I-L2 (doprecyzowanie): `functional_duplicates` = liczba ewaluacji, których `functional_key` wystąpił wcześniej w
  historii runu; `functional_key` scala wyłącznie warianty momentum przy Adamie.
- I-L4: `filter_validation`: Jaccard(∅, ∅) = 1,0; `leave_one_source_out`: odsetek przy |E_A| = 0 → `None`.
- II-Plus: f1 = 100 − `valid_acc` (D-N2 po poprawce I2-11).

### 11.6 Runda G4-3 (2026-11-27)

- I-B6: `p3net.v006.graph.save_base_strengths(base_strengths: Mapping[int, Mapping[Pair, float]], path, *,
  target: str, sources: Sequence[str], q_star: int | None, q_r_star: int | None) -> dict` i
  `load_base_strengths(path, *, target: str) -> dict` (`{"base_strengths", "q_star", "q_r_star"}`). Plik JSON:
  `{"target", "sources", "strengths_hash", "q_star", "q_r_star", "strengths": {"f1": [[i, j, D], …], "f2": [...]}}`
  (posortowane po (i, j)). Odmowa (`ValueError`) jak I-B4: inny cel, niezgodny hash, źródło = cel lub z „Wykluczone
  wszędzie”. Plik bazy grafu I-B4 / I-B5 zostaje do raportu krawędzi KG.
- I-C1 (zmiana): `base_graph_file` → `base_strengths_file`; most woła `arm_config(...)`; W-C1: `graph_hash` w rekordzie
  = `graph_hash(arm_config(...)["graph"])`.
- I-C3: `build_v006_method(..., shadow_objective=None)`; ramię z `shadow ≠ "off"` bez niego → `ValueError`.
- G4c (decyzja autora 2026-11-27): integracja z potokiem — §12, osobna runda.
- `strengths_hash` = SHA-256 kanonicznego JSON-u (`sort_keys=True`, `separators=(",", ":")`) obiektu `{"strengths", "q_star", "q_r_star"}`; `load_base_strengths` zwraca siły z kluczami celu 0 / 1 (I-S2) (runda G4-4, 2026-11-27).

## 12. G4c — v006 w potoku (ZATWIERDZONY 2026-11-27, autor projektu; W-H4 = decyzja autora z tą datą)

Decyzja autora 2026-11-27 (I2-14): **wyłącznie nowe pliki**; istniejące `scripts/`, `substrates/`, `methods/`,
`configs/` bez zmian. Fakty pod projektem [SPR]: wykonawca potoku przyjmuje podmienialne `run_single`,
`persist_run`, `load_method_config`, `load_search_space_config`, `build_substrate` (`scripts/run_pipeline.py:500-506`);
`run_experiment.py` ma zamknięte rejestry metod i substratów (`:58`, `:98-112`); substraty v006 nie dziedziczą po
`substrates.base.Substrate` (abstrakcyjne: `fidelity_ladder`, `query_f1`, `analytic_f2`, `base.py:36-47`).

### 12.1 Nowe pliki

```text
implementation/experiments/substrates/v006_substrates.py   # nakładki Substrate: NB201 źródła, II-Plus
implementation/experiments/scripts/run_experiment_v006.py  # run_single_v006, build_substrate_v006, build_search_space_v006
implementation/experiments/scripts/run_pipeline_v006.py    # CLI jak run_pipeline.py, z podmienionymi funkcjami
```

```python
# substrates/v006_substrates.py
class NB201SourceHarnessSubstrate(Substrate)     # wokół p3net.v006.benchmarks.nb201_source.NB201SourceSubstrate
class NHB2PlusHarnessSubstrate(Substrate)        # wokół p3net.v006.benchmarks.nhb2plus.NHB2PlusSubstrate; close()

# scripts/run_experiment_v006.py
V006_SUBSTRATES = {"nb201_source": ..., "nhb2plus": ...}           # pole "substrate" w configs/search_spaces/*_v006.yaml
def build_substrate_v006(search_space_config: dict) -> Substrate     # nieznane v006 → run_experiment.build_substrate
def build_search_space_v006(search_space_config: dict)               # II-Plus: nhb2plus.space() + walidność; inne → v005
def base_strengths_path(instance: str, *, root: Path = BASE_DIR) -> Path   # BASE_DIR = results/v006/base; "<przestrzeń>__<zbiór>.json"
def run_single_v006(method_config, search_space_config, budget, seed, *, substrate=None) -> RunResult
    # kind ∈ V006_METHODS → build_v006_method(..., instance=cfg["instance"],
    #     base_strengths_file=base_strengths_path(instance) dla ramion grafowych, shadow_objective=z substratu);
    # inny kind → run_experiment.run_single bez zmian
def persist_run_v006(result, **kw) -> Path                           # run_experiment.persist_run + klucz "v006" = run_record(...)

# scripts/run_pipeline_v006.py
def main(argv=None) -> int                                           # te same argumenty co run_pipeline.main; domyślny plan v006.yaml
```

### 12.2 Własności

| ID | Własność | Źródło |
|---|---|---|
| W-H1 | `kind ∈ V006_METHODS` idzie przez `build_v006_method`; każdy inny `kind` (MO-LS i reszta v005) → `run_experiment.run_single` bez zmian: ten sam seed daje identyczny wynik jak wywołanie `run_experiment.run_single` wprost | W-C3, I-C1 |
| W-H2 | Plik runu v006 ma klucz `"v006"` z polami §8 (`arm`, `graph_hash`, `mechanism_log`, `shadow`, `final_vig`); na II-Plus `final_vig.functional_duplicates` liczony z `nhb2plus.functional_key`, poza II-Plus `None` | §8, I-L2, I1-11 |
| W-H3 | Ramię grafowe: plik sił z `base_strengths_path(instance)`; brak pliku / inny cel / zły hash → `ValueError` **przed pierwszą ewaluacją**; V0 i MO-LS pliku nie czytają | I-B6, Q3-11, G1-T6 |
| W-H4 | `shadow ≠ "off"` → `shadow_objective` = prawdziwe cele z tego samego substratu; ewaluacje cieniowe **nie** liczą się do budżetu ani historii; ich liczba w `"v006"["shadow_evaluations"]` | W-G14, I-C3 |
| W-H5 | Nakładki spełniają `Substrate` (jedna wierność, `max_epochs` = 200 NB201 / 12 II-Plus); most II-Plus: jeden na proces wykonawcy, zamykany na końcu (`_close` potoku) | W-N9, W-B2 |
| W-H6 | `build_substrate_v006` / `build_search_space_v006`: konfiguracje v005 dają te same obiekty co funkcje v005 | R2-D17 (duch) |
| W-H7 | `run_pipeline_v006 --plan configs/pipeline/v006.yaml` w trybie bez obliczeń (`preflight` / rozwinięcie etapów) daje dokładnie 4 620 punktów etapu głównego; manifest zawiera hashe nowych plików konfiguracji | W-C6, `run_pipeline.py:312-344` |
| W-H8 | Determinizm: ten sam punkt dwa razy → identyczny plik runu poza polami czasu | v005 checks |
| W-H9 | ~~`git diff` plików śledzonych w `implementation/experiments/` pusty (tylko nowe pliki)~~ → pliki istniejące w `f6925d70b` bez zmian względem tego commitu (R9-I, §13.21) | decyzja autora I2-14; R9-I |

**Poza §12** (osobne punkty przed etapem, który ich używa): `v006-selection.yaml` (runy selekcji q\* na źródłach,
seedy deweloperskie, foldy (T, S) — plik sił per fold) — przed G6a; `v006-nhb2plus-baselines.yaml`, `p3net.v006.oracle`
— przed G6b / G7. **Testy:** autor testów sesji 3 (`implementation/experiments/tests/v006/test_v006_harness.py`),
na atrapach substratów; II-Plus z markerem środowiska; bez danych instancji docelowych.

### 12.3 Runda G4c-1 (2026-11-27; `g4/v006-g4-answers.md` „Runda 6”)

- I-H1: `NB201SourceHarnessSubstrate(adapter)`, `NHB2PlusHarnessSubstrate(adapter)` — jeden argument.
- I-H2: `run_experiment_v006.V006_METHODS is methods.v006_adapter.V006_METHODS`.
- I-H3: `run_single_v006(method_config, search_space_config, budget, seed, *, substrate=None, base_dir: Path | None = None)`.
- I-H4: W-H8 = identyczna historia i identyczny klucz `"v006"` pliku runu.
- W-H7: `--dry-run` nie zapisuje manifestu (jak `run_pipeline.py:1316-1318`).

### 12.4 Runda G4c-2 (2026-11-27; `g4/v006-g4-answers.md` „Runda 7”)

- I-H5: harness = wartości domen (jak v005); nakładka II-Plus tłumaczy wartości → indeksy adaptera.
- I-H6: MO-LS na przestrzeniach v006: `run_experiment.build_method` + pętla jak `run_single`; W-H1a: na przestrzeni v005
  ta pętla = `run_experiment.run_single` (identyczny wynik przy tym samym seedzie).
- I-H7: `shadow_check["true_answer"]` = wynik porównania −1 / 0 / 1 (typ jak `answer_from_memory`).
- `checks` potoku v006: karty z `notes/plans/v006/v006-sources/` (plan G7, I-3).

### 12.5 Runda G4c-3 (2026-11-27)

- Rekord `"v006"`: `"shadow_evaluations"` = liczba zapytań substratu wykonanych przez pomiar cieniowy; `"shadow_checks"` =
  liczba zdarzeń `shadow_check`. Bilans: zapytania substratu = `evaluations_used` + `shadow_evaluations` (W-H4).

### 12.6 Po recenzji 3 (2026-11-28, decyzje autora; `review/v006-review-3-synthesis.md`)

- R2-D20a (S1): `arm_config("KG-random", ...)` zawsze losuje graf o k(q_r\*) krawędziach; brak reguły „= KG przy q_r\* = q\*”.
- I-H8 (S2): ramię `oracle KG` bez pliku bazy z `p3net.v006.oracle` → `ValueError` (w `run_single_v006` / moście), zanim powstanie moduł oracle.
- S3: plik sił **per fold (T, S)** dla runów selekcji — interfejs w rundzie G4d (przed EX1).

## 13. G4d — poprawki po recenzji 3 i przygotowanie G6a (ZATWIERDZONY 2026-11-28, autor projektu)

Źródło zakresu: `review/v006-review-3-synthesis.md` (decyzje autora 2026-11-28: S1–S26), rejestr G1 (R2-D20a, R2-D20b,
A11a, R4), karta grafu §14 (D-G4c, D-G4d, D-G4e, D-G13a, D-G15a, D-G15b, ramiona KG-f1 / KG-f2). **Algorytmy testu (B),
TOST, Y, A10, EX4, SP2, N-4 są w rejestrze G1 (A1, TOST, EX3 / Y, A10, EX4, SP2, N-4) — interfejs nie przepisuje ich treści,
tylko sygnatury; przy sprzeczności obowiązuje rejestr.** Zasady jak w §10–§12: nowe pliki tylko w `p3net/v006/` i nowe
pliki w `experiments/`; istniejące pliki śledzone bez zmian.

### 13.1 Poprawki kodu G4a–G4c

| ID | Zmiana | Źródło |
|---|---|---|
| I-D1 | `arm_config("KG-random", …)` zawsze losuje graf o k(q_r\*) krawędziach (strumień seed + 10⁶), także gdy q_r\* = q\*; usunąć regułę „= KG” | R2-D20a; W-G12 (poprawione) |
| I-D2 | ramię `oracle-KG` bez pliku bazy z `p3net.v006.oracle` → `ValueError` w moście i w `run_single_v006`, zanim padnie pierwsza ewaluacja | S2; I-H8 |
| I-D3 | `sigma_estimate(f_rep1, f_rep2, configs) -> float` = √(½ · średnia (f_rep1 − f_rep2)²) — jedna wartość na (źródło, cel); replika: NB201 seed, FCNet połówka (średnia 2 seedów), wycinek NHB seed | D-G4c |
| I-D4 | szum do kalibracji c liczony na **tej samej strukturze przypadków co D**: funkcja szumu e(x) = (f_rep1(x) − f_rep2(x)) / √2 (brak struktury, wariancja σ² na punkt przy niezależnym szumie) i `noise_strength = pair_strength(e, …)` tą samą procedurą co D (pary (u, w) × pary (b, b′), C(kb, 2), filtr c); kalibracja: najmniejsze c z siatki, przy którym odsetek par z D(e) > 0 ≤ 0,05 [MÓJ WNIOSEK: konstrukcja; założenie niezależnego szumu sprawdzane syntetykiem D-G4c] | D-G4c; `graph.py:126, 153` |
| I-D5 | `calibration_plan()`: NB201 — c_A (cifar100) filtruje D cifar100, c_B (ImageNet16-120) filtruje D ImageNet16-120; NHB-II, II-Plus — ~~`c_from = ("NB201", "cifar100")` (c_A)~~ → c z własnych treningów G1-15 (R13-N); FCNet — wpisy **per (T, S)**: kalibracja i walidacja na źródłach \ {S, T} (szum połówek A vs B); NB201 w foldzie (T, S): c z S z flagą `"from_selection_source": true` | D-G4d, D-G4e |
| I-D6 | walidacja D-G15: wzorzec z **repliki rozłącznej** z badanym grafem (NB201: graf 777, wzorzec 888; FCNet: graf A, wzorzec B); `reference_graph(...)` z jawnym argumentem repliki | D-G15a |
| I-D7 | nowe ramiona `"KG-f1"`, `"KG-f2"`: graf KG tylko dla jednego celu, drugi cel `EMPTY`; tylko `NB201/cifar10-valid`; poza H1′ / H2′; `v006.yaml` + 120 runów (4 740 łącznie) | R4 S22 |

### 13.2 Plik sił per fold (runy selekcji)

- I-D8: `base_strengths_path(instance, *, fold: tuple[str, str] | None = None, root=BASE_DIR)`: `fold = (T, S)` →
  `"<T>__<S>__fold.json"`; manifest pliku z polem `"fold_target"`. `load_base_strengths(path, *, target, fold=None)`:
  `ValueError`, gdy `fold_target ∈ sources`, gdy run selekcji nie podał `fold`, albo gdy `fold` nie zgadza się z plikiem.
  Run selekcji = pozycja EX1 manifestu (13.3).

### 13.3 Strażniki etapów i manifesty (A11a, A4, A10, EX4)

- I-D9: `p3net.v006.stages`: `STAGES = ("pre_G6a", "G6a", "between_G6a_G6b", "G6b", "G7")`; `ITEMS` = tabela A11a
  (ramiona, instancje, seedy, b, moment, liczba runów) jako stała; `check_manifest(manifest: dict, stage: str) -> None`
  odmawia (`ValueError`) każdego ramienia, instancji, seeda, b, układu foldu lub etapu spoza pozycji (A11a W); pola
  manifestu wg A11 (`item`, `arms`, `instances`, `seeds`, `b`, `stage`, `code_hash`; EX1 / EX6 także `run_instance`,
  `base_source`, `fold_target`).
- I-D10: A4 — przed hashem G6a każdy odczyt JAHS / FCNet przez skrypty pomiaru bazy → `ValueError` (manifest pomiaru z
  czasem późniejszym niż hash G6a).
- I-D11: logi zamknięte A10 (EX2) i EX4: zapis do pliku objętego hashem; wyjście funkcji raportu ma wyłącznie pola z
  rejestru (A10, EX4); EX4 tylko przy `b_class = "b-1"` zapisanym przed G6a.
- I-D12: ~~EX2 i EX3 liczone z **prefiksów 100 ewaluacji** runów EX4 (R4 S17): `prefix_record(run_record, b=100)`; bez
  osobnych runów.~~ → (R5-A, 2026-11-28) EX2 i EX3 mają własne seedy (31–45), EX3 z runów V0 EX2;
  `prefix_record(run_record, b=100)` zostaje dla miary h = 100 (TOST, H1′ przy h = 100) z prefiksu runów b = 350.

### 13.4 Pomiar bazy, konteksty, cele

- I-D13: `p3net.v006.measure_base`: `context_lists(space, n, *, seed: int) -> list[Genotype]` (generator i seed zapisane
  w manifeście, R4 S20); `measure_source(substrate_rep1, substrate_rep2, space, contexts, *, c) -> dict` → D per para i
  cel, N, σ (I-D3), z pochodzeniem (źródło, repliki, seed list) w manifeście; odmowa instancji docelowych (`SOURCE_ONLY_GUARD`).
- I-D14: `targets_from_v005(records_root, spaces) -> dict` — cele @50, @75, @100, @200, @350 = mediany kanonicznego P3 z
  rekordów `c674c91e` (seedy 62–91; D-G13a); plik z sha256, wpis do hashu G6a.
- I-D15: hash G6a / G6b obejmuje c i σ (NB201 w G6a, pozostałe w G6b) oraz seed list kontekstów (R4 S20).

### 13.5 Analizy

- I-D16: `p3net.v006.stats`: `test_b(runs_by_stratum, *, alpha, two_sided=True, seed) -> dict` (A1);
  `tost(...) -> dict` (TOST, m = 0,147, bootstrap 4 000, seed); `y_pilot(...)` (EX3 / Y); `power_class(...)` (EX4);
  wyjście bez p-value tam, gdzie rejestr każe opisowo; seedy losowości jawne (`CLAUDE.md` §2).
- I-D17: `budget_to_target(..., horizon: int = HORIZON)` — horyzont jako parametr (h = 100 dla EX2 / EX3 / TOST,
  h = 350 dla H1′); stała `HORIZON` bez zmian.
- I-D18: porównania z kanonicznym P3 — HV i IGD+ przy stałym budżecie 100 / 200 / 350, opisowo (R4 S18).
- I-D19: KG-f1 / KG-f2 — opisowo efekt vs V0 i KG na NB201 (R4 S22).

### 13.6 Potok i pliki planów

- I-D20: `configs/pipeline/v006-selection.yaml` (EX1: KG, KG-losowy, foldy (T, S), seedy 1–30, b = 350, 7 200 runów,
  pliki sił per fold; I2-16: pola konfiguracji źródeł NB201 `dataset`, `source_seed`), `configs/pipeline/v006-pilots.yaml`
  (EX4, EX5, EX6 wg A11a) i `configs/pipeline/v006-nhb2plus-baselines.yaml` (N-5: ramiona, budżety, seedy 62–91, nowy
  run root) — **plan N-5 spisany przed N-4** (S14); N-4 w manifeście ma hash tego pliku.
- I-D21: run root `<commit>-<pozycja>` (np. `<commit>-ex1`); katalog bazy z hashem G6b, po G6b tylko do odczytu
  (`ValueError` przy zapisie) (R4 S20).
- I-D22: skrypt S23: odczyt wyłącznie kolumn `cellcode_*` danych II-Plus → liczba różnych kodów; uruchomienie na „uruchom”.

### 13.7 Własności (do testów niezależnych)

| ID | Własność |
|---|---|
| W-D1 | KG-losowy przy q_r\* = q\*: k(q_r\*) krawędzi, strumień seed + 10⁶, graf ≠ KG (ustalony seed) |
| W-D2 | oracle-KG bez pliku oracle → odmowa przed pierwszą ewaluacją |
| W-D3 | σ: wzór I-D3; σ = 0 dla identycznych replik; skalowanie liniowe |
| W-D4 | szum na strukturze D: liczba przypadków szumu = liczba przypadków D; przy identycznych replikach kalibracja daje najmniejsze c siatki |
| W-D5 | plan kalibracji: NB201 c_A / c_B per źródło; NHB / II-Plus c_A; FCNet per (T, S) bez S i T; flaga NB201 |
| W-D6 | wzorzec D-G15 z repliki rozłącznej (nigdy z tej samej) |
| W-D7 | KG-f1 / KG-f2: graf tylko jednego celu; tylko NB201/cifar10-valid; 120 runów w `v006.yaml` |
| W-D8 | plik sił per fold: odmowa przy `fold_target ∈ sources`, przy braku `fold` w runie selekcji, przy niezgodnym `fold` |
| W-D9 | `check_manifest`: odmowa każdego pola spoza A11a; akceptacja dokładnie pozycji A11a |
| W-D10 | A4: odczyt JAHS / FCNet przed hashem G6a → odmowa |
| W-D11 | logi A10 / EX4: wyjście wyłącznie z pól rejestru; EX4 tylko przy `b_class = "b-1"` przed G6a |
| W-D12 | `prefix_record(b=100)` = run przy b = 100 (własność prefiksu G1-V3) |
| W-D13 | listy kontekstów: deterministyczne przy seedzie, seed w manifeście; pomiar odmawia instancji docelowej |
| W-D14 | cele z v005: mediany z seedów 62–91, sha256 w pliku |
| W-D15 | test (B), TOST, Y, klasa mocy: zgodność z definicją w rejestrze na przykładach liczonych ręcznie; determinizm przy seedzie |
| W-D16 | `budget_to_target(horizon=100)`: brak celu = 101 |
| W-D17 | plany YAML: EX1 7 200 runów, ~~EX4 300~~ → EX2 150, EX4 150 (R5-A), EX5 160, EX6 42; plan N-5 zapisany przed N-4 (hash w manifeście N-4) |
| W-D18 | katalog bazy po G6b tylko do odczytu; run root z nazwą pozycji |
| W-D19 | skrypt S23 czyta wyłącznie kolumny `cellcode_*` |

**Testy:** autor testów 1 (13.1 I-D1, I-D3–I-D7; 13.2; 13.4; 13.5) i autor testów 3 (I-D2; 13.3; 13.6; potok);
implementujący 1 i 2 jak w G4a–G4c. **Poza §13:** obliczenia projektowe S15 (MDE) i S21 (FWER przy różnym σ) w
`g2/calc/`, start na „uruchom” z kosztem; nie są częścią potoku.

### 13.8 Runda 12 — doprecyzowania po pytaniach autorów testów (decyzje autora 2026-11-28)

Pełne odpowiedzi: `g4/v006-g4-answers.md` runda 12 (Q1-44–Q1-55, Q3-28–Q3-36); sprzeczności: rejestr G1 R5. Przy
sprzeczności obowiązuje runda 12.

- **σ i szum (Q1-44):** w `p3net.v006.graph`: `sigma_estimate(f_rep1, f_rep2, configs)`; `noise_strength(f_rep1,
  f_rep2, space, i, j, contexts, *, c=None, sigma)`; `calibrate_from_replicas(f_rep1, f_rep2, space, contexts, *, sigma,
  grid, alpha=0.05) -> float | None`; σ = 0 → `min(grid)`.
- **Plan kalibracji (Q1-45):** 22 wpisy; wpisy per (T, S) z kluczem `"fold"`; NB201 w foldzie z `"c_from"` i
  `"from_selection_source": True`; NHB `c_from = ("NB201", "cifar100")`.
- **`reference_graph` (Q1-46):** `reference_graph(strengths_by_replica, q, *, graph_replica)`; top-k per cel z repliki
  ≠ `graph_replica`.
- **KG-f1 / KG-f2 (Q1-47):** `EXPLORATORY_ARMS = ("KG-f1", "KG-f2")`, `ARMS` bez zmian; poza `NB201/cifar10-valid`
  → `ValueError`.
- **Plik sił per fold (Q1-48):** nazwa wg §12.1 (`FCNet__protein__FCNet__slice__fold.json`); `target = S`,
  `fold = (T, S)`; `save_base_strengths(..., fold=(T, S))`.
- **`prefix_record` (Q1-49):** w `p3net.v006.arms`; równość historii, śladów i zdarzeń ≤ 100; pola końca runu `None`.
- **`measure_source` (Q1-50):** dodatkowe argumenty `instance`, `target`, `replicas`, `context_seed`.
- **Cele v005 (Q1-51):** `targets_from_traces(...)` + `targets_from_v005(records_root, spaces, *, indicator=None)`;
  prefiks runów b = 350 + `cell_check` dla b ∈ {50, 100, 200}.
- **Analizy (Q1-52–Q1-55):** `CONTRAST_IDS = {"H1'": 1, "H2'": 2, "TOST": 3}`; `test_b` z `status = "no_result"` przy
  n_k < 2; `tost(..., histories_by_stratum=None, ...)` z h_k, s_k, B_k, N_B; `power_class(by_q, *, n_pilot)` (R5-A);
  `y_pilot(measures_by_stratum, *, margin)` bez zaokrąglenia (R2-D10).
- **I-D17a:** `main_measure(traces, targets, *, horizon=HORIZON)` — h = 100 → cele {50, 75, 100}, brak = 101.
- **Strażniki (Q3-28–Q3-35):** flaga `"oracle": true` wymagana dla oracle-KG i odrzucana dla pozostałych ramion;
  `item` + `fold` w konfiguracji (`fold` tylko przy EX1); `check_manifest(manifest, stage, *, g6a_hash_at=None)`;
  `stages.check_base_measurement(manifest)`; `stages.closed_report(item, values, *, log_path)` z polami A10 po b-1
  (`item`, `zones`, `B_bar_star`, `runs`, `failures`); `stages.check_n4_start(manifest, plan_path, *, repo)` (hash +
  commit); `run_root_for(*, commit, item)`, `stages.freeze_base_dir(root, *, g6b_hash)` + znacznik `G6B_FROZEN.json`.
- **ITEMS po R5-A:** EX2 seedy 31–45, 150 runów; EX3 0 runów (`"from": "EX2"`); EX4 seedy 46–60, 150 runów.
- **S23 (Q3-36):** `scripts/v006_s23_cellcodes.py`, `count_distinct_cellcodes(paths) -> int`, `pd.read_parquet(...,
  columns=[cellcode_*])` po odczycie samego schematu.
- **Moduł oracle (R5-B):** zapowiedź osobnej rundy przed EX5 (interfejs → testy → implementacja); nie wchodzi do G4d.

### 13.9 Runda 13 — doprecyzowania po pytaniach G4d-2 (decyzje autora 2026-11-28)

Pełne odpowiedzi: `g4/v006-g4-answers.md` runda 13 (Q1-56–Q1-59, Q3-37, Q3-38); rejestr G1 R6. Przy sprzeczności
obowiązuje runda 13.

- **Plik runu (Q1-56):** historia = klucz najwyższego poziomu `"history"` (`[{"genotype", "objectives"}]`); rekord v006 =
  klucz `"v006"` (`budget`, `evaluations_used`, `mechanism_log`, `final_vig`, `stop_reason`, `diagnostics`, …). Śladów
  w pliku nie ma. `prefix_record` przycina `"history"` do 100, `mechanism_log` do zdarzenia przed 101. zdarzeniem
  `"evaluation"`; warunek: liczba zdarzeń `"evaluation"` = `evaluations_used` (NIESPRAWDZONE; I1 sprawdza i zgłasza).
- **`indicator_traces(history, space) -> {"hv": [...]} | {"igd+": [...]}` (R6-A, R6-B):** `experiments/analysis_v006/traces.py`;
  import `analysis_v005/metrics.py`, `fronts.py` bez zmian; jeden wskaźnik na przestrzeń; spoza tabeli → `ValueError`.
- **`measure_source` (Q1-57):** substrat = obiekt z `query(genotype) -> (f1, f2)` (jak `NB201SourceSubstrate`); wynik
  `{"D": {0: {pair: D}, 1: {...}}, "N": {0: int, 1: int}, "sigma": {0: float, 1: float}, "manifest": {...}}`.
- **`tost` (Q1-58):** `histories_by_stratum = {warstwa: [(hist_KG, hist_V0), ...]}` w kolejności `runs_by_stratum`;
  `per_stratum = {warstwa: {"h_k", "s_k", "B_k", "delta_k", "c_k", "n_k"}}`; `seed: int = TOST_SEED_V006`, strumień
  `default_rng([seed, CONTRAST_IDS["TOST"]])`.
- **Cele v005 (Q1-59):** moduł `p3net.v006.measure_base`; `targets_from_v005(records_root, spaces, *, indicator)` —
  `indicator` **obowiązkowy** (~~domyślnie liczony jak miara v006~~, runda 12 → skrypt podaje `indicator_traces`);
  rekordy `records_root/raw/v005_*.json` filtrowane po `method`, `budget`, seedach; wynik w pamięci z budżetami `int`
  (zapis / odczyt pliku zamienia klucze); sha256 jak `strengths_hash`; `cell_check[space][b]` (b ∈ {50, 100, 200}) =
  dla każdego seeda historia rekordu komórki b == `history[:b]` rekordu b = 350 (porównanie dokładne celów).
- **`check_n4_start` (Q3-37):** sha256 treści pliku w commicie starszym niż `created_at` == `n5_plan_sha256` == sha256
  bieżącego pliku; inaczej odmowa.
- **S23 schemat (Q3-38):** wyłącznie `pyarrow.parquet.read_schema(path)` (pyarrow 25.0.1 w `experiments/.venv` [SPR]).
- **I-D23 — fronty oracle źródeł NB201 (R6-B, R6-C; implementuje I2):** `scripts/v006_build_source_fronts.py`,
  `build_source_front(dataset, *, space_config, substrate=None, out_dir=FRONT_DIR) -> Path`.
  - Wejście: `dataset` ∈ `SOURCE_DATASETS`; inaczej `ValueError` przed jakimkolwiek dostępem do danych (`_check_dataset`).
    `space_config` = konfiguracja przestrzeni źródłowej runów (I2-16); `source_seed` brany wyłącznie z niej
    (brak pola → `ValueError`, nie wartość domyślna). `substrate=None` → `NB201SourceSubstrate(dataset, seed=source_seed)`.
  - Algorytm: wszystkie konfiguracje przestrzeni w kolejności `itertools.product` (jak v005 `_all_objectives`);
    niepoprawne odrzucone `is_valid` (jak v005); punkty = `substrate.query(g)`; front = `analysis_v005.fronts.nondominated`
    (import bez zmian; remisy i duplikaty jak tam).
  - Wyjście: `results/reference_fronts/oracle__nb201_<dataset>_v006.json` z polami v005 (`search_space`, `front`,
    `n_enumerated`, `n_valid`, `objectives`, `seconds`) + `dataset`, `source_seed`, `substrate`, `source_commit`, `sha256`
    (kanoniczny JSON `front`, jak `strengths_hash`); zapis atomowy; istniejący plik → odmowa bez `overwrite=True`.
  - Plik wchodzi do hashu G6a (I-D15); `indicator_traces` dla źródeł NB201 czyta ten plik.
- **W-D20:** odmowa zbioru spoza źródeł bez dostępu do danych; `source_seed` z `space_config` przekazany do substratu;
  front równy frontowi niezdominowanemu liczonemu niezależnie na atrapie substratu (z remisami i duplikatami);
  `n_valid` = liczba poprawnych konfiguracji; pola pliku i sha256; odmowa nadpisania; plik czytany przez
  `indicator_traces` dla `NB201/<dataset>`. Testy: autor testów 3 (potok) (~~w tym odczyt pliku przez `indicator_traces`~~ → odczyt pliku testuje autor testów 1, runda 14 Q3-42).

### 13.10 Runda 14 — doprecyzowania po pytaniach G4d-3 (2026-11-28)

Pełne odpowiedzi: `g4/v006-g4-answers.md` runda 14 (Q1-60–Q1-63, Q3-39–Q3-42). Przy sprzeczności obowiązuje runda 14.

- **`prefix_record` (Q1-60):** wejście i wyjście = cały plik runu `{"history", "v006", …}`; `pre["v006"]["prefix_of"] = 350`;
  na 100 ustawione także pola najwyższego poziomu `budget` i `evaluations_used` (plik v005 je ma, `run_experiment.py:564-566`).
- **`indicator_traces` (Q1-61, Q3-42):** `from analysis_v006.traces import indicator_traces` (jak `analysis_v005`);
  `indicator_traces(history, space, *, front=None, bounds=None, front_dir=FRONT_DIR) -> {"hv": [...]} | {"igd+": [...]}`.
  - `space` = nazwa instancji v006; stała `V005_KEY` (9 przestrzeni v005 → klucz `analysis_v005.spec.SPACES`, np.
    `"FCNet/protein" → "fcnet_protein_structure_v005"`); ponadto `NB201/cifar100`, `NB201/ImageNet16-120` (IGD+, front z
    pliku I-D23 w `front_dir`) i `NAS-HPO-Bench-II-Plus/cifar10` (HV, granice `nhb2plus.load_hv_bounds()`); inne → `ValueError`.
  - `front` / `bounds` = `None` → odczyt z plików (`fronts.load_oracle`, `fronts.load_jahs_bounds()[klucz]`, plik I-D23,
    `load_hv_bounds`); podane → bez dostępu do plików (punkt podstawienia dla testów).
  - IGD+ = `metrics.IGDPlus(front)(punkty)`; HV = `metrics.hv_jahs(punkty, granice, spec.HV_REF)`; granice
    `{"f1": [lo, hi], "f2": [lo, hi]}` [SPR `metrics.py:31-34`]; ślad[t] = wskaźnik `history[:t+1]`, długość `len(history)`;
    HV bez zmiany znaku (`measures.INDICATORS["hv"] = True`).
- **Cele v005 (Q1-62, Q1-63):** `targets_from_traces` przyjmuje i zwraca jeden klucz wskaźnika na przestrzeń (ten ze
  śladów); `indicator(history, space)`, wołane z `rec["history"]`; `spaces` = nazwy instancji v006, rekordy wybierane po
  `search_space == V005_KEY[space]`; brak rekordu komórki → `ValueError` (przestrzeń, b, seed). sha256 =
  ~~kanoniczny JSON `targets` z kluczami `int`~~ → kanoniczny JSON `targets` **z kluczami budżetów jako `str`**
  (`sort_keys=True`, `separators=(",", ":")`), ten sam w pamięci i po odczycie pliku.
- **`build_source_front` (Q3-39–Q3-41):** `build_source_front(dataset, *, space_config, substrate=None, space=None,
  out_dir=FRONT_DIR, overwrite: bool = False) -> Path`; `space` = `(SearchSpace, validity)`, `None` →
  `build_search_space_v006(space_config)`; istniejący plik bez `overwrite` → `FileExistsError` przed pierwszym zapytaniem
  substratu; `dataset != space_config["dataset"]` → `ValueError` przed dostępem do danych. Pola pliku: `search_space =
  "NB201/<dataset>"`, `objectives = "NB201SourceSubstrate.query: (100 − x-valid accuracy @200, edgegpu_energy)"`,
  `substrate = "NB201SourceSubstrate"`.

### 13.11 Runda 15 — doprecyzowania po pytaniach G4d-4 (2026-11-28)

Pełne odpowiedzi: `g4/v006-g4-answers.md` runda 15 (Q1-64, Q3-43). Przy sprzeczności obowiązuje runda 15.

- **`V005_KEY` (Q1-64 (i)):** stała w `p3net.v006.measure_base` (`lib`); `analysis_v006/traces.py` importuje ją stamtąd
  (`experiments` importuje `lib`, nie odwrotnie). Pełna tabela:
  - `FCNet/naval` → `fcnet_naval_propulsion_v005`; `FCNet/parkinsons` → `fcnet_parkinsons_telemonitoring_v005`;
    `FCNet/protein` → `fcnet_protein_structure_v005`; `FCNet/slice` → `fcnet_slice_localization_v005`;
    `JAHS-Bench-201/cifar10` → `jahs_bench_201_v005`; `JAHS-Bench-201/colorectal` → `jahs_bench_201_colorectal_v005`;
    `JAHS-Bench-201/fashion` → `jahs_bench_201_fashion_v005`; `NB201/cifar10-valid` → `nas_bench_201_v005`;
    `NAS-HPO-Bench-II/cifar10` → `nas_hpo_bench_ii_v005` [SPR: pola `instance:` w `configs/search_spaces/*_v006.yaml`,
    klucze `analysis_v005/spec.py:25-35`].
- **`indicator` (Q1-64 (ii)):** dostaje nazwę instancji v006 (jak `indicator_traces`).
- **Plik I-D23 w `indicator_traces` (Q1-64 (iii)–(iv)):** brak pliku → `FileNotFoundError`; `search_space != space` albo
  sha256 kanonicznego JSON `front` ≠ zapisanemu → `ValueError`.
- **`source_commit` (Q3-43):** pełny 40-znakowy sha HEAD; przyrostek `-dirty`, gdy `git status --porcelain` zgłasza zmiany
  (także pliki nieśledzone) w `implementation/lib`, `implementation/experiments/scripts`,
  `implementation/experiments/analysis_v005`, `implementation/experiments/analysis_v006` [MÓJ WNIOSEK: kod v006 jest dziś
  w dużej części nieśledzony, więc sam sha HEAD go nie identyfikuje].
- **Strażnik hashu G6a (Q3-43):** `stages.check_front_for_hash(front_file) -> None` — `ValueError`, gdy `source_commit`
  kończy się na `-dirty`, nie jest 40 znakami hex (z ewentualnym przyrostkiem) albo sha256 `front` ≠ zapisanemu; krok
  hashu G6a (I-D15) woła go dla każdego pliku I-D23. Skutek: fronty budowane z kodu w commicie.

### 13.12 Runda 16 — doprecyzowania po pytaniach G4d-5 (2026-11-28)

Pełne odpowiedzi: `g4/v006-g4-answers.md` runda 16 (Q3-44, Q3-45). Przy sprzeczności obowiązuje runda 16.

- **`repo` (Q3-44):** `build_source_front(dataset, *, space_config, substrate=None, space=None, out_dir=FRONT_DIR,
  overwrite: bool = False, repo=REPO_ROOT) -> Path` (jak `check_n4_start(..., repo=)`); `source_commit` liczy pomocnik
  `source_commit(repo) -> str`.
- **Katalogi `-dirty` (Q3-45 (i)):** porównanie ścieżek po składnikach (prefiks ścieżki, nie napisu):
  `implementation/library_notes` nie należy do `implementation/lib`.
- **Brak pól (Q3-45 (ii)):** brak `source_commit` albo `sha256` → `ValueError` w `check_front_for_hash`.
- **Format (Q3-45 (iii)):** dokładnie `[0-9a-f]{40}` z opcjonalnym `-dirty`; wielkie litery hex → `ValueError`
  (`git rev-parse HEAD` wypisuje małe litery; jedna reprezentacja commitu).

### 13.13 Runda 17 — po raportach implementujących G4d (2026-11-28)

Pełne odpowiedzi: `g4/v006-g4-answers.md` runda 17 (I1-13–I1-16, I2-22–I2-27); decyzje autora: rejestr R7.
Przy sprzeczności obowiązuje runda 17.

- **`prefix_record` (I1-13 (b)):** wszystkie pola zależne od końca runu → `None`: najwyższy poziom `diagnostics`,
  `resources`, `evaluation_metrics`; w `"v006"` także `shadow_evaluations`, `shadow_checks` (oprócz `final_vig`,
  `stop_reason`, `diagnostics` z Q1-49). Zasada Q1-49 „pola końca runu `None`”.
- **`test_b` (I1-14 (a)):** `test_b(runs_by_stratum, *, alpha, two_sided=True, seed, contrast: str | None = None)`;
  podany → `default_rng([seed, CONTRAST_IDS[contrast]])`, `None` → `default_rng([seed])` (tylko testy). Skrypty analiz
  potwierdzających zawsze podają `contrast` (A1 krok 6).
- **`measure_source` — N (I1-15 (c)):** ~~`"N": {0: int, 1: int}`~~ (§13.9; mój błąd) → `"N": {0: {pair: float},
  1: {pair: float}}`, N = `noise_level` (D-G3: ta sama formuła co D, replika 1 vs replika 2 — NB201 777 vs 888).
  Replika 1 = replika grafu D (D-G3: NB201 777); skrypt pomiaru podaje 777 jako `substrate_rep1` i zapisuje to w manifeście.
- **`reference_graph`:** odmowa (`ValueError`), gdy replik rozłącznych jest więcej niż jedna (D-G15a wskazuje dokładnie jedną).
- **`source_seed` (I2-22; R7-A):** `null` (średnia 777 / 888) we wszystkich konfiguracjach źródeł NB201: selekcja EX1,
  pilotaże EX2 / EX4 / EX5, plik wejściowy frontów I-D23, runy kanonicznego P3 na źródłach (A8-I). Jeden front na źródło.
  Pomiar D (777) i N (777 vs 888) bez zmian (§11.1).
- **`params.q` (I2-23 (a)):** `params.q` w pliku metody zastępuje q\* / q_r\* tylko w EX1, EX2, EX4 i tylko dla KG /
  KG-losowy; wartość zapisana w rekordzie runu (`"v006"["q"]`); strażnik przyjmuje wyłącznie siatkę D-G7
  (5, 10, 20, 30, 50, 75) w EX1 i {10, 30} w EX2 / EX4; inne → `ValueError`.
- **EX2 przy b = 100 (I2-24 (a)):** ramię budowane przy b = 350, run zatrzymany przy 100 (G1-V3); plik runu jak wynik
  `prefix_record`: `budget` = `evaluations_used` = 100, `"v006"["prefix_of"] = 350`, pola końca runu wg I1-13.
- **oracle-KG (I2-25):** bez zmian do rundy modułu oracle (R5-B, przed EX5); tam osobna ścieżka pliku oracle.
- **Plan N-5 (I2-26; R7-B):** `v006-nhb2plus-baselines.yaml` = etapy v005 `main` (18 × 4 budżety), `gp` (2 × {50, 100}),
  `elympus` — 2 400 runów; bez toru mf (W-H5), bez Vizier; Q-3 na II-Plus w osobnym planie (osobna runda).
- **G1-15 (I2-27 (a)):** pomiar wycinka G1-15 tylko po hashu G6a (A4: przed G6a wyłącznie NB201 cifar100
  i ImageNet16-120).

### 13.14 Runda 18 — doprecyzowania po pytaniach G4d-7 (2026-11-28)

Pełne odpowiedzi: `g4/v006-g4-answers.md` runda 18 (Q1-65, Q3-46, Q3-47). Przy sprzeczności obowiązuje runda 18.

- **N w `measure_source` (Q1-65):** te same pary co D (`noise_level` per para (i, j), D-G3) [MÓJ WNIOSEK: karta nie
  mówi wprost o zbiorze par; N nie wchodzi do decyzji ramienia, W-G9].
- **Odniesienie prefiksu EX2 (Q3-46):** run b = 350 na konfiguracji źródła bez `item`, z q\* = `params.q` w pliku sił;
  run EX2 z b = 350 sprzeczny z A11a (strażnik odmawia).
- **`"v006"["budget"]` w pliku runu EX2 (Q3-47):** 100 (jak `prefix_record`: `budget` i `evaluations_used` = 100 na obu
  poziomach); pochodzenie z runu b = 350 wyłącznie w `prefix_of = 350`.

### 13.15 Runda 19 — po raportach implementujących G4d, runda 2 (2026-11-28)

Pełne odpowiedzi: `g4/v006-g4-answers.md` runda 19 (I2-28). Przy sprzeczności obowiązuje runda 19.

- **`"v006"["q"]` (I2-28 (c)):** klucz obecny w każdym pliku runu v006; wartość = q faktycznie użyte przez ramię:
  `params.q`, gdy podane (EX1, EX2, EX4); w przeciwnym razie q\* (KG, KG-f1, KG-f2, oracle-KG; weak, bad — runda 21) albo q_r\* (KG-losowy)
  z pliku sił; `None` dla ramion v006 bez q (V0, ~~weak, bad,~~ V0-v005-order~~, MO-LS~~). **MO-LS: bez rekordu `"v006"`** (W-H1: ścieżka `run_experiment.run_single` bez zmian; runda 20, Q3-48; mój błąd w pierwszym brzmieniu). **weak, bad → q\*** (runda 21, I2 runda 3: graf = `perturbed_graph` grafu KG zbudowanego z q\* [SPR `arms.py:144-158`]; lista `None` = mój błąd). Cel: q\* runu sprawdzalne z rekordu bez
  pliku sił (kontrola mechanizmu logiem, `CLAUDE.md` §3). ~~(a) klucz tylko przy `params.q`~~ (wdrożenie I2 runda 2).

### 13.16 Runda 23 — wejście testu (B) i TOST (R8-A, 2026-11-28)

- **`test_b`, `tost`:** wartości w parach muszą być liczbami całkowitymi (`int` albo `float` o wartości całkowitej,
  np. `351.0`); inna wartość → `ValueError` z nazwą warstwy i indeksem pary (bez obcinania). Pozostałe zachowanie
  bez zmian.
- **Skrypty analiz:** do `test_b` i `tost` podają **sumę** trzech budżetów do celu (= 3 × `main_measure`); surowa różnica
  w ewaluacjach raportowana na średniej (suma / 3). Pomocnik `main_measure_sum(traces, targets, *, horizon=HORIZON) ->
  int` w `p3net.v006.measures` (suma tych samych trzech budżetów co `main_measure`; `main_measure = main_measure_sum / 3`).
- **Komunikat `ValueError` (Q1-66):** nazwa warstwy i indeks pary **od 0** (kolejność wejścia), np.
  `stratum 'k3', pair 5: non-integer value 117.33`.

### 13.17 Runda 24 — kodowanie genotypu w pomiarze bazy (R8-E, 2026-11-28)

- **Kodowanie:** `pair_strength`, `noise_level`, `noise_strength`, `calibrate_from_replicas`, `sigma_estimate`,
  `measure_source` przyjmują i tworzą genotypy **w kodowaniu przestrzeni**: `g.values[i] ∈ space.domains[i].values`
  (jak `SearchSpace.sample_uniform`, `context_lists` i `substrate.query`). Pętle po wartościach zmiennej idą po indeksach
  u ∈ range(k_i), ale do genotypu trafia `space.domains[i].values[u]`.
- **Poprawność komórki (G0-6):** reguła NB201 („ścieżka wejście–wyjście przez krawędzie różne od `'none'`”) stosowana do
  genotypu w kodowaniu wartości; przestrzenie bez komórki — bez ograniczenia. Domeny liczbowe (atrapy) zachowują się jak
  dotąd (wartość = indeks).
- **Runy (elympus, gate, adapter):** I1 sprawdza, w jakim kodowaniu genotypy trafiają do `is_valid` v005 w runach NB201
  i II-Plus, i zgłasza wynik (pytanie I1-…, bez obchodzenia).
- **Rozpoznanie komórki (Q1-67 (i)):** po domenach, jak `p3net.v005.common._is_cell_space`: `space.n ≥ 6` i każda
  z pierwszych 6 domen zawiera `'none'` [SPR `implementation/lib/src/p3net/v005/common.py:26-29`]; bez osobnego parametru.
- **Kolejność krawędzi (Q1-67 (ii)):** krawędź i łączy `CELL_EDGES[i]` = (0,1), (0,2), (1,2), (0,3), (1,3), (2,3)
  [SPR `common.py:22`; ta sama stała w `experiments/search_spaces/_cell_graph.py`, `nas_bench_201_genotype.py:85`].

### 13.18 Runda 26 — kodowanie w runach i rozliczenie zapytań (I1-17, 2026-11-29)

- **Stan [SPR]:** metody v005 / v006 działają na indeksach, harness i substrat na wartościach; kodek adaptera
  `_Codec.to_values` / `to_indices` (`implementation/experiments/methods/v005_adapter.py:61-70`); do `is_valid` v005
  w `elympus.py` / `gate.py` trafiają indeksy. Błąd R8-E dotyczył wyłącznie pomiaru bazy. Bez zmiany kodowania (I1-17 (c)).
- **~~W-H9~~ → W-H10 (nowa własność, test sesji 3; numer W-H9 zajęty przez I2-14, `v006-interfaces.md:480` — mój błąd, runda 27, Q3-49):** run `run_single_v006` na prawdziwej przestrzeni NB201 i II-Plus (atrapa
  substratu, konfiguracje przestrzeni v006): (a) substrat nie dostaje komórki bez ścieżki wejście–wyjście (NB201,
  G0-6); (b) liczba zapytań substratu = `evaluations_used` + `"v006"["shadow_evaluations"]` (rozliczenie zapytań poza
  budżetem, W-H4). Ramiona: V0, KG, KG-losowy; tryb cieni wg konfiguracji przestrzeni. Na II-Plus atrapa nie dała żadnej ewaluacji cieniowej — (b) sprawdza tam tylko brak zapytań spoza rozliczenia; ścieżka cienia sprawdzona na NB201 (49–230 cieni) [Q3-50 (a), runda 27].

### 13.19 Runda R9 — kalibracja n, c per cel, pomiar bazy NB201, cele NB201 (2026-11-29)

Źródła: rejestr G1 R9 (R9-A–R9-F, zapis 2026-11-29); decyzje autora z AskUserQuestion 2026-11-29: **c per cel**
i **jedna lista kontekstów, seed 6060** (wpis R9-G, R9-H do rejestru na „zapisz”); szkic `g6a/v006-g6a-round-r9-draft.md`;
SP2, G1-V15, A8-I, A4, D-G3, D-G4, D-G4a, D-G4d, R2-D6. Moduł oracle: osobna runda R10 (R9-F), nie tu.
Testy: autor testów 1 (I-D24, I-D25, część lib I-D27) i autor testów 3 (I-D26, część potoku I-D27).

**Stałe (`p3net.v006.measure_base`; decyzje w karcie, CLAUDE.md §4):**
`N_GRID_KAL = (2, 4, 8, 16, 32)` (R9-B); `C_GRID = tuple(i / 4 for i in range(33))` = 0; 0,25; …; 8 (R9-A; wartości
dokładne w arytmetyce binarnej); `JACCARD_MIN = 0.9` (G1-V15, „nasz wybór”); `BASE_CONTEXT_SEED = 6060`,
`N_CONTEXT_LIST = 64` (= 2 · max `N_GRID_KAL`; R9-H); `NB201_TARGET_SEEDS = tuple(range(182, 212))` (A8-I);
`NB201_GRAPH_REPLICA = 777` (D-G3; replika 2 = 888, `graph.NB201_NOISE_SEEDS`).

- **I-D25 — c per cel (R9-G; zmienia `measure_source`):** `measure_source(..., c: Mapping[int, float], ...)`: `c[k]`
  filtruje wyłącznie D_k (k ∈ {0, 1}), tak jak σ_k; `c` jako liczba (nie mapa) albo brak klucza 0 / 1 → `ValueError`
  („c per objective, R9-G”). Kalibracja c_k: `calibrate_from_replicas(f_rep1_k, f_rep2_k, space, contexts, sigma=σ_k,
  grid=C_GRID)` (I-D4 bez zmian); σ_k = `sigma_estimate` na konfiguracjach przebiegu D bez filtra (jak dziś).
  Manifest wyniku: dodatkowo `"c": {0: c_0, 1: c_1}`. Istniejące testy z `c` liczbowym aktualizuje autor testów 1.
- **I-D24 — kalibracja n (G1-V15, R9-B–R9-E):** `calibrate_n(substrates, space, *, target, contexts,
  n_grid=N_GRID_KAL, c_grid=C_GRID, q_grid=SELECTION_GRID) -> dict`; `substrates = {instance: (rep1, rep2)}`
  (obiekty z `query(genotype) -> (f1, f2)`); kolejność źródeł = kolejność mapy.
  1. `SOURCE_ONLY_GUARD(instance, target)` dla każdego źródła, zanim padnie jakiekolwiek zapytanie.
  2. `len(contexts) < 2 · max(n_grid)` → `ValueError`. Dla m ∈ {n, 2n : n ∈ n_grid} (rosnąco, bez powtórzeń)
     konteksty = `contexts[:m]` (prefiks jednej listy, SP2).
  3. Per (źródło, m, cel k): σ_k (jak w I-D25), c_k = kalibracja na `c_grid`; c_k = `None` → (źródło, m, k) „brak c”,
     bez D; inaczej D_k = `pair_strength(rep1_k, …, c=c_k, sigma=σ_k)` dla 15 par, P⁺_k = pary z D_k > 0,
     E_k(q) = `top_k_edges(D_k, q)` dla q ∈ q_grid.
  4. Porównanie (źródło, k, q) przy n **przechodzi** ⇔ c_k istnieje przy n i przy 2n, |P⁺_k(n)| > 0, |P⁺_k(2n)| > 0
     i J = |E_n ∩ E_2n| / |E_n ∪ E_2n| ≥ `JACCARD_MIN`. Przy pustym P⁺ albo braku c: J = `None`, porównanie nie przechodzi
     (R9-D; konwencji I1-08 tu nie używamy).
  5. n przechodzi ⇔ przechodzą wszystkie porównania (źródła × 2 cele × q_grid; dla NB201 2 × 2 × 6 = 24).
     `n_kal` = najmniejsze przechodzące n z n_grid. Brak → `n_kal = None` i WARNING w loggerze `p3net.v006`
     (stop do decyzji autora, R9-B; brak c przy n oznacza „n nie przechodzi”, R9-E).
  Wyjście: `{"n_kal", "n_grid", "c_grid", "jaccard_min", "passes": {n: bool}, "jaccard": {źródło: {k: {q: {n: J | None}}}},
  "per_source": {źródło: {m: {"c": {k: c | None}, "sigma": {k}, "p_plus": {k: int}, "edges": {k: {q: [[i, j], …]}}}}},
  "manifest": {"target", "sources", "context_seed", "context_generator", "n_contexts_list", "graph_replica"}}`.
  Klucze n / m / q / k jako `int` w pamięci (w pliku JSON jako tekst, jak w `targets_sha256`). Determinizm: te same
  wejścia → identyczne wyjście.
- **I-D26 — sterownik pomiaru bazy NB201 (`experiments/scripts/v006_measure_nb201_base.py`; implementuje I2):**
  - Tryby `calibrate` i `measure`; zawsze oba źródła `graph.NB201_SOURCES`, target `graph.NB201_TARGET`;
    substraty `NB201SourceSubstrate(dataset, seed=777)` (replika 1, grafu) i `seed=888` (replika 2);
    przestrzeń z `configs/search_spaces/nb201_source_<dataset>_v006.yaml`; konteksty
    `context_lists(space, N_CONTEXT_LIST, seed=BASE_CONTEXT_SEED)`.
  - Przed pierwszym zapytaniem: `stages.check_base_measurement({"instances": [oba źródła], "measured_at": teraz,
    "g6a_hash_at": None})`. ~~Niezatwierdzone zmiany w `implementation/`~~ → zmiany w `FRONT_CODE_DIRS` (§13.20, Q3-55) → odmowa (`source_commit` bez `-dirty`, jak
    strażnik frontów §13.11).
  - `calibrate` → `results/v006/base/n_kal__NB201.json` = wyjście I-D24 + `"source_commit"`. `n_kal = None` → plik
    zapisany, kod wyjścia ≠ 0.
  - `measure` → wymaga pliku `n_kal__NB201.json` z tego samego commitu i `n_kal` ≠ `None` (inaczej `ValueError`);
    per źródło `measure_source(…, contexts[:n_kal], c={k: c_k z pliku kalibracji przy m = n_kal})` →
    `results/v006/base/measure__NB201__<dataset>.json` (D, N, σ, c, manifest, `source_commit`). Następnie pliki baz
    pilotażowych EX2 / EX4 / EX5 (A10, „baza z drugiego źródła”): `base_strengths_path("NB201/cifar100")` ←
    `save_base_strengths(D z ImageNet16-120, target="NB201/cifar100", sources=["NB201/ImageNet16-120"], q_star=None,
    q_r_star=None)` i symetrycznie dla ImageNet16-120. Baza `NB201/cifar10-valid` (oba źródła, q\*) — poza R9 (po EX1).
  - Brak c dla któregokolwiek (źródło, cel) przy n_kal → `ValueError` (D-G4a; nie powinno wystąpić, bo n_kal
    przechodzi tylko z c).
  - Bez odczytu jakiejkolwiek instancji docelowej; bez walidacji filtra D-G15 (osobny krok analizy, poza R9).
- **I-D27 — cele NB201 (A8-I, R2-D6):**
  - lib (T1): `targets_from_traces(traces, *, budgets=TARGET_BUDGETS, seeds=V005_SEEDS)` — nowy parametr `seeds`;
    domyślne zachowanie bez zmian (62–91; istniejące testy W-D14 zielone); `seeds=NB201_TARGET_SEEDS` wymaga dokładnie
    seedów 182–211; komunikat błędu podaje oczekiwany zakres.
  - potok (T3): plan `configs/pipeline/v006-nb201-targets.yaml`: metoda `v005_p3_canonical` (kod metod = `c674c91e`
    co do AST, R2-D17), przestrzenie `v006_tgt__NB201-cifar100` i `v006_tgt__NB201-ImageNet16-120` (kopie
    `nb201_source_*_v006.yaml` z `item: TGT`, `source_seed: null`, R7-A), b = 350, seedy 182–211, 60 runów,
    run root ~~`<commit>-TGT`~~ `<commit>-tgt` (§13.20, Q3-53). Strażnik `stages.check_targets_manifest(m)` przyjmuje wyłącznie: metoda
    `v005_p3_canonical`, instancje = 2 źródła NB201, seedy 182–211, b = 350; cokolwiek innego → `ValueError`.
    Pozycja TGT **nie** należy do `ITEMS` (A11a: tylko ramiona toru G); `ITEMS` bez zmian.
  - skrypt `scripts/v006_nb201_targets.py`: `check_front_for_hash` obu frontów źródeł → `indicator_traces(history,
    space)` dla każdego runu (IGD+ względem frontu I-D23, `analysis_v006/traces.py`) → `targets_from_traces(…,
    seeds=NB201_TARGET_SEEDS)` → `results/v006/targets/targets__NB201_sources.json` z `"sha256"` (`targets_sha256`),
    `"seeds"`, `"source_commit"`, `"front_sha256"` obu frontów. Brakujący run albo duplikat (przestrzeń, seed) →
    `ValueError` z nazwą.
- **W (nowe):**
  - W-D21 (I-D24): n_kal = najmniejsze n spełniające kroki 4–5; konteksty m są prefiksem listy; puste P⁺ albo brak c →
    J = `None`, n nie przechodzi; brak przechodzącego n → `None` + WARNING; odmowa celu przed zapytaniem; determinizm.
  - W-D22 (I-D25): `c[k]` filtruje tylko D_k (zmiana c_1 nie zmienia D_0); liczba zamiast mapy → `ValueError`.
  - W-D23 (I-D26): odmowa przy drzewie `-dirty` i przy instancji spoza źródeł NB201; `measure` bez pliku n_kal z tego
    commitu → odmowa; plik bazy pilotażowej cifar100 zawiera D ImageNet16-120 i odwrotnie (`load_base_strengths`
    przechodzi); c w pomiarze = c z kalibracji przy m = n_kal.
  - W-D24 (I-D27): domyślne `seeds` = dotychczasowe zachowanie; strażnik celów odrzuca każde odstępstwo; cele z 60 runów
    na atrapie równe medianom policzonym ręcznie; `ITEMS` bez pozycji TGT.
- **Koszt (podawany osobno przed „uruchom”):** kalibracja n [SZACUNEK z D-G4c: 19–84 s na replikację przy n = 8–32 →
  ~20–40 min CPU na oba źródła; NIESPRAWDZONE na NB201]; cele: 60 runów ≈ 0,04 worker-h (A8-I, `g1:308`).
- **Kolejność po R9:** commit → przebudowa frontów NB201 (strażnik §13.11) → `calibrate` → `measure` → cele → EX2 / EX4.

### 13.20 Runda R9-1 — odpowiedzi na pytania autorów testów 1 i 3 (2026-11-29)

Pełne odpowiedzi: `g4/v006-g4-answers.md` runda 33. Zapis na polecenie autora „zapisz” (2026-11-29). Przy sprzeczności
z §13.19 obowiązuje §13.20.

- **`calibrate_n` (Q1-68):** sygnatura `calibrate_n(substrates, space, *, target, contexts, context_seed: int,
  graph_replica: int, n_grid=N_GRID_KAL, c_grid=C_GRID, q_grid=SELECTION_GRID) -> dict`; manifest: `context_seed`
  i `graph_replica` z argumentów, `n_contexts_list = len(contexts)`, `context_generator = CONTEXT_GENERATOR` (ta sama
  stała co `measure_source`). Sterownik I-D26 podaje `BASE_CONTEXT_SEED` i `NB201_GRAPH_REPLICA`.
- **Brak c w `per_source` (Q1-69):** `c[k] = None`, `sigma[k]` = σ_k (policzone), `p_plus[k] = None`,
  `edges[k] = None` (nie 0 i nie `[]` — te znaczą „D policzone, wszystkie pary zerowe”).
- **`targets_from_traces(seeds=…)` (Q1-70):** zamknięta lista: `V005_SEEDS` albo `NB201_TARGET_SEEDS`; inna wartość →
  `ValueError`; seedy śladów = dokładnie ten zbiór.
- **Sterownik pomiaru bazy (Q3-51, wariant (b)):** `calibrate_nb201(*, substrates=None, out_dir=BASE_DIR,
  repo=REPO_ROOT) -> Path`, `measure_nb201(*, substrates=None, out_dir=BASE_DIR, repo=REPO_ROOT) -> list[Path]`,
  cienki `main(argv)` (`calibrate` | `measure`); `substrates=None` → `{ds: (NB201SourceSubstrate(ds, seed=777),
  NB201SourceSubstrate(ds, seed=888))}`; bazy pilotażowe przez `base_strengths_path(..., root=out_dir)` (wzór
  `build_source_front(..., out_dir=, repo=)`, Q3-44; brak zapisu poza `out_dir`).
- **Manifest celów (Q3-52 (a)):** pola `method`, `instances`, `seeds`, `b`.
- **Run root TGT (Q3-53):** ~~`<commit>-TGT`~~ → `<commit>-tgt`; `RUN_ROOT_ITEMS` + `"tgt"`; w konfiguracji przestrzeni
  `item: TGT` (jak `EX1` → `ex1`, `stages.py:322`).
- **Skrypt celów (Q3-54 (a)):** `build_nb201_targets(run_root, *, front_dir=FRONT_DIR, out_dir=TARGETS_DIR,
  repo=REPO_ROOT) -> Path` + `main(argv)`.
- **`-dirty` w I-D26 (Q3-55 (a)):** ~~„niezatwierdzone zmiany w `implementation/`”~~ → zmiany w `FRONT_CODE_DIRS`
  (4 katalogi §13.11), ten sam pomocnik `source_commit(repo)`; zmiana poza nimi nie daje odmowy.
- **Uwaga do testów (bez zmiany kontraktu):** filtr B działa tylko przy zmianie znaku (`graph.py:178`), więc
  na funkcji addytywnej `c` nie jest używane — `test_R8_E_measure_source_additive_gives_zero_d` nie sprawdza formy c
  (sprawdzają ją testy W-D22). Przekroczenie ~30 s na plik T3 dopuszczalne; odniesienie `calibrate_n` raz (fixture modułu).

- **Klucze `substrates` w I-D26 (Q3-56 (a), runda 34, zapis 2026-11-29):** `calibrate_nb201` i `measure_nb201`
  przyjmują `substrates` wyłącznie z kluczami dokładnie {`cifar100`, `ImageNet16-120`}; klucz brakujący albo
  nadmiarowy (np. `cifar10-valid`) → `ValueError` przed pierwszym zapytaniem (W-D23 (a); bez cichego pomijania).

### 13.21 Runda R9-1 (implementacja) — odpowiedzi na I2-29–I2-34 (2026-11-30)

Pełne odpowiedzi: `g4/v006-g4-answers.md` runda 35. Zapis na polecenie autora „zapisz” (2026-11-30). Przy sprzeczności
z §13.19 i §13.20 obowiązuje §13.21.

- **Konfiguracje źródeł NB201 (I2-29):** 12 plików: dotychczasowe 10 + `v006_tgt__NB201-cifar100`
  i `v006_tgt__NB201-ImageNet16-120`.
- **Run TGT w `run_item` (I2-30 (a)):** `item: TGT` przyjęte tylko, gdy metoda = `v005_p3_canonical`, instancja ∈ źródła
  NB201, seed ∈ 182–211, b = 350, bez `fold`; inaczej `ValueError`.
- **Pliki runów celów (I2-31 (a)):** wszystkie `*.json` pod run rootem z `search_space` ∈ `v006_tgt__*`, z pominięciem
  `quarantine/`; plik TGT z inną metodą, innym b albo seedem spoza 182–211 → `ValueError`; pozostałe pliki JSON ignorowane.
- **`front_sha256` (I2-32):** mapa `{instancja: sha256}` dla obu źródeł.
- **Szczegóły I2-33:** pkt 1 (format `measure__NB201__<dataset>.json`), 2 (przestrzeń z `nb201_source_cifar100_v006.yaml`
  dla obu źródeł), 3 (kolejność strażników) i 5 (`workers: 6`, bez `checks`) przyjęte. **Pkt 4 zmieniony:**
  `build_nb201_targets` odmawia (`ValueError`) przy `source_commit(repo)` z `-dirty`, przed odczytem frontów i śladów;
  pliku celów nie zapisuje (hash celów wchodzi do manifestu G6a).
- **W-H9 (I2-34, R9-I):** dla `scripts`, `substrates`, `methods`, `configs`, `measurement`, `analysis_v005`
  w `implementation/experiments/`: żaden plik istniejący w commicie `f6925d70b` nie jest zmieniony ani usunięty w drzewie
  roboczym względem tego commitu. Pliki nowsze nie podlegają.

### 13.22 Kalibracja c i konteksty bazy (R11; 2026-11-30)

Zapis na polecenie autora „zapisz wszystko” (2026-11-30); decyzje autora do propozycji: R11-D–R11-J (rejestr). Przy sprzeczności
z §13.19–13.21 obowiązuje §13.22. Reguła wyniku D-G4c (R11-C) jest w skrypcie D-G4c, nie w bibliotece.

**Stałe (`p3net.v006.measure_base`):** `C_QUANTILE = 0.99`, `C_STEP = 0.25` (R11-A), `N_CONTEXT_JAHS = 64`,
`JAHS_CONTEXT_SEED = 6061`, `NHB_CONTEXT_SEED = 6062` (R11-H), `N_BUD_MIN = 4` (R11-B). Usunięte z kodu (R11-E): `N_GRID_KAL`,
`C_GRID`, `JACCARD_MIN`, `N_CONTEXT_LIST`, `BASE_CONTEXT_SEED` oraz `graph.CALIBRATION_ALPHA`.

- **I-D31 — `graph.calibrate_c_quantile(f_rep1, f_rep2, space, contexts, *, sigma, quantile=0.99, step=0.25) -> float`**
  (R11-A, R11-G). `contexts` = lista albo mapa `{(i, j): lista}` jak w I-D33.
  1. e(x) = (f_rep1(x) − f_rep2(x)) / √2.
  2. Przypadki: wszystkie pary (i, j) razem, oba kierunki a ← b, pary wartości (u, w) zmiennej a i (b, b′) zmiennej b, konteksty;
     przypadek z niepoprawną komórką pominięty (jak D). Przypadek wchodzi, gdy zmienia się znak (sign(e_u,b − e_w,b) ≠
     sign(e_u,b′ − e_w,b′)); wartość x = |Δe| / (2σ), Δe jak w D-G4.
  3. σ = 0 albo brak przypadków → `0.0`. Inaczej q = `numpy.quantile(x, quantile, method="linear")` i c = ⌈q / step − 1e−12⌉ · step.
     Bez górnego limitu; zawsze liczba (reguła „brak c” D-G4a dla kalibracji odpada).
- **I-D32 — `graph.pair_contexts(space, i, j) -> list[Genotype]`** (R11-B): wszystkie ustawienia pozostałych zmiennych, zmienne i, j
  na pierwszej wartości domeny, porządek leksykograficzny, bez powtórzeń (NB201: 625; FCNet: 1 728–15 552 na parę).
- **I-D33 — `measure_source(..., contexts, *, c, ...)`** (R11-D, R11-B): `contexts` = lista (JAHS, NHB) albo mapa
  `{(i, j): lista}` z kluczami = wszystkie pary (tablice); brak pary albo obca para → `ValueError` przed zapytaniem. `c` pozostaje
  mapą `{0: c_0, 1: c_1}` (R9-G, W-D22 bez zmian); c liczy osobno `calibrate_c_quantile` i nie jest liczone w `measure_source`.
  Manifest: `"context_mode": "all" | "sampled"`, `"n_contexts"` (liczba albo mapa par).
- **I-D34 — wspólny rdzeń** (R11-J): `_measure_core(rep1, rep2, space, contexts, c)` bez strażnika; `measure_source` =
  `SOURCE_ONLY_GUARD` + rdzeń + manifest. Z rdzenia skorzysta moduł oracle (§13.23).
- **I-D35 — sterownik NB201** (`v006_measure_nb201_base.py`): tryb `calibrate` i plik `n_kal__NB201.json` nie są używane
  (tryb usunięty; plik zostaje jako ślad zatrzymanej kalibracji, R9-B). `measure`: konteksty `pair_contexts`; per źródło
  c_k = `calibrate_c_quantile` (repliki 777 / 888, k ∈ {0, 1}) i `measure_source` z tym c; odmowa `-dirty`, klucze `substrates`,
  `check_base_measurement`, bazy pilotażowe i pliki `measure__NB201__<dataset>.json` jak w I-D26; plik zyskuje `"c_quantile"`
  ~~i `"n_noise_cases"`~~ (usunięte, Q3-59, 2026-11-30).
- **I-D36 — reguła n dla NHB** (`stages.n_contexts_nhb(total_ms, count, *, budget_gpu_h, s_tr=2, per_context=417) -> int | None`):
  n_bud = ⌊B_ms · count / (417 · s_tr · total_ms)⌋ jak SP2, w ułamkach dokładnych; n = n_bud, **bez limitu** (R11-F). `count = 0`,
  `total_ms = 0` albo n_bud < `N_BUD_MIN` → `None` (stop do autora).
- **JAHS:** `context_lists(space, 64, seed=6061)`, pomiar po G6a (A4 bez zmian). **NHB:** `context_lists(space, n_bud, seed=6062)`.
  **FCNet:** `pair_contexts`, c per fold jak D-G4b / D-G4e (inną regułą); koszt zmierzony przed „uruchom”; > 3 h na źródło → powrót do
  autora. Sterowniki JAHS i FCNet: osobna runda (§13.25).
- **Stary kod (R11-E):** usunąć z biblioteki `calibrate_c`, `calibrate_from_replicas`, `calibrate_n` i ich testy; `noise_strength`,
  `noise_level`, `sigma_estimate`, `calibration_plan`, `reference_graph` zostają. Skrypt D-G4c (dawna reguła) i skrypt diagnozy
  `nb201_noise_diag.py` odtwarzalne tylko z commitów `f39a5b191` / `3568b9627`; nowy skrypt D-G4c: po implementacji.
- **W (nowe):**
  - W-D25 (I-D31): kwantyl ręczny na małym przykładzie; zaokrąglenie w górę; σ = 0 → 0; brak zmian znaku → 0; oba kierunki wchodzą;
    kontrola negatywna: kwantyl z przypadkami bez zmiany znaku daje inny wynik.
  - W-D26 (I-D32): 625 kontekstów na parę NB201 bez powtórzeń; i, j na pierwszej wartości; D z `pair_contexts` = D z całej siatki
    15 625 ustawień (powtórzenia nie zmieniają wyniku).
  - W-D27 (I-D33): mapa i lista dają to samo przy tych samych kontekstach; brak pary w mapie → odmowa; `c[k]` filtruje tylko D_k
    (W-D22); odmowa celu przed pierwszym zapytaniem; kod `measure_source` nie wywołuje kalibracji.
  - W-D28 (I-D35): `measure` bez pliku n_kal; tryb `calibrate` nie istnieje; odmowa `-dirty`; baza cifar100 zawiera D ImageNet16-120
    i odwrotnie; c_k z `calibrate_c_quantile` na tych samych kontekstach co D.
  - W-D29 (I-D36): n_bud dokładne; < 4 → `None`; `count = 0` → `None`; większy budżet nie obniża n; brak limitu górnego.
- **Zastępuje:** W-D21, W-D23 (części o n_kal i trybie `calibrate`), W-G7, W-G7a, I-D24, kalibrację c w I-D25; R9-B–R9-E w kodzie.
  Bez zmian: W-D22, jednostki (zbiór, seed) kalibracji rozłączne z walidacją (Q1-29), D-G4b, D-G4d, D-G4e, D-G15, D-G16.
- **Claim C-V03** (reguła „≤ 5 % par”): do przepisania razem z testami; do tego czasu niezmieniony.
- **Koszt:** pomiar bazy NB201 ok. 20 min [SZACUNEK]; FCNet ok. 33 mln odczytów celu na przebieg D [MÓJ RACHUNEK], ok. 7 przebiegów na
  źródło [SZACUNEK]; czas NIESPRAWDZONY.

**Doprecyzowania R11-1 / R11-2 (decyzje autora 2026-11-30, AskUserQuestion; przy sprzeczności z tekstem wyżej obowiązują one):**

- Q1-71: `calibrate_c_quantile` odmawia mapy z brakującą albo obcą parą (`ValueError` przed zapytaniem) jak `measure_source`.
- Q1-72: porządek leksykograficzny w `pair_contexts` po pozycji wartości w domenie (ostatnia zmienna najszybciej).
- Q1-73: `context_mode` wynika z postaci `contexts`: lista → `"sampled"`, mapa → `"all"`.
- Q1-74, Q3-61: `n_contexts` przy mapie = lista `[[i, j, liczba], …]` posortowana po (i, j); przy liście liczba.
- Q1-75: `_measure_core` w `measure_base`, wynik = mapa z kluczami `"D"`, `"N"`, `"sigma"`.
- Q1-76: mapa z liczbowym `context_seed` → `ValueError`; lista z `context_seed = None` → `ValueError`; oba przed pierwszym
  zapytaniem. Przy mapie w manifeście `context_seed = None` i `context_generator = None`.
- Q3-57: σ_k dla `calibrate_c_quantile` = σ_k z tego samego przebiegu D bez filtra co w `measure_source` (na tych samych kontekstach).
- Q3-58: `"c_quantile"` = 0,99 (rząd). Q3-59: pole `"n_noise_cases"` usunięte. Q3-60: `budget_gpu_h` jako liczba dziesiętna
  (`Fraction(str(x))`). Odmowa `main(["calibrate"])` = `ValueError` albo kod wyjścia ≠ 0.
- **I1-18 (b), decyzja autora 2026-11-30:** mapa z pustą listą dla którejkolwiek pary → `ValueError` przed zapytaniem
  (`contexts_by_pair`; W-D27; runda R13). Zdejmuje `# OPEN I1-18`.

### 13.23 Moduł oracle (R10; R12-A; 2026-11-30)

Zapis na polecenie autora „zapisz” (2026-11-30); decyzje autora: R12-A i rejestr R12-C. Interfejs wspólny z §13.22 (I-D34).

- **I-D37 — `p3net.v006.oracle.measure_oracle(rep1, rep2, space, contexts, *, c, instance, replicas, context_seed, measured_at,
  g6b_hash_at=None) -> dict`** = `_measure_core` + strażnik; bez `SOURCE_ONLY_GUARD`. Strażnik przed pierwszym zapytaniem:
  (1) instancja spoza `KNOWN_INSTANCES` albo ~~z `EXCLUDED_EVERYWHERE` (np. `NB201/cifar10`)~~ → równa `NB201/cifar10` → `ValueError`
  (poprawka 2026-12-01, Q1-79: `EXCLUDED_EVERYWHERE` zawiera też NHB-II i II-Plus, gdzie oracle jest dozwolony po G6b, A7); (2) źródła NB201
  (cifar100, ImageNet16-120) → zawsze; (3) pozostałe znane instancje → tylko z `g6b_hash_at` i `measured_at` później niż hash
  (`stages._time`), inaczej `ValueError`. Wyjście jak `measure_source` z `"oracle": true`.
- **I-D38 — plik:** katalog `results/v006/oracle/` (nie `base/`: katalog bazy jest zamrażany na G6b), plik `oracle__<instancja>.json`;
  `save_oracle_strengths` / `load_oracle_strengths` w `p3net.v006.oracle`; pola `"oracle": true`, `"target"`, `"strengths"`,
  `"strengths_hash"`, `"q_star"`, manifest. Istniejące `save_base_strengths` / `load_base_strengths` bez zmian (dalej odrzucają źródło
  równe celowi).
- **I-D39 — odczyt:** `oracle-KG` czyta wyłącznie plik oracle (`_strengths_file` i adapter przez `load_oracle_strengths`); każde inne
  ramię odrzuca plik z flagą, oracle-KG odrzuca plik bez flagi (I-D2 bez zmian). Zamyka `OPEN I2-25`.
- **I-D40 — q:** `q_star` pliku oracle = `q_star` głównej bazy tego celu (G1-O10).
- **R12-C — decyzje autora 2026-11-30:**
  - EX5: bazy pilotażowe (`measure_nb201`) zapisują `q_star = q_r_star = 30` (wybór autora kart: 30; EX5 zwraca tylko pass/fail, EX2 / EX4
    nadpisują q przez `params.q`). Powód [SPR, `arms.py` `_kg_graph`]: przy `q_star = None` ramiona z grafem w EX5 mają pusty graf (= V0).
    Zastępuje `q_star = q_r_star = None` z I-D26; test `test_v006_r9.py` (asercja `is None`) do zmiany przez autora testów 3.
  - c dla oracle: z szumu samej instancji docelowej (jak NB201 c_A / c_B); σ i c jak D-G4f.
  - Konteksty na celach: NB201 i FCNet wszystkie na parę; JAHS 64 (seed 6061); NHB-II wszystkie (tablica); II-Plus 28 par, 64 konteksty
    (seed 6063, wybór autora kart; zamiast przykładowych 8, A7).
  - Repliki: NB201 777 / 888; FCNet A / B; NHB-II: seedy `seeds[0]` i `seeds[1]` API [SPR, `nashpobench2api/api.py:42-50, 122-165`:
    klucz tabeli zawiera seed; domyślnie `seeds[0]`; wartości seedów nieczytane]; JAHS i II-Plus bez drugiej repliki → σ = 0, c = 0
    (II-Plus: surogat uczony na średniej z 3 seedów, karta N-1 s. 5–6).
- **W:** W-D30 (I-D37): odmowa celu przed G6b i przed zapytaniem; źródła NB201 bez hasha; `cifar10` zawsze; `measured_at` nie później niż
  hash → odmowa; D, N, σ na cifar100 = `measure_source` przy tych samych wejściach. W-D31 (I-D38): zapis i odczyt; zła suma → odmowa;
  plik oracle nie przechodzi przez `load_base_strengths`. W-D32 (I-D39, I-D40): oracle-KG czyta tylko plik oracle, KG odmawia;
  `q_star` przepisany z bazy celu. W-D33 (R12-C): bazy pilotażowe mają `q_star = q_r_star = 30`, KG w EX5 ma niepusty graf przy P⁺ > 0.

### 13.24 Q-3 na NAS-HPO-Bench-II-Plus (R12-B; 2026-11-30)

Zapis na polecenie autora „zapisz” (2026-11-30); rejestr R12-B, R12-D.

- **I-D41 — metoda:** `configs/methods/v006_p3net_gate_q.yaml` (`method: v006_p3net_gate_q`); adapter `methods/v006_gate_adapter.py`
  opakowuje `P3NetQuantileGate` kodekiem `_Codec` z `v005_adapter`; `run_experiment_v006` rozpoznaje tę metodę obok `V006_METHODS`.
  Ramiona toru G, `ITEMS` i A11a bez zmian; `gate.py` bez zmian.
- **I-D42 — plany:** `configs/pipeline/v006-q3-iiplus.yaml`: 1 metoda × `nas_hpo_bench_ii_plus_v006` × b ∈ {50, 100, 200, 350} × seedy 62–91
  = 120 runów, run root `<commit>-q3`, `RUN_ROOT_ITEMS` + `"q3"`. `configs/pipeline/v006-q3-spaces9.yaml`: ta sama metoda na 9 przestrzeniach
  v005 (1 080 runów, seedy 62–91, S19). Plan N-5 bajtowo bez zmian.
- **I-D43 — koszt R3-Q3:** konfiguracje `q3cost__*` (źródła NB201 cifar100, ImageNet16-120; b = 350; seedy 31–33; 6 runów), pozycja
  `Q3COST` z własnym strażnikiem (`stages.check_q3cost_manifest`): tylko ta metoda, te instancje i seedy; raport: `item`, `runs`,
  `failures`, `seconds_total` (bez wartości celów). Przed N-4; nie należy do A11a.
- **I-D44 — zapis:** rekord runu ma `stop_reason` (`budget` / `exploration_collapse`), liczbę ewaluacji i przeuczeń surogatu; run krótszy
  niż b z `exploration_collapse` zostaje w siatce z tym samym formatem (R12-D).
- **R12-D — decyzje autora 2026-11-30:** R3-Q3 = b = 350, 2 źródła × 3 seedy; zgodność `is_valid` v005 na II-Plus sprawdzają testy W przed
  kodem, rozbieżność → stop do autora; `exploration_collapse` = własność metody, nie awaria.
- **W:** W-D34 (I-D41): metoda budowana na II-Plus i NB201; kodek indeksy ↔ wartości; komórki niepoprawne nie kosztują ewaluacji; run
  deterministyczny przy seedzie. W-D35 (I-D42): 120 i 1 080 pozycji, seedy 62–91, plan N-5 niezmieniony (bajtowo). W-D36 (I-D43): odmowa
  innej metody / instancji / seeda; raport ma dokładnie 4 pola. W-D37 (I-D44): `stop_reason` w rekordzie; `exploration_collapse` nie jest
  liczony jako awaria.

**Doprecyzowania R13 (decyzje autora 2026-11-30 / 2026-12-01; przy sprzeczności z §13.22–13.24 obowiązują one):**

- Q1-77, Q3-62: `save_oracle_strengths(base_strengths, path, *, target, q_star, manifest)`; `load_oracle_strengths(path, *, target)` →
  `{"base_strengths", "q_star"}`; plik `oracle__<przestrzeń>__<zbiór>.json`; katalog wybiera wywołujący.
- Q1-78: `strengths_hash` obejmuje `q_star` (jak w bazie); `load_base_strengths` na pliku oracle → `ValueError`; plik bazy z dopisanym
  `"oracle": true` → `load_oracle_strengths` odmawia (zła suma).
- Q1-79: zawsze wykluczone tylko `NB201/cifar10`; NHB-II i II-Plus przed G6b odmowa, po G6b wolno.
- Q1-80: odmowy kontekstów i `context_seed` jak w `measure_source`; manifest oracle: `target`, `measured_at`, `g6b_hash_at`; brak drugiej
  repliki: wywołujący podaje `rep2 = rep1` (σ = 0).
- Q3-63: `run_single_v006(..., oracle_dir=None)`; domyślnie `ORACLE_DIR = results/v006/oracle`.
- Q3-64: dwa testy zmienione przez autora testów 3 (`v006_p3net_gate_q.yaml` poza regułą `V006_METHODS`; 14 konfiguracji źródeł NB201).
- Q3-65: `v006-q3-spaces9.yaml` używa konfiguracji `*_v005` (te same przestrzenie co rekordy v005); run root `<commit>-q3s9`.
- Q3-66: manifest Q3COST: `method`, `instances`, `seeds`, `b`; raport `closed_report("Q3COST", …)`: `item`, `runs`, `failures`, `seconds_total`;
  run root `<commit>-q3cost`. `RUN_ROOT_ITEMS` + `"q3"`, `"q3s9"`, `"q3cost"`.
- Q3-67: `"v006"["surrogate_fits"]`. Q3-68: awaria = wyjątek potoku; `exploration_collapse` nie jest awarią.
- **Pamięć jobu bazy NB201** (§13.22 I-D35): przy `substrates=None` sterownik tworzy jedną instancję API `nats_bench` (po strażnikach)
  i przekazuje ją jako `api=` do wszystkich czterech `NB201SourceSubstrate`; W-D28.
- **I2-35:** plik `measure__NB201__<dataset>.json` nie ma pola `n_kal`.
- R12-D, warunek stopu: `is_valid` v005 zgodne na wszystkich 4 096 komórkach II-Plus (test `test_W_D34_v005_is_valid_agrees_on_iiplus`,
  przechodzi 2026-12-01 [SPR]).
- **I2-36 (b), decyzja autora 2026-12-01 (uzupełnia I-D44, W-D37):** rekord runu bramki `"v006"` zawiera dodatkowo `gate_passed`,
  `gate_rejected`, `gate_real_evaluations` (liczniki kroków bramki) i `alpha_trace` (α po każdej iteracji). Nazwy pól: wybór autora kart.
  Pełnych zdarzeń kroków (`reference_log_preds`) rekord nie zawiera.
- **I1-19 (b), decyzja autora 2026-12-01 (uzupełnia §13.23, A7):** oracle na II-Plus mierzony na podprzestrzeni 8 zmiennych (28 par); wartości
  pozostałych zmiennych [otwarte], do ustalenia przed kodem oracle II-Plus (po G6b). Zdejmuje `# OPEN I1-19` w rundzie oracle II-Plus.
- **Q3COST:** plan potoku `configs/pipeline/v006-q3cost.yaml` (6 runów, nazwa: wybór autora kart); pozostałe jak I-D43.

### 13.25 R14: raporty EX2–EX4, zgodność f2, cele v005, składanie baz (S5, S7–S11; 2026-12-01)

Zapis na polecenie autora „zapisz” (2026-12-01); decyzje autora: rejestr R13-A–R13-D. Pilotaż źródeł, nie analizy potwierdzające. Nowy moduł
`p3net.v006.pilot_stats` (lib), skrypty w `experiments/scripts` i `analysis_v006`. Logi surowe zapisane raz, atomowo, zamknięte do G6b (A10, X2).

- **I-D45 — `pilot_stats.a10_interval(pairs_by_source, *, boot_indices) -> dict`** (S7; A10, aneks 3 §3 kroki 1–9). Wejście: `{źródło: [(a_i, b_i), …]}`
  (miary całkowite, ten sam seed i), dwa źródła; `boot_indices` = `{źródło: tablica (4 000, n_S)}` indeksów par. Wyjście: `{"status", "theta", "L", "U",
  "valid_share", "n_clipped"}`; `status` ∈ {`ok`, `boundary`, `undetermined`}. Kroki: n_S < 3 albo miara stała w którymkolwiek ramieniu źródła → `undetermined`
  (drugie źródło nie zastępuje); ρ̂ = Spearman z midrangami, ±1 rozpoznawane dokładnie z rang; θ̂ = średnia z dwóch źródeł; oba ±1 tego samego znaku → `boundary`, L = U = θ̂;
  replikacja ważna, gdy ρ̂\* istnieje w obu źródłach; < 95 % ważnych → `undetermined`; |θ̂\*| ≥ 1 − 10⁻⁶ jawnie obcinane przed atanh; SE\* = odchylenie standardowe
  (ddof = 1 [wybór autora kart: aneks mówi „odchylenie standardowe”, do potwierdzenia testem z tabelą]) atanh(θ̂\*) po ważnych; SE\* = 0 → `undetermined`;
  L, U = tanh(atanh(θ̂) ∓ 1,645·SE\*).
- **I-D46 — `a10_zone(result) -> str`, `worst_zone(zones) -> str`:** z L, U: W gdy L ≥ 0,5; P gdy L < 0,5 ≤ U; N gdy 0 ≤ U < 0,5; A gdy U < 0; `undetermined` → "undetermined".
  Kolejność najgorsza A < undetermined < N < P < W. Kod **nie** liczy MDE (aneks 2 §6.3: wartości zachowawcze 0,080 / 0,102 to stały tekst; R13-D). `boundary` ±1 → W / A.
- **I-D47 — strumienie A10:** `A10_STREAM_IDS = {("KG-V0", 10): 0, ("KG-V0", 30): 1, ("KG-KG-random", 10): 2, ("KG-KG-random", 30): 3}`; indeksy z
  `default_rng([20261122, 730, id])`, seedy losowane w obrębie źródła, kolejność źródeł: NB201/cifar100, NB201/ImageNet16-120 (R13-A).
- **I-D48 — `analysis_v006/ex2_report.py`** (S7): `ex2_report(run_root, *, targets_file, out_dir, log_path) -> dict`. Wejście: tylko rekordy EX2 (V0, KG i KG-losowy przy q 10 / 30;
  2 źródła; seedy 31–45; b = 100; inne → `ValueError`, w tym brak runu). Miara: `main_measure_sum(traces, targets, horizon=100)` z celami @50 / @75 / @100 z
  `targets__NB201_sources.json` (101 = brak; aneks 2 §6.1). Kontrasty `KG-V0`, `KG-KG-random` (`A10_CONTRASTS`); dla każdego q: przedział, strefa; strefa kontrastu = najgorsza po q.
  B̄(q) = średnia z dwóch źródeł (1 − s²) w ułamkach dokładnych dla KG-V0, s = udział par o identycznej mierze; B̄\* = min po q. Wyjście przez `closed_report("EX2", …)` (5 pól);
  surowy log (per kontrast, źródło i q: ρ̂, s, h, liczba par; zbiorczo θ̂, L, U, status, valid_share, n_clipped) tylko do `log_path`, odmowa nadpisania, suma SHA-256 w raporcie.
  stdout, stderr i pliki pośrednie bez wartości per q.
- **I-D49 — `analysis_v006/ex3_report.py`** (S8): runy V0 EX2 (te same pliki), miara (m₁, m₂, m₃) = budżet do celu @50 / @75 / @100 (101 = brak); `stats.y_pilot(…)`; wyjście:
  `{"Y_A", "Y_B"}` (liczba albo null), bez nowych runów; odmowa innych runów.
- **I-D50 — `pilot_stats.fihc2_end(mechanism_log) -> int | None`** i **`ex4_rows(…)`** (S9; R13-B): e_i = liczba zdarzeń `evaluation` przed pierwszym zdarzeniem po
  `oneoverx_call(call_no = 2)`, które jest `evaluation` ze źródłem `mixing` albo `init`, albo `oneoverx_call(call_no = 3)`; brak `oneoverx_call(call_no = 2)` albo
  takiego zdarzenia → `None` (w `ex4_rows` zastępowane przez 350). M = `main_measure_sum` (cele @100 / @200 / @350, brak = 351); wszystko w ułamkach dokładnych (3M); D_i = max(M^V0_i − e_i, 0),
  s = Σ(M^V0_i − M^KG_i) / ΣD_i (`None`, gdy ΣD_i = 0); T_q, V_{S,q} z A1 kroki 1–2 (ta sama implementacja co `stats`); Moc przez `stats.power_class(…, n_pilot=15)`.
- **I-D51 — `analysis_v006/ex4_report.py`:** rekordy EX4 (seedy 46–60, b = 350) → `closed_report("EX4", …)` (4 pola); s, s^los i wartości per q tylko w zamkniętym logu; odmowa, gdy
  w manifeście `b_class != "b-1"` (A11a, EX4). Wejście nie czyta logów EX2, EX3 ani EX5.
- **I-D52 — `pilot_stats.f2_agreement(measure_files, *, q_grid=SELECTION_GRID) -> dict`** (S10; R2-D18): z `measure__NB201__cifar100.json` i `measure__NB201__ImageNet16-120.json` per q:
  zbiory krawędzi top-q D f2, rozmiary, część wspólna, Jaccard, Kuncheva (równe rozmiary, inaczej „unequal”); opisowo, bez progu. Inny plik (instancja docelowa, brak `source_commit`) → `ValueError`.
- **I-D53 — `scripts/v006_targets_v005.py`** (S11; R4 S16, P11): `targets_from_v005` na 9 przestrzeniach (budżety 50 / 75 / 100 / 200 / 350, seedy 62–91, rekordy `c674c91e`, odczyt tylko z
  zamkniętej listy) → `results/v006/targets/targets__v005.json` z `sha256`, listą plików rekordów i ich sumami, `source_commit`; odmowa `-dirty`, brakujących seedów, rekordów spoza listy.
- **I-D54a — `p3net.v006.base_build.build_target_files(measure_dir, out_dir, *, target, fold=None, …)`** (S5; D-G6, D-G10, I-D8): `combine_sources` (średnia D) ze źródeł celu wg „Źródło → cel”;
  główna baza celu `q_star = q_r_star = None` (przed EX1); fold (T, S): źródła bez S i T; nie czyta instancji docelowej ani `EXCLUDED_EVERYWHERE` (NB201: cele NB201 / cifar10-valid z dwóch
  źródeł; fold NB201 = jedno źródło); II-Plus z krawędzią z definicji poza P⁺ (R3-N6). Katalog zamrożony → odmowa (`FROZEN_MARKER`). W R14 tylko NB201, pozostałe przestrzenie po G6a (S1, S2, S4).
- **W:** W-D38: 12 przypadków brzegowych z aneksu 3 §3 (status i strefa); ρ̂ = ±1 z rang; żadne źródło nie pomijane; test zgodności θ̂, L, U z niezależną referencją na losowych danych. W-D39:
  kolejność stref, „najgorsza po q”, raport EX2 = 5 pól; zamiana etykiet q nie zmienia raportu; dwa logi o tych samych strefach najgorszych, B̄\* i liczbach → bajtowo identyczny raport (niezmienniczość).
  W-D40: odmowa rekordów spoza EX2; log zapisany raz, odmowa nadpisania; brak wartości per q na stdout / stderr. W-D41: Y zgodne z `y_pilot`; odmowa innych runów. W-D42: `fihc2_end` na sztucznych logach
  (bez call 2, mixing, init, call 3, wynik z pamięci bez zdarzenia); s, V ręcznie; `power_low` przy SE_d = 0 i braku ΣD_i; raport EX4 = 4 pola. W-D43: odmowa plików docelowych. W-D44: cele v005 na
  atrapie rekordów; nic nie trafia na stdout. W-D45: żadna wartość z instancji docelowej; hash pliku zgodny; wpisy `calibration_plan()` pokryte; zamrożenie → odmowa.

**Selekcja EX1 (R13-C):** identyczny graf (ten sam hash) wykonywany raz na run; pozostałe q dostają kopię rekordu z polem `copied_from_q`; raport podaje osobno wykonane i skopiowane. Zmienia plan `v006-selection.yaml`
i strażnik liczby runów (A11a EX1 7 200) → runda R17 (S6).

### 13.27 R16: treningi GPU (A5, G1-15) i baza NHB (S3, S4; 2026-12-01)

Zapis na polecenie autora („A4, A5, A6”, 2026-12-01); decyzje autora R13-E (podział, seedy, f2, pody). §13.26 (R15) zapisany po odpowiedziach autora. Nowy kod
**poza `implementation/lib` i `implementation/experiments/scripts`** (`implementation/experiments/train_nhb/`, jak `scripts/retrain_v005.py` bez importu projektu), żeby nie
zatrzymywać strażnika `-dirty`; agent nie loguje się do RunPod i nie uruchamia treningów, pody uruchamia autor.

- **I-D62 — `train_nhb/train_one.py`:** `train_one(config, *, data_dir, seed, device, out_dir) -> dict`: CIFAR-100, protokół NAS-HPO-Bench-II (`retrain_v005.py`: skeleton nasbench201like, xautodl
  TinyNetwork, C = 16, N = 5; SGD, momentum 0,9, Nesterov, WD 5·10⁻⁴, CosineAnnealingLR T_max = 12 na epokę, 12 epok, cross-entropy; augmentacja (crop 32 z marginesem 4, flip) także w walidacji, test bez);
  podział 25 000 / 25 000 z treningu CIFAR-100, indeksy stałe z pliku `train_nhb/cifar100_split.json` (seed zapisany w pliku, R13-E); LR ∈ {0,003125; …; 0,4}, batch ∈ {16, …, 512} (siatka
  NHB-II); seed ∈ {222, 555}. Wynik na trening (JSON, atomowo, nazwa = SHA-256 konfiguracji i seedu, pominięcie gdy istnieje i kompletny): `f1` = 100 − dokładność walidacji po 12 epokach, `f2` =
  `total_trainval_time` (trening + walidacja, 12 epok; R13-E), dokładność testu, czas per epoka, sprzęt, sterownik, wersje torch / CUDA, wersja kodu.
- **I-D63 — `train_nhb/plan.py`:** `plan_trainings(contexts, *, seeds) -> list[dict]`: dla każdego kontekstu konfiguracje pomiaru D (pełne siatki 28 par przez punkt bazowy; 417 na kontekst i seed
  przed usunięciem powtórzeń między kontekstami); lista posortowana, z sumą SHA-256, zapis `train_nhb/plan_<n>.json`; konteksty = `context_lists(NHB-space, n, seed=6062)`.
- **I-D64 — A5:** `train_nhb/a5.py`: 8 treningów z osobnego strumienia kontekstów (`seed = 6064`, rozłączne z listą bazy; sprawdzane), seed 222; raport tylko `total_ms`, `mean_ms`, `failures` (surowe logi w pliku
  objętym hashem); dalej `stages.n_contexts_nhb(total_ms, count, budget_gpu_h=168)`.
- **I-D65 — `scripts/v006_nhb_base.py`** (S4; w `experiments/scripts`): wyniki treningów (seedy 222 i 555 jako repliki 1 i 2) → substraty `query(genotype) -> (f1, f2)`, `measure_source` (lista kontekstów n_bud,
  seed 6062; ~~c_A z `measure__NB201__cifar100.json`~~ → c własne (R13-N); bez instancji docelowej), bootstrap po kontekstach (B = 1 000 losowań ze zwracaniem, seed `[20261122, 6066, k]`): odsetek krawędzi top-q zgodnych z pełną listą, per cel i q z
  `SELECTION_GRID`; zapis plików jak I-D35 (`measure__NAS-HPO-Bench-II__cifar100.json`) i bazy głównej / foldów (S5). Brak treningu (awaria po 3 próbach, R2-D19) → kontekst wymieniony na następny z listy,
  lista wymian w pliku.
- **W-D50:** `plan_trainings` = siła brutalna na małej przestrzeni (28 par), bez duplikatów; `train_one` na atrapie modelu (bez GPU, bez danych, z podstawionym `train_step`) zapisuje pola, wznawia, odrzuca uszkodzony plik;
  podział CIFAR-100 stały i rozłączny (25 000 / 25 000); A5: pola wyjścia wyłącznie czas i awarie, konteksty rozłączne z listą bazy; `n_contexts_nhb` wywołane z tymi wartościami. W-D51: baza z atrapy wyników: D, N, σ = `measure_source`
  na tych samych wartościach; ~~c z pliku cifar100 (inne źródło → odmowa)~~ → R13-N; bootstrap deterministyczny przy seedzie; wymiana kontekstu po 3 awariach.
- **Niesprawdzone / do R16:** licencja i pobranie CIFAR-100; zgodność xautodl z modułem autorów NHB-II (znane różnice w v005); czas treningu na RTX 4090 (A5); pamięć GPU przy batch 512; definicja f2 II-Plus (`total_time` XGBoost).
- **Seedy dodane przez autora kart:** 6064 (konteksty A5), strumień bootstrapu 6066 (wybory bez źródła).

### 13.26 R15: EX5, analizy główne, hash G6a / G6b, koszty (S12–S15; 2026-12-01)

Zapis 2026-12-01; decyzje autora R13-H. Treść = szkic `g6a/v006-g6a-round-r15-r16-draft.md` §13.26 (I-D54–I-D61, W-D46–W-D49) z rozstrzygnięciami:

- **Wyniki analiz:** `results/v006/analysis/<nazwa>.json` (z `code_hash`, sumami wejść i wersją prerejestracji).
- **Q-3 / Q-4:** runy zakończone `exploration_collapse` wchodzą bez zmian (miara na wykonanych ewaluacjach); raport podaje w każdej komórce odsetek i liczbę
  skróconych runów oraz opisową analizę wrażliwości bez nich.
- **EX5:** przed hashem G6a; błąd skryptu wykryty przez EX5 → poprawka i EX5 od nowa; liczba powtórzeń EX5 w prerejestracji. Kryterium `status` ustalone z góry.
- Szczegóły I-D54–I-D61 i W-D46–W-D49: jak w szkicu, do przepisania tutaj przy rundzie testów R15 (szkic jest wiążący do tego czasu).

**Doprecyzowania R14 (decyzje autora 2026-12-01, pakiet pytań testerów; przy sprzeczności z §13.25 obowiązują one):**

- Q3-70 (poprawka autora kart): raport EX2 ma dokładnie 5 pól, **bez** sumy SHA-256 logu (suma zależy od wartości per q, łamałaby niezmienniczość);
  suma w pliku `<log_path>.sha256.json` obok logu (wariant wybrany przez autora testów 3).
- Q3-69: ślady przez `analysis_v006.traces.indicator_traces`; cele z `targets__NB201_sources.json` (klucz `targets`); run root `<commit>-ex2` / `<commit>-ex4`,
  rekordy w `raw/`, `quarantine/` pomijane. Q3-71: `failures` = pliki runów w `quarantine/`; brak wymaganego runu → `ValueError`.
- Q3-72: `ex3_report(run_root, *, targets_file, out_dir)` czyta tylko V0 z run rootu EX2 (KG pomijane), odmowa rekordów spoza EX2.
- Q3-73: `ex4_report(run_root, *, targets_file, out_dir, log_path)`; `b_class` z `manifest.json` przez `check_manifest`; para a = KG, b = V0 (`stats.test_b`).
- Q3-74: skrypt celów v005: `build_v005_targets(records_root, spaces, *, indicator, out_dir, repo)` (nazwa przyjęta przez autora testów 3), plik
  `out_dir/targets__v005.json`; pliki spoza listy → `ValueError` i nie są otwierane; pole `records` (ścieżka → sha256); `source_commit` = commit kodu,
  `records_commit` = `c674c91e`.
- Q1-81: SE\* z ddof = 1. Q1-82: `ex4_rows(pairs_by_source, e_by_source)` na źródło; M = suma / 3 jako `Fraction`; a = KG, b = V0; n = 15 par na źródło (inaczej
  `ValueError`); s i s^los per źródło do logu; wiersz dla `power_class` = {"T", "V": (V_S1, V_S2), "s"}, "s" = None, gdy którekolwiek s nieokreślone.
- Q1-83: plik pomiaru jak sterownik bazy (`instance`, `D`, `N`, `sigma`, `c`, `c_quantile`, `manifest`, `source_commit`); instancja z pola `instance`.
- Q1-84: `f2_agreement(measure_files={instancja: ścieżka})` → {q: {"edges", "sizes", "intersection", "jaccard", "kuncheva"}}; Kuncheva n = 15, k = 0 lub n → "undefined".
- Q1-85: `build_target_files` zwraca ścieżkę; nazwa jak `base_strengths_path` (fold: `target = S`, `fold = (T, S)`); `FROZEN_MARKER` sprawdzany w katalogu wyjścia.
- Q1-86: `valid_share` wypełniane, gdy policzone, inaczej None.
- **I1-20 (decyzja autora 2026-12-01):** `a10_interval` przy statusie `undetermined`: `theta = L = U = None`; `n_clipped = None`, gdy obcięcia nie liczono
  (kroki 1, 2, 4, 6), jak `valid_share` (Q1-86). **I1-21:** Jaccard dwóch pustych zbiorów krawędzi = 1,0 (jak I-L4). Zdejmują `# OPEN I1-20`, `# OPEN I1-21`.
- **Suma granic HV II-Plus (decyzja autora 2026-12-01, opcja A; runda R15):** `HV_BOUNDS_SHA256` liczona na treści pliku `nhb2plus_hv_bounds.json` po
  sprowadzeniu końców linii do LF (wynik niezależny od CRLF / LF kopii roboczej); nowa wartość w kodzie i w karcie N-1 (D-N8a); test: kopia LF i CRLF dają tę samą sumę.
  Powód [SPR, I1 R14]: zapisana suma `fc71bd28…` = kopia CRLF z laptopa autora; git przechowuje plik z `eol: lf` (blob `8451d22c…`), więc w świeżej kopii (serwer, RunPod)
  odczyt granic odmawia.

**Doprecyzowania R14, część 2 (decyzje autora 2026-12-01, I2-40–I2-45; przy sprzeczności z §13.25 i „Doprecyzowaniami R14” obowiązują te; rejestr R13-L):**

- **I2-40:** bootstrap A10: jeden generator na (kontrast, q); dla każdego źródła po kolei `rng.integers(0, n_S, size=(4000, n_S))`. Seed przypisany jak w R13-A.
- **I2-41:** log EX2 zawiera h tylko dla KG-V0 i **liczbę awarii na (kontrast, źródło, q)** (aneks 2 §8, Y8.1); awaria liczona w ramionach kontrastu.
  Historia = uporządkowana lista genotypów do b, SHA-256 kanonicznego JSON-u.
- **I2-42:** nieczytelny plik w `quarantine/` (bez `search_space`) liczony po nazwie (`__<przestrzeń>__`), nie pomijany.
- **I2-43:** run o `evaluations_used` < b wchodzi do miary; cel nieosiągnięty = h + 1; **liczba takich runów w zamkniętym logu**, w raporcie bez nowego pola.
- **I2-44 (zastępuje Q3-73 w części o `manifest.json`):** manifest A11 w osobnym pliku `<run_root>/manifest_a11.json`, zapisywany i sprawdzany (`stages.check_manifest`) **przed**
  startem runów przez skrypt tworzący go; run roota bez pliku lub z plikiem odrzuconym przez `check_manifest` runy nie ruszają. Dotyczy wszystkich pozycji A11a z własnymi runami
  (EX1, EX2, EX4, EX5, EX6); A11: „Manifest każdego przebiegu”. Manifest potoku (`manifest.json`) bez zmian. Raport EX4 czyta `manifest_a11.json`.
- **I2-45 (zastępuje Q3-74 w części o plikach spoza listy):** odmowa tylko plików `raw/v005_p3_canonical__*` spoza listy 1 080; pliki innych metod są pomijane **bez otwierania**.
- **Awaria między zapisem logu a raportu:** stop i decyzja autora; logu nie kasuje się i nie nadpisuje. Log, suma i raport zapisywane w tej kolejności.

**Doprecyzowania R16 (decyzje autora 2026-12-01; przy sprzeczności z §13.27 obowiązują te; rejestr R13-M, R13-K, R13-N):**

- **Konfiguracja treningu (Q1-87, Q3-76):** `{"cell": [6 nazw operacji], "lr": float, "batch": int}`; nazwy = domeny przestrzeni NHB (`nor_conv_3x3`, `avg_pool_3x3`, `skip_connect`, `none`).
  Komórki bez ścieżki wejście–wyjście zostają w planie.
- **Plan (Q1-88):** pozycja `{"config", "seed"}`; sortowanie po kanonicznym JSON-ie pozycji (`sort_keys=True`, `separators=(",", ":")`); zapis z podaną ścieżką osobną funkcją z sumą SHA-256;
  seedy spoza {222, 555} i pusta lista kontekstów → `ValueError`.
- **Wynik treningu (Q1-89, Q3-76):** pola T1 oraz `attempts` i `status` (`"ok"` / `"failed"`; przy `failed` bez f1 i f2); nazwa pliku = SHA-256 kanonicznego JSON-u `{"config", "seed"}`; treść
  niezgodna z nazwą = plik uszkodzony; `train_step` = jeden trening (12 epok) zwracający pomiary; `torch` importowany dopiero w treningu; f2 = zmierzony `total_trainval_time` (nie suma epok); zapis `os.replace`.
- **Podział (Q1-90):** klucze `seed`, `train`, `valid`; plik w repozytorium; `make_split(seed)` = `numpy.random.default_rng(seed)`; **seed podziału 6065** (wybór autora kart, bez źródła).
- **A5 (Q1-91; moment wg R13-K: w G6.5):** plan 8 kontekstów (`context_lists`, seed 6064) powstaje na laptopie osobną funkcją, zapisuje manifest z `budget_gpu_h` = 168 i sumę SHA-256;
  rozłączność z **pierwszymi 64** kontekstami listy bazy (seed 6062), zbieg → następny kontekst z podmianą zapisaną w planie (64 = wybór autora kart, bez źródła; przy n_bud > 64 skrypt bazy odmawia).
  Pod tylko trenuje (kod bez importu projektu): jeden trening na kontekst w punkcie bazowym, seed 222; do 3 prób z tym samym seedem, bez wymiany kontekstu. Raport: `total_ms` (czas **zegarowy** udanych treningów),
  `mean_ms` (= `total_ms` / udane; `None` przy 0 udanych), `failures` (konteksty nieudane po 3 próbach). n liczone na laptopie: `n_contexts_nhb(total_ms, udane, budget_gpu_h=168)`.
  Surowe logi objęte hashem; wyniki A5 w osobnym katalogu, którego skrypt bazy nie czyta.
- **Baza NHB (Q3-75, Q3-77–Q3-81):** `measure_nhb(..., n_bud, g6a_hash_at)` woła `check_base_measurement` (odmowa przed G6a; test); n_bud < 4 lub `None` → odmowa; instancja pliku `"G1-15/cifar100"`.
  - **Bootstrap:** k = cel (0 / 1), strumień `default_rng([20261122, 6066, k])`, `integers(0, n, size=(1000, n))`; miara = |E_b ∩ E| / |E|, średnia po 1 000; E puste → `None`; c i σ z pełnej listy;
    pole `bootstrap` = `{cel: {q: udział}}`.
  - **Wymiana kontekstu (R2-D19):** po 3 nieudanych próbach treningu; w obu replikach, w każdym kontekście potrzebującym tej konfiguracji, na to samo miejsce, następny z listy `context_lists` (prefiksowej),
    kaskadowo; lista w `replacements` (zastąpiony i wstawiony kontekst); brakujące treningi → `ValueError` z ich listą.
  - **Bazy:** dwa wywołania `save_base_strengths` (NHB-II i II-Plus po 28 par), bez foldów; krawędź momentum–optymalizator tylko w `definition_edges` (R3-N6). Źródło `["G1-15/cifar100"]`.
- **c na NHB (R13-N, zastępuje c_A z D-G4d):** `calibrate_c_quantile` osobno dla f1 i f2 na replikach 222 i 555 i tej samej liście kontekstów co D (po wymianach), σ jak w `measure_source`; wartość c nie jest
  parametrem wywołania. Diagnostyka opisowa: graf top-q z c_NHB wobec grafu z c_A z pliku `measure__NB201__cifar100.json` (zgodność krawędzi per cel i q); nie zmienia bazy.

### 13.26a R15: treść §13.26 przepisana ze szkicu (2026-12-01; przy sprzeczności z rozstrzygnięciami §13.26 obowiązują rozstrzygnięcia)

**S13. Analizy główne (najpierw, bo S12 sprawdza ich skrypty)**

Zakres = zaplanowane analizy z prerejestracji §7; każda ma jeden skrypt, jeden plik wejścia i wyjścia, hash w G6a. Wszystkie czytają **wyłącznie** rekordy runów
i bazy z manifestem; wyniki zapisują atomowo do `results/v006/analysis/<nazwa>.json` z `code_hash`, sumą wejść i wersją prerejestracji.

- **I-D54 — `analysis_v006/main_tests.py`:** H1′ (KG vs V0), H2′ (KG vs KG-losowy, tylko po odrzuceniu H1′ na korzyść KG; `h2_mode`), KG vs V0 TOST (horyzont 100),
  10 warstw (9 przestrzeni v005 + II-Plus), n = 60 par (seedy 122–181), miara D-G12: suma trzech budżetów (`main_measure_sum`, R8-A); `test_b`, `tost`, `h2_report`,
  `interpretation_sentence`; raport: T, p, SE, CI, δ per warstwa, surowa różnica (mediana i średnia, IQR), liczba runów i runów z wynikiem, h_k, N_B, B̄, T′ obok.
- **I-D55 — `analysis_v006/exploratory.py`:** V0-v005-order, słaba, zła, oracle, KG-f1 / KG-f2, KG vs MO-LS, efekt per rodzina i bez każdej rodziny (R2-D16), krzywe P4 (R2-D13),
  PAR2 / PAR10 (R3-PAR). Opisowe: bez p-value poza tam, gdzie rejestr każe; wynik każdego kontrastu osobno, z n i IQR.
- **I-D56 — `analysis_v006/p3_comparison.py`:** HV / IGD+ przy 100 / 200 / 350 (S18) ramion v006 vs kanoniczne P3 (v005 rekordy, N-5 na II-Plus); opisowo; Q-3 i Q-4
  (§13.24) w osobnym pliku `q3_report.py` (Q-4: Holm w komórce, TOST, jak Q2 v005; R12-B).
- **I-D57 — wejście:** `analysis_v006/records.py`: jedna funkcja wczytania runów (manifest → lista plików; kwarantanna pominięta; brak runu = `missing`, nigdy cicho pominięty);
  ramię, przestrzeń, seed, b z rekordu, nie z nazwy pliku.
- **W-D46:** na syntetycznych rekordach (atrapa) każdy skrypt odtwarza wartości z `test_b` / `tost`; brakujący run → `missing` w raporcie (nie wyjątek, nie ciche pominięcie);
  odmowa rekordów spoza manifestu i spoza listy ramion; determinizm bajtowy; p-value tylko w dozwolonych miejscach (`_is_p_value_key`).

**S12. EX5: pass / fail skryptów (I-D58)**

`analysis_v006/ex5_check.py`: uruchamia wszystkie skrypty S13 na runach EX5 (160 runów, NB201 źródła, seedy 31–40) i zwraca przez `closed_report("EX5", …)` **wyłącznie** `status`
(`pass` / `fail`) i `missing` (lista brakujących pól i analiz). Wartości nie trafiają do wyjścia ani do logów czytelnych (A11). **W-D47:** pola raportu dokładnie dwa; te same schematy
→ bajtowo identyczne wyjście; skrypty czytają tylko EX5; `fail` gdy którykolwiek skrypt rzuci wyjątek albo brakuje pola.

**S14. Hash G6a i G6b (I-D59, I-D60)**

- **I-D59 — `scripts/v006_freeze.py --stage g6a`:** lista plików i katalogów do hashu (kod `lib/src/p3net/v006`, `experiments/scripts|methods|analysis_v006|configs` z pliku
  `configs/pipeline/v006-freeze-g6a.txt`; prerejestracja; karty v006; cele NB201 i v005; D-G4c; logi EX2 / EX4 zamknięte; c, σ, n; raport EX5) → `results/v006/freeze/G6A.json`
  (`{"files": {ścieżka: sha256}, "hash", "created_at", "commit"}`), odmowa `-dirty` i brakujących plików, `created_at` = moment zamrożenia w ISO 8601 ze strefą. **G6b:** `--stage g6b`
  + sumy baz, q\*, q_r\*, celów II-Plus, hash G6a; potem `freeze_base_dir`. Raport różnic: plik z listą → aktualny stan (`--check`).
- **W-D48:** zmiana jednego bajtu w liście zmienia hash; plik spoza listy → brak wpływu; `--check` wykrywa zmianę; G6b zawiera hash G6a (R2-D4 W); pierwszy run G7 później niż G6b.

**S15. Koszty i awarie (I-D61)**

`scripts/v006_cost_report.py`: czyta runy N-4, EX6 i Q3COST, liczy `seconds_total`, `runs`, `failures`; N-4: F = Σ (T_m / c_m) · runs_m w ułamkach dokładnych, 2 cyfry znaczące,
`fits_limit` (N-4); raport przez `closed_report` (6, 4 i 4 pola). **W-D49:** tabela N-4 zgodna z rejestrem na atrapie; remis = mieści się; metoda bez udanego runu = nie mieści się.

### 13.28 Kontrole przed G6a (R15; rejestr R13-O, R13-J; 2026-12-01)

Zapis na polecenie autora („wprowadź poprawki, zapisz, dodaj brakujący test”, 2026-12-01).

- **W-D52 (test wszystkich ramion na wszystkich przestrzeniach):** dla każdego z 8 ramion (`v006_v0`, `v006_v0_v005_order`, `v006_kg`, `v006_kg_random`, `v006_weak`, `v006_bad`, `v006_oracle_kg`, `v005_mo_ls`) i każdej z 10
  instancji docelowych (konfiguracje `*_v006.yaml` przestrzeni głównych) run `run_single_v006` z **prawdziwą przestrzenią zmiennych** (`build_search_space_v006`), podstawionym substratem o sztucznej, deterministycznej
  funkcji celu dwuwartościowej (parametr `substrate=`), bazą w katalogu testu (`base_dir=`, `oracle_dir=`; losowe siły) i b = 350, seed deweloperski. Sprawdzane: brak wyjątku; 350 ewaluacji albo jawny wczesny koniec metody;
  rekord przechodzi zapis, `validate_run_file` i odczyt; `v006.arm` zgodne; ponowny run tym samym seedem daje identyczną historię; ramiona z grafem mają graf niepusty (KG, KG-random, weak, bad, oracle), V0 pusty;
  żaden plik danych benchmarku nie jest otwierany (rejestr `open`); ramię spoza listy pozycji bez zmian. Ramiona KG-f1 / KG-f2 na NB201/cifar10-valid tym samym testem. Test nie czyta tablic, surogatów ani frontów.
- **I-D66 — `scripts/v006_adapter_smoke.py`:** `adapter_smoke(instances=…) -> dict`: dla JAHS ×3 i II-Plus: `build_substrate_v006` (start mostka), 5 zapytań o konfiguracje z `build_search_space_v006` (`random.Random(6068)`),
  sprawdzenie, że wynik to para liczb skończonych, zamknięcie mostka. Wyjście **wyłącznie** `{instancja: {"status": "ok" | "fail", "error_type"}}`; żadna wartość celu nie jest zapisywana, wypisywana ani logowana (także na stderr
  przy wyjątku: tylko typ wyjątku). Bez ramienia. **W-D53:** atrapa substratu: wartości wartownicze nie występują w wyjściu, stdout, stderr; wyjątek → `fail` z typem, pozostałe instancje sprawdzone; wynik niefinitywny → `fail`;
  most zamykany także po wyjątku; inna instancja → `ValueError`.
- **I-D67 — EX6′ (zastępuje EX6 w A11 / A11a):** `stages.ITEMS["EX6"]["stage"] = "pre_G6a"` (pozostałe pola bez zmian, układ rotacji A11 EX6 zostaje jako metryczka manifestu). Sztuczne bazy: `scripts/v006_synthetic_base.py`
  (`write_synthetic_bases(out_dir)`): dla każdego zbioru JAHS i siły par wszystkich zmiennych `default_rng([20261122, 6067, i])`, `uniform(0, 1)`, wartości < 0,2 → 0, osobno f1 i f2; plik przez `save_base_strengths`
  z `target` = zbiór, `sources` = [(i + 1) mod 3], `q_star = q_r_star = 30` i polem `"synthetic": true` dopisanym bez wpływu na `strengths_hash`; katalog `results/v006/base_synthetic/`. Runner EX6 czyta wyłącznie ten katalog
  (odmowa, gdy plik nie ma `"synthetic": true`); inne pozycje odmawiają plików `"synthetic": true`. **W-D54:** siły deterministyczne i niezależne od danych JAHS (skrypt nie otwiera tablic ani surogatów);
  EX6 z bazą bez pola `synthetic` → `ValueError`; EX2 / EX4 / EX5 / main / EX1 z plikiem `synthetic` → `ValueError`; manifest EX6 przyjmowany w `pre_G6a`, odrzucany w `between_G6a_G6b`.
- **HV granice II-Plus (R13-J, opcja A):** `HV_BOUNDS_SHA256` na treści po sprowadzeniu końców linii do LF. **W-D55:** kopia LF i CRLF dają tę samą sumę; zmiana wartości → odmowa; nowa wartość zgodna z kartą N-1 (D-N8a). Suma i zapis karty: I1.
- **Poza R15:** pomiar czasu bazy FCNet na sztucznej tablicy (R17); uruchomienia na serwerze i danych = autor, na „uruchom”.

### 13.29 R17: bazy FCNet i JAHS, selekcja q, walidacje, czas FCNet (R13-P; 2026-12-01)

Szkic 2026-12-01 (na polecenie autora, R13-O); zatwierdzony 2026-12-01, treść w `v006-interfaces.md` §13.29. Skrypty S1, S2, S6, S16 ze spisu `v006-g6a-scripts.md`;
kod przed G6a, uruchomienie w G6.5 (S16: po EX1, przed G6b). Wzór: `scripts/v006_measure_nb201_base.py` (strażniki `-dirty`, `check_base_measurement`, atomowy zapis).

**S1. Baza FCNet (I-D68)**

- `scripts/v006_measure_fcnet.py`, `measure_fcnet(*, substrates=None, g6a_hash_at, out_dir=BASE_DIR, repo=REPO_ROOT) -> list[Path]`.
- **Repliki (G1-V6 (v), D-G4b):** połówka A = średnia seedów 0 i 1, połówka B = średnia seedów 2 i 3; D na A, N = A vs B; σ z obu. Dzisiejszy substrat `fcnet` uśrednia 4 seedy
  [SPR `substrates/fcnet.py:28-29`], więc potrzebny nowy odczyt per seed (nowy plik, v005 bez zmian).
- **Konteksty:** wszystkie na parę (`pair_contexts`, D-G10a). **c (R13-P, D-G4h):** każde źródło X ma **własne c_X** (`calibrate_c_quantile` na szumie A vs B tego samego źródła, f1 i f2 osobno), które filtruje tylko D źródła X;
  dla każdej bazy (T) i foldu (T, S) te same c_X.
- **Pliki:** 4 pliki pomiarów surowych (jedno źródło, własne c); baza główna T (średnia D z 3 źródeł, `combine_sources`) i 12 plików foldów (T, S) (średnia z 2 źródeł), `q_star = q_r_star = None` (przed EX1), składane z pomiarów.
- **W-D56:** odmowa przed G6a; D na małej przestrzeni = siła brutalna; plik foldu nie zawiera S ani T wśród źródeł; c_X z szumu samego źródła X; dokładnie 4 pomiary; baza T i fold (T, S) bez T (i S) wśród źródeł.
- **Koszt NIESPRAWDZONY:** FCNet ma 62 208 konfiguracji na zadanie; 4 pomiary.

**S2. Baza JAHS (I-D69)**

- `scripts/v006_measure_jahs.py`, jw.; 64 konteksty (`context_lists`, seed 6061), surogat deterministyczny, więc N = 0, σ = 0, c = 0 (Q1-41: brak wpisu kalibracji; D-G4b: „filtr nie zmienia D”).
- Repliki: ten sam surogat dwa razy; D_1 = D_2. Plik jak I-D35. **W-D57:** D z σ = 0 = D bez filtra; odmowa przed G6a; konteksty dokładnie `context_lists(space, 64, seed=6061)`.

**Składanie (S5, uzupełnienie I-D54a; I-D70)**

`build_target_files` rozszerzone z NB201 na JAHS (źródła \ {T}), FCNet, oraz (przez S4) NHB-II i II-Plus; dla foldów (T, S). **W-D58:** plik T nie zawiera T; plik (T, S) nie zawiera T ani S; średnia D ze
źródeł (R11 D-G6) siłą brutalną; zamrożony katalog → odmowa.

**EX1: plan bez powtórzeń i q\* (S6; I-D71, I-D72; R13-C)**

- **I-D71 — plan EX1:** dla foldu (T, S) ramię KG przy q i q′ z identycznym grafem (hash grafu): run tylko raz (mniejsze q), drugi plik = kopia rekordu z `copied_from_q` i nową metryczką `q`; liczba plików = 7 200
  jak dotąd (strażnik liczby i plan YAML bez zmian liczb), liczba uruchomionych ≤ 7 200. KG-losowy: bez deduplikacji między q (losowanie ze strumienia zależy od seedu i k; równość k → identyczny graf, ten sam hash → także kopia).
  **W-D59:** grafy równe → jeden run i kopia; grafy różne → dwa runy; kopia różni się od oryginału tylko metryczką; kopie wchodzą do selekcji jak runy.
- **I-D72 — `scripts/v006_select_q.py`** (G1-V4, R2-D2, D-G7, D-G8, A11 EX1): q\*(T) = argmin po q ∈ SELECTION_GRID **średniej po foldach (T, S) z mediany po 30 seedach** miary D-G12 (3 cele @100 / @200 / @350,
  brak = 351); remis → mniejsze q; brak grafu w żadnym foldzie → q\* nie istnieje (ramię = kontrola q = 0); q_r\* tak samo na KG-losowym; NHB-II i II-Plus: `transfer_q` z NB201 (D-G9). Na wyjściu **wyłącznie** q\*, q_r\*,
  liczba awarii (zamknięty log `closed_report("EX1", …)`); miary i wartości per q nigdzie poza logiem. **W-D60:** kontrast z brutalną selekcją na atrapie; remis; foldy bez grafu; brak runu → odmowa;
  wartości nie na stdout / stderr; raport 3 pola.

**S16. Walidacje D-G15, D-G16 (I-D73; po EX1, przed G6b, opisowo)**

`analysis_v006/graph_validation.py`: `filter_validation` (krawędzie top q\* z filtrem i bez wobec wzorca z replik rozłącznych, D-G15a) i `leave_one_source_out` (D-G16) per cel; NHB bez wzorca z trzeciego seeda (bez D-G15, do ujawnienia).
Wynik opisowy, bez p-value i bez stopu. Kappa: `cohen_kappa` na plikach kodowania (R13-G prowadzi autor). **W-D61:** wartości z atrapy siłą brutalną; nigdy nie zmienia pliku bazy ani q.

**Czas bazy FCNet, przed G6a (I-D74; R13-O (5), R11-H)**

`scripts/v006_fcnet_timing.py`: ta sama procedura pomiaru D i c co S1 na **sztucznej tablicy** w przestrzeni FCNet (62 208 wpisów, losowe f1, f2 i dwie repliki; `default_rng(6069)`), 1 źródło, 1 c; raport: sekundy na źródło i
prognoza dla 4 pomiarów. Żadna tablica FCNet nie jest otwierana. **W-D62:** atrapa małej przestrzeni; raport tylko czas i liczba wpisów.

**Reguły „stop” dla G6.5 (do decyzji przed G6a; dziś [otwarte] w R13-K)**

Proponuję: (1) n_bud < 4 lub brak udanych treningów A5 → NHB-II i II-Plus bez ramion z grafem, główny test na 8 warstwach, raport NHB i II-Plus jako niewykonane;
(2) FCNet > 3 h na źródło → baza z 2 048 losowych kontekstów na parę (seed 6070) zamiast wszystkich; (3) koniec kontekstów zapasowych → n_bud zmniejszone do liczby kompletnych kontekstów, minimum 4, inaczej jak (1).
Każda jest **propozycją bez źródła** [MÓJ WNIOSEK]; główny test na 8 warstwach wymaga powtórzenia S15 / S21 lub jawnego oznaczenia jako odstępstwo w mocy.

**Pytania: odpowiedziane 2026-12-01 (c własne per źródło, reguły „stop” jak wyżej, kopie EX1 = własne pliki)**

**Doprecyzowanie `calibration_plan` (I-D5; R13-N, R13-P):** c jest własnością źródła, nie celu ani foldu. `calibration_plan()` zwraca dokładnie 7 wpisów `{"source", "replicas"}`: NB201/cifar100 i NB201/ImageNet16-120
(777 vs 888), FCNet protein, slice, naval, parkinsons (A vs B, seedy (0, 1) vs (2, 3)), `G1-15/cifar100` (222 vs 555); JAHS bez wpisu. Bez pól `target`, `fold`, `c_from`, `validate_on`. Zastępuje 22 wpisy I-D5.
