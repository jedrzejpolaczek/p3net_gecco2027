# Pytania autora testów poziomu 1 — sesja 2 (bramka, II-Plus, tabela par)

**Runda 1 (Q2-01–Q2-22): odpowiedziano** — `notes/plans/v006/g3/v006-test-answers.md`, zmiany w
`v006-interfaces.md` §10; testy dostosowane w rundzie 2, oznaczenia zdjęte. **Runda 2 (Q2-23–Q2-29): odpowiedziano** — `v006-test-answers.md` „Runda 2”, §10 „Runda 2”; testy dostosowane
w rundzie 3, oznaczenia zdjęte. **Runda 3 (Q2-30): odpowiedziano** (`v006-test-answers.md` „Runda 3”); test dopisany
w rundzie 4. Otwartych pytań brak.

Data: 2026-11-26. Źródła: karty `p3net-gate-quantile.md`, `nashpobench2plus.md`, `domain-graph-pairs.md`;
`v006-interfaces.md` §4–§6. Test dla interpretacji najbliższej karcie ma `@pytest.mark.needs_clarification("Q2-xx")`.
Przy każdym pytaniu: co zakłada test, co trzeba rozstrzygnąć.

## Bramka kwantylowa (§4)

**Q2-01 (W-Q12, W-Q3, D-Q3).** Interfejsy §4: „W-Q12: predykcja (−1e9, −1e9) → bramka przyjmuje wszystko”. Ale
predykcje historii też idą przez `predict_chain` (D-Q3). Podmiana zwracająca stałe (−1e9, −1e9) dla każdego wywołania
daje kandydata **równego** progowi, a równość nie przechodzi (W-Q3). Zdanie z interfejsu przeczy więc W-Q3.
*Test zakłada:* próg = +∞ (karta W-Q12) osiągnięty podmianą: +1e9 dla genotypów z H_t, −1e9 dla pozostałych.
P3NetGate v005 dostaje tę samą podmianę. Kandydaci z H_t są wtedy odrzucani w obu metodach (v006: równość z progiem;
v005: predykcja zdominowana), więc ścieżka „odczyt z H_t” z W-Q7 / W17 nie jest tu sprawdzana.
*Do rozstrzygnięcia:* czy ta realizacja W-Q12 wystarcza, czy interfejs ma dać sposób podmiany samych predykcji
historii (propozycja niżej, „Zmiany interfejsu”, I-1).

**Q2-02 (W-Q12, W-K6 v005).** Czy `P3NetQuantileGate.__init__` pobiera z `rng` dokładnie jedno `getrandbits(64)`
na surogat, tak jak P3NetGate v005 (runda 9), i nic więcej? *Test zakłada:* tak. Bez tego przy tym samym seedzie
historie nie będą równe.

**Q2-03 (W-Q11, zdarzenia).** Czy `cluster_step` jest emitowane także dla kroków, które nie przechodzą przez bramkę:
bez zmiany (v005: pole `changed`) i z niepoprawnym kandydatem? Jakie są wtedy `gate_passed`, `real_evaluation`,
`thresholds`, `reference_log_preds`? *Test zakłada:* krok bez zmiany emituje `cluster_step` z `changed = False`,
`real_evaluation = False` i nie wywołuje `predict_chain`. Krok z niepoprawnym kandydatem: jeśli emituje zdarzenie,
to z tymi samymi cechami. Niezależnie od zdarzeń osobny test sprawdza, że niepoprawny genotyp nigdy nie jest
przewidywany ani oceniany.

**Q2-04 (W-Q8, W-Q10, zdarzenie `iteration`).** (a) Czy `iteration` jest emitowane raz na każdą iterację, także
ostatnią? (b) Liczenie „1 000 kolejnych iteracji bez prawdziwej ewaluacji”: *test zakłada*, że po iteracji, w której
była ostatnia prawdziwa ewaluacja, emitowanych jest dokładnie 1 000 zdarzeń `iteration`, po czym run się kończy
(`stop_reason = "exploration_collapse"`). (c) Testy α czytają α z `cluster_step["alpha"]`, nie z `m.alpha` w chwili
zdarzenia `iteration`, bo nie wiadomo, czy α jest wtedy już zaktualizowane. Do potwierdzenia.
(d) Czy mechanizm stepera v005 `MAX_CACHED_IN_A_ROW` może zatrzymać run wcześniej i pod innym powodem? Gdyby tak,
W-Q10 by tego zakazywało.

