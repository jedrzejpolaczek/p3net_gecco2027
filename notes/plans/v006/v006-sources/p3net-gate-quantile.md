# P3Net-gate-q — P3Net z bramką kwantylową (Q-1)

Status: **ZATWIERDZONA** (2026-11-24, autor projektu). Decyzje D-Q1–D-Q10, własności W-Q1–W-Q12.
Plan: `../v006-plan.md` blok Q (Q-1 karta, Q-2 testy i kod, Q-3 siatka, Q-4 analiza). Decyzje wejściowe:
`../g2/v006-g2-decisions.md` G2-D3 (karta z dokumentów v005; gdzie milczą — reguła Bartnik bez pytania), G2-D11
(predykcje historii przy surogacie względnym). Oznaczenie **[Bartnik, G2-D3]** = uzupełnienie z reguły Bartnik.

## 1. Po co to ramię

Prerejestracja v005, §1 Q2 (b), opisała P3Net-gate jako „quantile acceptance gate”, a uruchomiony kod nie miał kwantyla:
krok mieszania był oceniany naprawdę, gdy jego *predykcja* przechodziła regułę akceptacji MO-GOMEA (D-1 b)
(`notes/archive/v005/plans/v005-preregistration.md` §8.5 pkt 5; `notes/archive/v005/plans/v005-sources/p3net.md`
Z-G1) [SPR]. Ramię P3Net-gate-q realizuje obiecaną bramkę kwantylową i domyka §8.5 (plan Q-4).

## 2. Źródła