**Q2-05 (W-Q9 vs D-Q6).** W-Q9 mówi: „nieprzeuczony, gdy [historia] nie [urosła]”. D-Q6 pozwala jednak przeuczyć
także po zmianie drzewa. *Test zakłada:* błąd = przeuczenie z tą samą liczbą ewaluacji **i** tym samym zbiorem
klastrów co poprzednie dopasowanie. Przeuczenie po zmianie drzewa jest dozwolone, a każda predykcja musi nastąpić po
dopasowaniu na całej bieżącej H_t. Do potwierdzenia: jaki argument `clusters` dostaje `fit` (klastry poziomu, z którym
trwa mieszanie?) i czy `history` = wszystkie prawdziwe ewaluacje.

## Adapter II-Plus (§5)

**Q2-06 (W-N1).** Kodowanie genotypu: czy `Genotype.values` zawiera wartości z `DOMAINS` (np. 0.1, "Adam"), czy
indeksy 0…k−1? Czy `space().domains[i].values` = `DOMAINS[VARIABLES[i]]`? *Testy akceptują oba warianty,* jeśli
`space()` i `DOMAINS` są spójne.

**Q2-07 (W-N1, W-N10).** Wartości krawędzi w `DOMAINS`: nazwy operacji (`CELL_OPERATIONS`) czy cyfry 0–3? *Testy
akceptują oba.*

**Q2-08 (W-N10).** Czy k-ta współrzędna-krawędź genotypu (w porządku `VARIABLES`) odpowiada `cellcode_k` w kluczu API?
*Test zakłada:* tak. Format `A|BC|DEF` jest wspólny z v005 (karta §2.6), ale karta nie podaje jawnie przypisania
krawędź ↔ `cellcode_k`.

**Q2-09 (W-N3, W-N4, W-N9).** Jak test ma znaleźć Pythona środowiska II-Plus, żeby wykonać bezpośrednie zapytanie
API? *Test zakłada:* zmienna środowiskowa `P3NET_NHB2PLUS_PYTHON`. Gdy jej brak, test **pada** (nie jest pomijany).
Propozycja: interfejs I-2 niżej.

**Q2-10 (W-N1 „bez wywołania surogatu”, W-N9 „awaria mostu”).** Interfejs v006 nie daje sposobu wywołania awarii
mostu ani sprawdzenia, że surogat nie został zapytany. *Testy zakładają* `NHB2PlusSubstrate.bridge_pid() -> int | None`
jak w v005 (pomiar zasobów, runda 8), przy czym most działa już po `__init__`. Test zabija proces mostu i oczekuje:
`BridgeError` dla poprawnego genotypu, `ValueError` dla wartości spoza siatki (walidacja przed mostem).
Propozycja: interfejs I-3.

**Q2-11 (W-N8).** Jakie zakresy sprawdza `check_objective_ranges`: tylko f1 ∈ [0, 100] (W-N3) i f2 > 0 (W-N4), czy
także granice HV f2 z D-N8? Czy NaN = niepowodzenie? *Test zakłada:* tylko W-N3 i W-N4; NaN → False. Wartości
poza zakresem → False (ten test działa przy każdej z interpretacji); wartości w zakresie → True (oznaczone Q2-11).

**Q2-12 (W-N11).** `HV_BOUNDS_FILE`: ścieżka bezwzględna czy względna (względem czego)? Jaki format pliku (klucze
granic f1, f2, punktu odniesienia)? *Test zakłada:* ścieżka bezwzględna albo względna wobec korzenia repozytorium;
sprawdza tylko istnienie pliku i sha256. Pozostała część W-N11 („przed pierwszym runem”, „niezależne od wyników
ramion”) to własność procesu, nie kodu. Na poziomie 1 jest nietestowalna. Propozycja: kontrola poziomu 5 (data
commitu pliku granic przed pierwszym rekordem runu II-Plus) albo funkcja I-4.

**Q2-13 (W-N12).** (a) Klucze `model_sha256`: nazwa pliku czy ścieżka względna? *Test zakłada:* basename klucza =
nazwa pliku. (b) Które pliki: *test wymaga* co najmniej czterech plików f1/f2 przy epoce 12 (`mlp_config_epoch12.json`,
`mlp_ranking_epoch12_valid_acc_weights.pt`, `xgboost_total_time_epoch12.json`,
`xgboost_total_time_epoch12_config.json`). API wczytuje też modele epoki 200 i `test_acc` (`api.py:282-342`) — czy
też mają być w manifeście? (c) Czy `verify_pinning` odmawia przy innym `api_commit`? *Test zakłada:* tak (D-N7:
„kod i dane przypięte”). Czy odmawia przy brakującym lub nadmiarowym pliku? Tego nie testuję.

**Q2-14 (W-N10, karta §6 pkt 3).** Karta: „Do potwierdzenia testem W-N10 w G3 (zgodność wartości dla wspólnych
konfiguracji, bez danych instancji docelowej)”. Porównanie wartości II-Plus z tablicą NHB-II wymagałoby jednak
odczytu wartości celów II-Plus, a tego W-N10 i prompt zabraniają. *Testy robią tylko porównanie definicji:*
`CELL_OPERATIONS` = krotka NHB-II v005 z karty, = `CELL_OPERATIONS` modułu v005 (import), cyfra w kluczu API = indeks
operacji. Czy to wystarcza dla W-N10?

**Q2-19 (W-N9).** Prompt i interfejsy §5 pozwalają na pojedyncze zapytania do prawdziwego surogatu dla W-N3–W-N7.
W-N9 („most = zapytanie bezpośrednie”) też ich wymaga. Czy W-N9 wolno sprawdzać tak samo, czyli dwoma zapytaniami
porównywanymi w pamięci? *Test zakłada:* tak (`benchmark_data`).

## Tabela par (§6)

**Q2-15 (W-P1–W-P4, W-N2).** `pair_rows`: (a) nazwy przestrzeni — *test zakłada* nazwy z karty §2: `"NB201"`,
`"JAHS-Bench-201"`, `"FCNet"`, `"NAS-HPO-Bench-II"`, `"NAS-HPO-Bench-II-Plus"`. (b) Klucze wiersza — *test zakłada*
`"space"`, `"dataset"`, `"pair"` (krotka dwóch nazw, i < j), `"objective"` (`"f1"` / `"f2"`), `"definition_edge"`,
`"shared_with_nhb2"`. (c) Jedno wywołanie zwraca wiersze wszystkich zbiorów przestrzeni (*test zakłada:* JAHS 3,
FCNet 4, pozostałe po 1 zbiorze, wg karty §2). (d) Układ f1/f2: najpierw wszystkie f1, potem f2, czy para po parze?
*Test sprawdza tylko,* że pierwsze wystąpienia par są w porządku współrzędnych i że w obrębie pary f1 jest przed f2
(prawdziwe przy obu układach).

**Q2-16 (W-P5).** `mark_target_rows`: które kolumny są „kolumnami pomiaru” (nazwy kluczy D, N per źródło, „krawędź
w bazie per fold”)? Co znaczy „puste”: `None` czy `""`? Czy funkcja kopiuje wiersze, czy modyfikuje wejście? *Test
zakłada:* kolumny `"D"` i `"N"`; puste = `None` albo `""`; cel = (przestrzeń, zbiór); pozostałe wiersze bez zmian.

**Q2-17 (W-P6).** `literature_assessment`: (a) napisy stanów — *test zakłada* polskie z protokołu §5: `"zależna
(nieliniowo)"`, `"zależna"`, `"niezależna"`, `"brak źródła"`, i oceny `"zgodne"`, `"sprzeczne"`, `"brak źródła"`;
(b) wynik przy D podanym i N = None — nieokreślony, nie testuję.