- **Dokumenty v005 (pierwszeństwo, G2-D3):** `p3net.md` D-3 a („prawdziwa ewaluacja tylko, gdy surogat przewiduje
  poprawę (z progiem); porównania na prawdziwych wartościach, gdy oba je mają”), Z-G1, W17; `p3net-surrogate.md`
  R4 (ten sam surogat co P3Net), S-7 a (przeuczanie po każdej prawdziwej ewaluacji), §1 tabela (bramka na kwantylu
  predykcji: Dushatskiy i in., GECCO'21, SA-P3-GOMEA, §2.4.1; Bartnik 2026, Alg. 7–8); prerejestracja v005 §1 Q2 (b),
  §8.5 pkt 5 [SPR].
- **Reguła Bartnik:** karta `notes/archive/v005/plans/v005-sources/bartnik-mo-sa-p3-gomea.md` B5, B6, B7, B10, Z-B1′,
  Z-B3; kod `implementation/lib/src/p3net/v005/bartnik.py:7-16`, `73-75` [SPR].
- **Kod bazowy P3Net-gate v005:** `implementation/lib/src/p3net/v005/p3/engine.py:153-181` (`_mix_gate`, `_refit`),
  `p3/mixing.py:62-69` (`mogomea_accept`), `methods.py:27-31` (`P3NetGate`) [SPR]. Kod v005 nietknięty (R2-D17);
  ramię = nowy kod w `p3net/v006/`.

## 3. Algorytm

Wszystko jak P3Net-gate v005 (silnik P3, surogat parowy, pierwszy FIHC na prawdziwych ewaluacjach, mieszanie
z poziomami piramidy), z wyjątkiem reguły bramki (D-Q2–D-Q4), przeuczania (D-Q6) i zatrzymania (D-Q8).

Krok mieszania, który zmienia rozwiązanie i daje poprawny genotyp:
1. Przeucz surogat, jeśli historia prawdziwych ewaluacji urosła od ostatniego dopasowania (D-Q6).
2. Kotwica a = bieżące rozwiązanie z prawdziwymi celami. Predykcja kandydata p_c = `predict_chain(a, [c])`,
   predykcje historii p_h = `predict_chain(a, [h])` dla każdego h z H_t (D-Q3); wszystko w skali log.
3. Dla każdego celu j: próg T_j = (1 − α)-kwantyl {p_h,j} (D-Q2, D-Q4).
4. Kandydat przechodzi bramkę, gdy p_c,j < T_j dla **obu** celów (D-Q2).
5. Kandydat przepuszczony: prawdziwa ewaluacja; przyjęcie wg D-1 b na prawdziwych wartościach (D-Q5). Odrzucony: krok
   nie kosztuje ewaluacji i nie jest stosowany.
6. Po iteracji (D-Q7): archiwum bez zmian → α ← α · γ; zmiana → α ← 1.

## 4. Decyzje

| ID | Decyzja | Źródło |
|---|---|---|
| **D-Q1** | Zakres bramki: tylko kroki mieszania po pierwszym FIHC, zmieniające rozwiązanie, z poprawnym genotypem; bramka działa także dla kandydata już w H_t (jego wartość nie jest wtedy odczytywana) | Z-G1 (1), (4); W17 |
| **D-Q2** | Bramka: kandydat przechodzi, gdy na **obu** celach predykcja jest ściśle lepsza (minimalizacja) niż (1 − α)-kwantyl predykcji dla rozwiązań ocenionych naprawdę; bez dodatkowego warunku „przewidywana poprawa” | **[Bartnik, G2-D3]** Z-B1′, B10; D-3 a mówi tylko „z progiem” |
| **D-Q3** | Predykcje historii: każda pozycja H_t przewidywana względem tej samej kotwicy co kandydat (bieżące rozwiązanie), łańcuch długości 1 | G2-D11 |
| **D-Q4** | Kwantyl: numpy `method="linear"`, na wartościach w skali log (skala surogatu P3Net) | **[Bartnik, G2-D3]** `bartnik.py:73-75` (Q-12); skala log: `engine.py:37-38`, `163` |
| **D-Q5** | Decyzja po prawdziwej ewaluacji: `mogomea_accept` (D-1 b) na prawdziwych wartościach względem bieżącego i archiwum elitarnego | D-3 a; Z-G1 (3); `engine.py:164-167` |
| **D-Q6** | (Odstępstwo także od pracy źródłowej bramki: Dushatskiy i in. GECCO'21 §2.4.1 przeucza raz na rozwiązanie (poprawka opisowa 2026-11-28, decyzja autora; recenzja 3), 3A F12.) Przeuczanie: przed każdą predykcją bramki, jeśli od ostatniego dopasowania przybyła prawdziwa ewaluacja albo zmieniło się drzewo (S-7 a); **różnica wobec kodu v005**, który przeuczał raz przed poziomem (`engine.py:104`, §8.5) | S-7 a; **[Bartnik, G2-D3]** B6; G2-D3 (karta wygrywa z kodem v005) |
| **D-Q7** | Relaksacja: α = 1 na starcie runu; po każdej iteracji (= jedno nowe rozwiązanie przechodzi przez piramidę) α ← α · 0,999, gdy archiwum elitarne się nie zmieniło, α ← 1, gdy się zmieniło | **[Bartnik, G2-D3]** B5, Z-B3; `bartnik.py:7-8` |
| **D-Q8** | Zatrzymanie: budżet albo 1 000 kolejnych iteracji bez nowej prawdziwej ewaluacji; powód zatrzymania w logu | **[Bartnik, G2-D3]** B7 |
| **D-Q9** | Bez rozgrzewki 20 % budżetu (Bartnik B-2 a): w P3Net rolę danych startowych pełni pierwszy FIHC na prawdziwych ewaluacjach | dokumenty v005: W17 (bramka dopiero po pierwszym FIHC) |
| **D-Q10** | Surogat: ten sam surogat parowy co P3Net i P3Net-gate (R4), bez zmian hiperparametrów | `p3net-surrogate.md` R4 |

## 5. Własności do sprawdzenia testami (poziom 1)

| ID | Własność |
|---|---|
| W-Q1 | α = 1: kandydat przechodzi tylko, gdy jego predykcja jest lepsza od wszystkich predykcji historii na obu celach |
| W-Q2 | Kandydat lepszy na jednym celu i gorszy od progu na drugim nie przechodzi |
| W-Q3 | Równość z progiem nie przechodzi (nierówność ścisła) |
| W-Q4 | Próg = `numpy.quantile(…, 1 − α, method="linear")` na predykcjach historii w skali log, osobno dla każdego celu |
| W-Q5 | Predykcje historii liczone względem tej samej kotwicy co kandydat; zmiana kotwicy zmienia wszystkie predykcje |
| W-Q6 | Odrzucony krok: zero prawdziwych ewaluacji, rozwiązanie bez zmian |
| W-Q7 | Przepuszczony krok: jedna prawdziwa ewaluacja (albo odczyt z H_t bez kosztu), przyjęcie wg `mogomea_accept` na prawdziwych wartościach |
| W-Q8 | α: × 0,999 po iteracji bez zmiany archiwum; reset do 1 po zmianie; α niezależne między runami |
| W-Q9 | Surogat przeuczony przed predykcją, gdy historia urosła od ostatniego dopasowania; nieprzeuczony, gdy nie |
| W-Q10 | 1 000 kolejnych iteracji bez prawdziwej ewaluacji kończy run z powodem `exploration_collapse` w logu |
| W-Q11 | Kroki bez zmiany lub z niepoprawnym genotypem nie przechodzą przez bramkę i nie kosztują ewaluacji |
| W-Q12 | Skrajność: bramka przyjmująca wszystko (próg = +∞) daje historię identyczną z P3Net-gate v005 przy bramce przyjmującej wszystko (porównanie z W17) |

## 6. Koszt i ryzyka

- Predykcje historii: ≤ 350 predykcji surogatu na krok bramki [SZACUNEK]; przeuczanie po każdej prawdziwej ewaluacji
  zamiast raz na poziom — koszt czasu ramienia rośnie; mierzony po Q-2 (R3-Q3: NB201 cifar100 i ImageNet16-120,
  seedy 31–33, tylko czas i awarie).
- Dwie zmiany naraz wobec P3Net-gate v005 (kwantyl i przeuczanie). Porównanie Q-4 z P3Net-gate v005 mierzy łączny efekt
  obu; do Limitations [MÓJ WNIOSEK].
- Zatrzymanie D-Q8 może zakończyć run przed budżetem; raport podaje liczbę takich runów.

## 7. Pytania do autora

Brak. Jedyna luka, której reguła Bartnik nie zamykała (predykcje historii przy surogacie względnym), rozstrzygnięta
w G2-D11.