**Q2-18 (W-P8).** `aggregate_literature`: (a) czy jedno wywołanie obejmuje twierdzenia jednej pary i jednego celu?
*Test zakłada:* tak. (b) Jak głosuje praca ze sprzecznymi twierdzeniami (zależna i niezależna)? Nie testuję.
(c) Większość „zależna” złożona z prac pomiarowych i analitycznych: stan „zależna (nieliniowo)” czy „zależna”? Nie
testuję (testy mają jednolity typ w większości). (d) Format flagi: *test zakłada* napis zaczynający się od „źródła
sprzeczne (k z n)”, gdzie k = liczba prac przeciwnych większości, n = liczba prac głosujących. Gdzie jest lista prac:
w napisie flagi czy w osobnym kluczu? Przy braku sprzeczności flaga ma wartość fałszywą (`None` / `""`). Jaka jest
flaga przy remisie? (e) `papers` — *test zakłada* wszystkie prace głosujące; czy obejmuje prace R-6 i `unclear`?
(f) Praca z twierdzeniami częściowo tylko-LLM — jak liczona? Nie testuję.

**Q2-20 (W-P7).** `cohen_kappa` przy p_e = 1 (obie osoby użyły jednej kategorii) i przy różnych długościach wejść —
wynik czy wyjątek? Nie testuję.

**Q2-21 (W-P4).** Czy krawędź z definicji (momentum–optymalizator) jest oznaczona w wierszu f1 **i** f2? *Test
zakłada:* tak, bo `DomainGraph.edges(objective)` dodaje `definition_edges` dla obu celów (interfejsy §1).

## Organizacja

**Q2-22 (conftest, marker `benchmark_data`).** Sesja 1 zdefiniowała `benchmark_data` jako „dane NB201” i pomija
wszystkie takie testy w katalogu, gdy brak `P3NET_NB201_DATA`. Prompt sesji 2 każe oznaczać tym samym markerem
zapytania do prawdziwego surogatu II-Plus. Sesja 2 dopisała do `conftest.py` hook, który zdejmuje to pominięcie
z trzech plików sesji 2: brak II-Plus ma dać błąd, nie pominięcie, a dane NB201 nie są tym testom potrzebne. Hook
sesji 1 nie został zmieniony. Czy rozdzielić markery (np. `nb201_data` i `iiplus_query`)?

## Zmiany interfejsu potrzebne do pełnego testu (propozycje)

- **I-1 (W-Q7 gałąź „odczyt z H_t”, W-Q12 dosłownie):** osobne wywołanie dla predykcji historii, podmienialne na
  instancji, np. `P3NetQuantileGate.predict_history(anchor: Observation, history: Sequence[Genotype]) ->
  list[tuple[float, float]]` (domyślnie: `predict_chain(anchor, [h])` dla każdego h). Wtedy test ustawi próg osobno od
  predykcji kandydata.
- **I-2 (W-N3, W-N4, W-N9):** `p3net.v006.benchmarks.nhb2plus.iiplus_python() -> str` — ścieżka Pythona środowiska
  II-Plus używana przez most.
- **I-3 (W-N1, W-N9):** `NHB2PlusSubstrate.bridge_pid() -> int | None` (most uruchomiony w `__init__`) i
  `NHB2PlusSubstrate.close() -> None`.
- **I-4 (W-N11):** `load_hv_bounds() -> dict` z weryfikacją sha256 (`ValueError` przy innym hashu) i stałym formatem
  `{"f1": (lo, hi), "f2": (lo, hi), "ref_point": (1.1, 1.1)}`.

## Runda 2 (2026-11-26, po `v006-test-answers.md` i interfejsach §10)

**Q2-23 (bramka).** Karta `p3net-gate-quantile.md` §5, wiersz W-Q7 („jedna prawdziwa ewaluacja (albo odczyt z H_t
bez kosztu)”); interfejsy §4, zdarzenie `cluster_step`, pole `real_evaluation: bool` (W-Q6, W-Q7). Wartość pola dla
kandydata przepuszczonego przez bramkę, który jest już w H_t:
(A) `real_evaluation = True` — o przyjęciu zdecydowały prawdziwe wartości (z H_t);
(B) `real_evaluation = False` — funkcja celu nie została wywołana.
Test `test_W_Q7_passed_candidate_from_history_read_without_cost` sprawdza koszt i przyjęcie, pola nie sprawdza.

**Q2-24 (II-Plus).** Karta `nashpobench2plus.md` §4, wiersz W-N11 („granice HV zapisane z hashem”); interfejsy §10
I-N3 (`load_hv_bounds() -> dict`, „sha256”). Skąd `load_hv_bounds` bierze ścieżkę i oczekiwany hash:
(A) czyta `HV_BOUNDS_FILE` i `HV_BOUNDS_SHA256` modułu w chwili wywołania — test może podmienić plik
(`monkeypatch`) i oczekiwać `ValueError`;
(B) wartości ustalone przy imporcie (np. argument domyślny) — podmiana nie działa i test odmowy wymaga innego wejścia
(np. `load_hv_bounds(path=..., expected_sha256=...)`).
Test `test_W_N11_load_hv_bounds_rejects_other_hash` zakłada (A), oznaczony `needs_clarification("Q2-24")`.

**Q2-25 (tabela par).** Karta `domain-graph-pairs.md` §4, wiersz W-P8 („flaga »źródła sprzeczne (k z n)«”);
odpowiedź Q2-18 (d), (e). Co oznacza n:
(A) n = liczba prac głosujących (= `len(papers)`, bez prac R-6, `unclear` i wstrzymanych);
(B) n = liczba wszystkich prac z twierdzeniami o parze (z wstrzymanymi, R-6, `unclear`).
Testy sprawdzają napis flagi tylko w układach, gdzie (A) i (B) dają to samo (wszystkie prace głosują).
Również k przy remisie (np. 2 : 2): liczba prac jednej strony (2), bo nie ma mniejszości — test zakłada
„źródła sprzeczne (2 z 4)”; jeśli k przy remisie ma inne znaczenie, proszę wskazać.

**Q2-26 (tabela par).** Karta `domain-graph-pairs.md` §4, wiersz W-P8 („… z listą prac”); interfejsy §10 I-P1
(`"flag_papers"`). Które prace są w `flag_papers`:
(A) tylko prace przeciwne stanowi większości (k prac z napisu flagi);
(B) wszystkie prace głosujące (n prac).
Przy remisie (stan „brak źródła”) w (A) nie wiadomo, która strona jest „przeciwna”. Test
`test_W_P8_flag_papers_lists_opposing_papers` zakłada (A) w układzie bez remisu, oznaczony
`needs_clarification("Q2-26")`; przy remisie `flag_papers` nie jest sprawdzane.

**Q2-27 (II-Plus).** Karta `nashpobench2plus.md` §4, wiersz W-N12; odpowiedź Q2-13 (b) („wszystkie pliki modeli
wczytywane przez API przy konstrukcji (także epoka 200 i `test_acc`, jeśli API je ładuje)”). API ładuje wagi MLP
tylko dla celów obecnych w `mlp_config_epoch{e}.json` (`api.py:303-305`), czego test nie może sprawdzić bez
otwierania danych. Interpretacje:
(A) manifest musi zawierać wagi `valid_acc` i `test_acc` dla epok 12 i 200 (cztery pliki);
(B) manifest zawiera tylko wagi faktycznie wczytane; test wymaga obecności plików bezwarunkowych i wag
`epoch12_valid_acc`, a pozostałe wagi tylko dopuszcza (tak jest teraz, bez oznaczenia, bo (B) zawiera się w (A)).
Czy należy wymagać (A)?

**Q2-28 (tabela par).** Karta `domain-graph-pairs.md` §4, wiersze W-P8 i W-P11; odpowiedź Q2-18 (c) („gdy prac
pomiarowych ≥ analitycznych”). Jak typować pracę, której twierdzenia „zależna” są różnych typów albo mają typ `both`:
(A) praca jest „pomiarowa”, gdy ma choć jedno twierdzenie `measurement`/`both` (zgodnie z `claim_rule_state`: `both`
→ „zależna (nieliniowo)”);
(B) typ pracy = typ przeważający wśród jej twierdzeń, remis → ?;
(C) praca liczy się do obu grup.
Brak testu do rozstrzygnięcia (testy mają jeden typ na pracę).

**Q2-29 (bramka).** Odpowiedź Q2-04 (a) („`iteration` także po ostatniej”) i interfejsy §10 I-G3. Czy iteracja
przerwana budżetem w środku (np. w FIHC albo w mieszaniu) emituje `iteration`:
(A) tak, z `archive_changed` liczonym dla części wykonanej i α po aktualizacji;
(B) nie — „ostatnia” znaczy ostatnią ukończoną (np. przed collapse).
Testy działają przy obu interpretacjach (W-Q8 sprawdza α tylko w iteracjach, po których jest zdarzenie).

## Runda 3 (2026-11-26, po `v006-test-answers.md` „Runda 2” i §10 „Runda 2”)

**Q2-30 (tabela par).** Karta `domain-graph-pairs.md` §4, wiersze W-P8 i W-P11; §10 I-P1 runda 2 („typ pracy
»zależna«: pomiarowa, gdy twierdzeń pomiarowych ≥ analitycznych”); odpowiedź Q2-28 (B). Które twierdzenia pracy
liczą się do tego porównania, gdy praca głosuje „zależna”, ale ma też twierdzenia „niezależna” (np. 2 × zależna,
1 × niezależna):
(A) tylko jej twierdzenia „zależna*” (typ reguły R-1 / R-2 dotyczy zależności);
(B) wszystkie jej twierdzenia, także „niezależna” (np. pomiar niezależności podnosi licznik pomiarowych).
Przykład rozbieżności: praca z 3 × zależna (reguła), 1 × zależna (pomiar), 2 × niezależna (pomiar) głosuje
„zależna” (4 : 2). (A): pomiarowe 1 < analityczne 3 → analityczna; (B): pomiarowe 3 ≥ analityczne 3 → pomiarowa.
Testy nie sprawdzają tego przypadku (typowane prace mają wyłącznie twierdzenia „zależna”).

## Runda 4 (2026-11-26, po `v006-test-answers.md` „Runda 3” i §10 „Runda 3”)

Brak nowych niejasności. Odpowiedź Q2-30 (A) jest jednoznaczna i pokryta testem
`test_W_P8_paper_type_counts_only_its_dependent_claims`.

## Runda 5 (2026-11-27, po pierwszej rundzie implementacji; `g4/v006-g4-answers.md` „→ T2”, §11.4 I-L2)

**Q2-31 (II-Plus, `functional_key`).** Karta `nashpobench2plus.md` §3, wiersz D-N4 („genotypy różne tylko momentum
przy Adamie = osobne ewaluacje o identycznych celach”) i §5 („Duplikaty funkcjonalne przy Adamie (D-N4)”);
interfejsy §11.4 I-L2 (`nhb2plus.functional_key(g) -> tuple`, licznik `functional_duplicates`, R2-D14). Czy klucz
funkcjonalny scala tylko warianty momentum przy Adamie, czy także komórki równoważne strukturalnie (artykuł II-Plus,
s. 5: 4 096 architektur → 1 011 unikalnych po usunięciu równoważnych):
(A) tylko momentum przy Adamie — komórki równoważne, ale z innymi kodami `cellcode_k`, mają różne klucze (surogat
dostaje różne wejścia, więc cele mogą się różnić);
(B) także równoważność komórek — klucz = (klasa równoważności architektury, HP po wyzerowaniu momentum przy Adamie).
Test `test_W_N5_functional_key_merges_only_adam_momentum_variants` sprawdza część wspólną obu interpretacji (Adam
scala momentum; SGD/RMSprop nie scalają; zmiana LR, batch, WD, flip, optymalizatora zmienia klucz), a zmian krawędzi
nie sprawdza.

Zmiany testów z odpowiedzi „→ T2” (I2-02, I2-03, I2-08) nie wymagały pytań.

## Runda 6 (2026-11-27)

Q2-31 rozstrzygnięte: (A) — test `functional_key` sprawdza teraz także zmiany krawędzi. W-N3 dostosowany do
poprawki karty (f1 = 100 − `valid_acc`, I2-11). Nowych niejasności brak.
