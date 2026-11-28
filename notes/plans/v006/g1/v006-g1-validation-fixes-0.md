# v006 G1 — weryfikacja raportu walidacyjnego i propozycje napraw (2026-11-22)

Wejście: `v006-g1-review.md` (33 znaleziska, 16 sprzeczności, §2 „zależność od a–d”). Plików repozytorium nie zmieniano;
jedyny zapis = ten plik. Odwołania `dec:` = `v006-g1-decisions.md`, `plan:` = `v006-plan.md`. Oznaczenia: **[SPR]**
sprawdzone przeze mnie w pliku / PDF-ie / rekordach; **NIESPRAWDZONE** — nie sprawdziłem. Rachunki na rekordach
`implementation/experiments/results/runs/c674c91e/` (tylko odczyt, sekundy CPU).

**Rewizja 2026-11-22 (po drugiej opinii, 7 punktów):** zmienione D1 (test warstwowy), D2 (cel i miara odsetka;
ostateczna wersja celu — Rewizja 2), D6 (iii) i (v), D10 (bez nowego ramienia, doprecyzowana reguła), D14 (decyzja N-2,
(b) niewykonalne), D16 (przegląd całej tabeli), P4 (rozbicie kosztu), werdykt #17, §5, §7.

**Rewizja 2 (2026-11-22, po rewizji recenzji):** D2 → cel C (mediana kanonicznego P3 przy b = 50), horyzont 100; D1 —
moce przy α = 0,025; D6 (v) → pojedyncza replika dla D i N; D10 — rekordy v005 nie zastępują V0-wiernego; D14 — (b′)
z recenzji oceniona jako niewykonalna przy Z-7; D16 — zgodność z symulacją recenzji; P4 — CPU mostu i ryzyko awarii;
D17, D18 — 0,027 s / zapytanie sprawdzone; §5 — lista zgodności i rozbieżności z recenzją; §7. **Rewizja 3
(2026-11-22, po drugiej rewizji recenzji):** §5 — rozbieżności zamknięte, lista drobnych usterek recenzji.
**Rewizja 4 (2026-11-22, uwagi do pliku, 3 punkty):** nowe D19 (hipotezy a miejsce działania mechanizmu; rachunki na
rekordach `c674c91e`); D2 — opis celu C; D4, D5, D9, P4 — selekcja θ i krzywe P4 przy b = 100 (koszt toru G ≈ 8 zamiast
≈ 19 worker-h); D6 (v)(d) — seedy NB201 sprawdzone; D10 — zastrzeżenie dla NKG; D1, D2 — „wymaga PDF-u”; usunięte
nieaktualne zdania (§4 wstęp, D6); §8 — odpowiedzi na uwagi.
**Rewizja 5 (2026-11-22, uwagi do Rewizji 4, 4 punkty):** D19 — opcja (iv′) i rekomendacja (iv′) zamiast (iii);
kierunek θ\* per opcja i lista zmienianych wpisów rejestru; skutki odpowiedzi „nie” na b) / c) (także §5). D2 — opcja
(d): trzy cele w horyzoncie 100 i miara zagregowana, rekomendacja (d). §8 — tabela odpowiedzi.
**Rewizja 6 (2026-11-22, uwagi do Rewizji 5, 3 punkty):** D19 — górna granica efektu i moc hipotezy zastępczej (KG,
horyzont 350), nowa zastępcza: miara zagregowana @100/@200/@350 + pilotaż KG na seedach deweloperskich; rozdzielenie
„nie” na b) na (b-1) / (b-2); P11 — lista decyzji opartych na rekordach `c674c91e`; §5, §8.
**Rewizja 7 (2026-11-22):** D19 — pilotaż KG vs V0 tylko na konfiguracjach selekcji z D5 (G1-T6), koszt ≈ 1,1 worker-h
albo 0 przy selekcji na KG przy b = 350; §8.
**Rewizja 8 (2026-11-22):** D19 — korekta przesłanek (iii) vs (iv′) (margines, moc i struktura testów z v005),
opcja (iii″), procedura łączna TOST z symulacją mocy, rekomendacja wycofana (decyzja autora); Romano 2006 — wymaga
PDF-u; §8.
**Rewizja 9 (2026-11-22):** D2 (d) — uzasadnienie bez porównania z; D10 — leniwa dominacja rozdzielana logiem (nowa
miara G1-T7); D19 (iii″) — interpretacja werdyktów TOST i wpływ na G1-5 (dwie nowe miary G1-T7); §8.
**Rewizja 10 (2026-11-22):** D19 — tabela 2 × 4 (H1 × werdykt KG) dla G1-5; sformułowanie wiersza „equivalent”;
„KG wolniejszy” warunkowo także w kolumnie G1-5; pełna ścieżka i poprawiony zakres linii `elympus.py`; §8.

## 1. Podsumowanie

Z 33 znalezisk 22 potwierdzam, 11 częściowo, 0 odrzucam, 0 nierozstrzygalnych; 16 sprzeczności z §3 raportu też się
zgadza (nr 2 częściowo). Dwie sprawy dodaję sam: brak procedury pomiaru bazy na JAHS (+A) i „X % HV” w G1-T7, choć 6 z
9 przestrzeni ma IGD+ (+B). Żadne znalezisko nie unieważnia baseline'ów v005 ani treningów G1-15, więc nic nie wymaga
przeliczeń (brak KRYTYCZNYCH w sensie kosztu). Zamknięcie G1 blokują przede wszystkim decyzje D1–D6 i D19: hipoteza
główna, miara główna, budżety, reguła wyboru θ\*, zagnieżdżenie rotacji, specyfikacja D i q oraz dopasowanie hipotez do
miejsca działania mechanizmu (przy b ≤ 100 KG różni się od V0 prawie wyłącznie rzadszym RLL, D19). Mają wspólną przyczynę:
reguła decyzji eksperymentu i definicja pomiaru nie są zapisane jako algorytm (§5). Blokują też D7 (wersje zepsute), D8
(NKG na brzegach), D13 (f2 na NHB-II-Plus) i D18 (pomiar JAHS), bo od nich zależą treść ramion i źródła bazy.
Pozostałe decyzje (D9–D12, D14–D17) też muszą zapaść w G1, ale nie zależy od nich nic innego. Propozycje porządkowe
(§3) można zatwierdzić jednym ruchem; P4 warto wdrożyć dopiero po D1, D3, D5 i D19, bo zmienia liczby kosztu (tor G
≈ 8 worker-h przy rekomendowanych opcjach i selekcji θ przy b = 100; ≈ 16 przy D19 (i); do ≈ 37 przy awariach mostu
JAHS jak w v005).

## 2. Tabela weryfikacji

| # | Werdykt | Uzasadnienie z dowodem |
|---|---|---|
| 1 | POTWIERDZONE | dec:48 (K2: „oszczędność ewaluacji i jakość”), dec:84 (T7), dec:94 (O1) — nigdzie reguły łączenia, poziomu (fold / przestrzeń / budżet) ani remisu. Żaden późniejszy dopisek tego nie uzupełnia. → D4 |
| 2 | CZĘŚCIOWO | Zasada istnieje: G1-T6 (dec:83) „żadna wartość z instancji testowej nie wpływa na bazę ani na θ” wyklucza wariant niezagnieżdżony. Brakuje procedury: skład bazy w runach selekcji, liczba konfiguracji, koszt. Liczba 20 konfiguracji się zgadza (JAHS 3×2, FCNet 4×3, NB201 2). → D5 |
| 3 | POTWIERDZONE | `v005-preregistration.md:83-84` [SPR]: cel = X % „best median final quality in the cell” (zależy od zbioru ramion); dec:84 nie podaje X, odniesienia, cenzurowania ani testu. Dodatkowo (+B): T7 mówi „X % HV”, a w `per_run.csv` [SPR] HV ma tylko JAHS ×3, pozostałe 6 przestrzeni ma IGD+. → D2 |
| 4 | POTWIERDZONE | dec:42, dec:80: tylko nazwy „słaba / zła / losowa”; propozycja treści jest wyłącznie w options T5 (`v006-g0-options.md:178-180`) jako [MÓJ WNIOSEK], bez liczb. → D7 |
| 5 | POTWIERDZONE | `nhb_dep.py:37-64` [SPR]: D(g←v) skierowane; `elympus.py:126-128` [SPR]: RLL dodaje krawędź w obie strony. Dodatkowo G1-7 (dec:41) nie mówi, **które** D (D_rank czy D_argmin; L1–L3 liczą oba). → D6 |
| 6 | POTWIERDZONE | dec:94: „q = 100 % (= θ = 0, pełny graf)” vs dec:41: „krawędź, gdy D > θ”. JAHS f2: F-6 (`options:69-72`) → D_rank = 0 dla wszystkich 45 par; FCNet f2: 8/72 par z D_rank = 0 tylko na protein i slice (`domain-knowledge` L6 [SPR]). Brak reguły remisów — przy JAHS f2 wszystkie 45 par mają remis. → D6 |
| 7 | POTWIERDZONE | dec:100 (O7, NKG: decyduje max D) vs dec:107 (O9 (i): NKG-zamknięty = KG przy θ\*, czyli średnia D). Obie decyzje z 2026-11-22; O9 stoi niżej w rejestrze i jest bardziej szczegółowa, więc obowiązuje. Usterka jest w zapisie O7. → P1 |
| 8 | CZĘŚCIOWO | Prawda: `_ordering` porównuje z f[0] (`elympus.py:86-87` [SPR]), a indeks 0 = `none` w JAHS (`nas_genotype.py:29-30`) i NB201 (`nas_bench_201_genotype.py:30`) [SPR]; NHB ma `none` = 3. Nie całkiem: `none` unieważnia komórkę tylko wtedy, gdy przerywa wszystkie ścieżki, nie zawsze. G1-O3 (dec:96) już mówi „porównania i weryfikacja porządku tylko na wartościach poprawnych”; brakuje wyboru punktu odniesienia i oznaczenia zależności od d). → D12, P10 |
| 9 | CZĘŚCIOWO | `elympus.py:175-176` [SPR]: `vig_empty` = puste **wszystkie** VIG obu celów. Reguła (1) zadziała więc tylko przy q\* = 0 % albo w punkcie q = 0 % krzywej P4 NKG-zamkniętego, a nie przy każdym θ\*. Brak priorytetu reguł jest prawdziwy. → D8 |
| 10 | POTWIERDZONE | Raport G0 §4.7 (`elympus-report:135`) przewiduje tylko logowanie „błędów wiedzy”, bez reguły zachowania. Ważne też dla NKG-zamkniętego: `_check_circuits` (`elympus.py:224-234` [SPR]) weryfikuje zawsze (`verify=True`), więc RLL może odkryć krawędź wbrew zadeklarowanej niezależności. → D8 |
| 11 | POTWIERDZONE (P3) | `stepper.py:85-95` i `common.py:103-109` [SPR]: cache i budżet kluczowane genotypem, więc genotypy różne tylko nieaktywnym momentum płacą dwa razy. G1-O14 (dec:122) chroni tylko FIHC-eLyMPuS. Czy pozostałe ramiona (N-5) kluczują tak samo — NIESPRAWDZONE. → D14 |
| 12 | POTWIERDZONE | Raport G0 §3 i §6 opiera się na rekordach `c674c91e` (seedy 62–91); plan:12 i plan:45 przewidują ramiona v006 na 62–91. Seedy 92–121 zajęło E1 (`v005-preregistration.md:155` [SPR]), więc pierwsze świeże to 122+ (seed 200 = pilotaż E1). → D11 |
| 13 | POTWIERDZONE | L1–L3 i L5–L6 liczone na tablicach testowych (`domain-knowledge` §C.2 [SPR]); G1-7 powołuje L6, O11 powołuje L5. Zdanie `limitations/main.tex:22` („FCNet … outside the design loop”) [SPR] dotyczy projektu P3Net v005 i tam pozostaje prawdziwe; dla ramion v006 nie. → P11 |
| 14 | POTWIERDZONE | Sprawdziłem szerzej niż raport: **1 620/1 620** par (P3-eLyMPuS i kanoniczne × 9 przestrzeni × 30 seedów × b ∈ {50, 100, 200} vs b = 350): historia genotypów przy b to dokładny prefiks historii przy b = 350 [SPR]. → D3 |
| 15 | CZĘŚCIOWO | Logika się zgadza (G1-1: zmienna pomijana, gdy wszystkie pary znane; O9: niezależna, gdy max D ≤ N). Liczby (NHB 4/56, FCNet 1–5/72, NB201 0–1/30) pochodzą jednak z tablic **testowych** (L1–L3), a nie ze źródeł bazy, więc przewidywanie jest prawdopodobne, ale niezmierzone. → D9 |
| 16 | CZĘŚCIOWO | Kontrola istnieje pośrednio: punkt q = 0 % krzywej P4 dla NKG-zamkniętego (= G pusty, bez weryfikacji). Ale (i) rejestr nie mówi, czy krzywą P4 liczy się także dla NKG-zamkniętego; (ii) reguła (1) z #9 wymusiłaby w tym punkcie weryfikację. → D8, D9 |
| 17 | CZĘŚCIOWO | Odstępstwo prawdziwe: plan:50-53 („wierne P3-eLyMPuS”, zmienia się tylko graf i polityka weryfikacji) vs dec:78 (T1 pyt. 2 (b): leniwa dominacja także w V0). Przyczyną sporu jest niejednoznaczna reguła T1, nie kod: przy regule dosłownej pominięcie pytania o f1 (`elympus.py:204-206` [SPR]) to brak wpisu f1 i brak RLL dla f1, więc trajektoria się zmienia. Przy regule doprecyzowanej (f1 pomijane tylko, gdy odpowiedź o f2 pochodzi z pamięci bez weryfikacji) wywołanie weryfikowane jest identyczne z wiernym, bo f1 z tej samej ewaluacji trafia w cache (`common.py:103-105`). Teza recenzji „≈ 0” jest wtedy prawdziwa: przy b ≤ 100 3. wywołanie FIHC osiąga 9/540 runów (rekordy, `events.fihc_end ≥ 2`) [SPR]. → D10 |
| 18 | POTWIERDZONE | PDF Klein–Hutter s. 5 [SPR]: „a certain value, 0.0005 in this case, can be used for all all datasets whereas … activation functions, need to be set differently” — to niezmienność najlepszej wartości między zbiorami. `domain-knowledge` R1-e sam to zaznacza: „porównanie między zbiorami, nie między zmiennymi”. → P2 |
| 19 | POTWIERDZONE | PDF NHB-II-Plus s. 5 [SPR]: „Since inference time is independent of the training hyperparameters, we can provide a lookup table”; s. 6: XGBoost dla „training time”. Protokół SGD-Nesterov 0,9 i WD 5e-4 jest w PDF-ie **NHB-II** s. 6 [SPR], nie II-Plus (drobna pomyłka raportu). f2 dla II-Plus jest otwarte w N-2 (plan:110: „wybór urządzenia dla f2”). → D13 |
| 20 | POTWIERDZONE | Adapter `substrates/nas_bench_201.py:57` przyjmuje cifar100 / ImageNet16-120 [SPR], ale `NB201Energy` ma jedną tablicę (`benchmarks.py:23-24`, `nb201_energy.json`) [SPR]; plan G4 (plan:43) nie wymienia tablic energii per zbiór. → P6 |
| 21 | CZĘŚCIOWO | Prawda: NB201 ma tylko pary krawędź–krawędź (stałe LR i batch), a wycinek ma 12 epok i pary z LR / batch. Kołowości nie ma, jeśli kryterium stabilności obejmuje **całą siatkę q**; dec:98 tego nie mówi. → D15 |
| 22 | POTWIERDZONE | plan:35 vs dec:98 (O5, „w G3”), dec:99 (O6, „pomiar w G3”), dec:61 (D7-2, „pomiar na JAHS w G3”); L5 „do powtórzenia w G3”. → P3 |
| 23 | CZĘŚCIOWO | Nazwy 13 kroków są wymienione (dec:33-36), ale bez wejść, wyjść i kolejności. Kitchenham [SPR, strony PDF 28 i 41]: „supervisors could perform data extraction on a random sample … Alternatively, a test-retest process”. Numery sekcji §6.2.3 / §6.4.3 — NIESPRAWDZONE. → D16 |
| 24 | POTWIERDZONE | `elympus.py:89-97` [SPR]: RLL rusza tylko, gdy `_find` znajdzie wpis o innym porządku; większy kontekst g oznacza rzadsze trafienie, a więc rzadsze RLL także w wywołaniach weryfikowanych. Zdanie raportu G0 (`elympus-report:14-15`) „tylko linkage piramidy” jest za mocne. → P7 |
| 25 | POTWIERDZONE (FAKT, nie OCENA) | `nhb_dep.py:59-63` [SPR]: `.any(-1)` po k(k−1)/2 porównaniach g, więc D_rank rośnie z k. N_rank rośnie podobnie, ale ranking top q % porównuje surowe D między zmiennymi o różnym k. → D6 |
| 26 | POTWIERDZONE | Przeliczone [SPR] na `per_run.csv`: MWU dwustronny bez korekty p < 0,05 w **3/36** komórek, **0/18** przy b ≤ 100; `q7_elympus.csv`: δ < 0 w 33/36, max \|δ\| przy b ≤ 100 = 0,209. Q7 było w prerejestracji v005 opisowe (`v005-preregistration.md:28` [SPR]). → P14, D1 |
| 27 | POTWIERDZONE (rachunek) | n = 30 na grupę, α = 0,05, moc 0,8 → d ≈ 0,74 → δ = 2Φ(d/√2) − 1 ≈ 0,40 [mój rachunek, zgodny]. Że różnice między ramionami v006 będą tego rzędu co w v005 — OCENA raportu, prawdopodobna. → D1 |
| 28 | POTWIERDZONE | `cost_to_target.csv` [SPR], b ∈ {50, 100}: cel 90 % osiąga 33–38 % runów (P3-eLyMPuS 33–36 %, kanoniczne 35–38 %), cel 99 % — 15–18 %. → D2 |
| 29 | POTWIERDZONE | `fcnet_dep.py:107-108` [SPR]: D na średniej z 4 seedów, N na połówkach 2 + 2; `nb201_dep.py:96-97` [SPR]: D na średniej, N z pojedynczych seedów. Dla FCNet G0 to odnotowuje („N raczej zawyżony”), dla NB201 nie; skutku dla reguły O9 (max D ≤ N) nigdzie nie opisano. → D6 |
| 30 | CZĘŚCIOWO | `nb201_to_nhb.py:37-38, 76` [SPR] potwierdza zależność danych, ale G0 L5 sam to zaznacza („0,993 — zawyżone, bo dane nie są niezależne”), a odczyt L5 nie opiera się na tym kontraście. Do zrobienia przy powtórce L5. → P8 |
| 31 | POTWIERDZONE (OCENA zasadna) | `elympus-report:135`: trafność „mierzona na weryfikowanych wywołaniach”; w NKG niezależne pary nie są weryfikowane, więc błędy tam, gdzie mają skutek, nie zostaną zmierzone. → D17 |
| 32 | CZĘŚCIOWO | Tabela Z (plan:23-29) cytuje F1, F2, F4–F8, F10; F3 (claim C-15) i F9 nie są wymienione z nazwy (`v005-audit-cards.md:23, 29` [SPR]), choć Z-1/Z-2 i G5 je obejmują. Wniosek „zamknąć luki w G1” = ten plik; osobnej naprawy nie trzeba. |
| 33 | CZĘŚCIOWO | `literature:160`: „b ≥ 200” stoi w kolumnie „Wniosek dla v006”, co jest poprawne; `literature:193` przypisuje to Sadowskiemu, co jest błędem. PDF Sadowski s. 6 [SPR]: tylko „unnecessary overhead with small population sizes”. Baluja: `literature:31` „(abstrakty)” vs §6.2 l. 161 (pełny tekst) — potwierdzone. → P9 |
| +A | (moje) | G1-10 (b) „pełny pomiar tablicy innego zbioru” dla JAHS = surogat 5⁶·8·6·3·2 = 4 500 000 konfiguracji na zbiór [SPR, `nas_genotype.py:37-43`]. Liczba kontekstów i procedura nieustalone; G1-O5 dotyczy tylko wycinka G1-15. → D18 |
| +B | (moje) | zob. #3. → D2 |

**Sprzeczności z §3 raportu:** 1, 3, 9, 10 — POTWIERDZONE (nieaktualne liczby, → P4, P5). 2 — CZĘŚCIOWO (0,6 h z
G1-14 nie obejmuje ładowania mostu JAHS, a 2–5 h z planu obejmuje, więc to dwa szacunki o różnym zakresie, → P4).
4 → D4; 5 = #6; 6 = #7; 7 → CZĘŚCIOWO (NKG-zamknięty odkrywa przez CheckCircuits, → D8); 8 = #17; 11 = #22;
12 = #12/#13; 13 = #18; 14 → P13; 15 = #26; 16 = #33.

**Zależność od a–d (§2 raportu):** G1-1 i G1-T3 od a) i b) — POTWIERDZONE (treść a–d: `domain-knowledge:624-627`
[SPR]); G1-O3 i D_rank od d) — POTWIERDZONE; G0-A1 a leniwa dominacja — CZĘŚCIOWO. Leniwa dominacja nadal przyjmuje
ruch tylko przy dominacji, więc argument G0-A1 obowiązuje bez zmian; trzeba to tylko dopisać do W. → P10

## 3. Propozycje porządkowe (do zatwierdzenia jednym ruchem)

Żadna nie zmienia treści decyzji.

| # | Znalezisko | Miejsce | Przed | Po |
|---|---|---|---|---|
| P1 | #7 | dec:100 (G1-O7, kolumna Stan) | „**NKG:** para niezależna tylko, gdy słaba we wszystkich źródłach (decyduje maksimum D)” | „**NKG-1/x:** para niezależna tylko, gdy słaba we wszystkich źródłach (decyduje maksimum D; „słaba” = max D ≤ N, G1-O9 B); **NKG-zamknięty:** G = KG przy θ\* (średnia D), pozostałe pary niezależne (G1-O9 (i))” |
| P2 | #18 | dec:47 (G1-13, „Źródła, reguły ogólne”) | „Klein, Hutter 2019 §4.3 (najlepszy init LR ten sam na 4 zbiorach FCNet); ” | usunąć; w „Źródła, reguły specyficzne” dopisać po „rozmiary warstw różne między zbiorami”: „ — porównanie najlepszych konfiguracji między zbiorami, nie reguła zależności między zmiennymi (R1-e)”. Analogicznie `domain-knowledge` D.9 (l. 649–650): usunąć „Klein, Hutter 2019 §4.3 — init LR;” z reguł przenoszących się. Flaga „nasza interpretacja” w G1-13 zostaje |
| P3 | #22 | plan:35 | „Żadnego liczenia przed G6.” | „Żadnego liczenia przed G6, z wyjątkiem tanich pomiarów CPU na danych nietestowych, potrzebnych do zamrożenia prerejestracji (G1-O5 kalibracja n, G1-O6 zgodność struktury NB201, D7-2 / D18 pomiar bazy JAHS, powtórka L5); każdy z kosztem podanym przed startem. Treningi GPU (G1-15) — po G6 (G1-O4).” |
| P4 | sprz. 1, 2, 3, 9 | plan:46 (G7, Koszt); dec:48 (G1-14, Koszt); dec:49 (G1-15) | plan: „jeden wariant = 1 080 runów (9 przestrzeni × 4 budżety × 30 seedów) … 3–4 warianty ≤ 1 dzień”; dec:48: „siatka 8 × 9 przestrzeni × 4 budżety × 30 seedów = 8 640 runów ≈ 4,5 h CPU”; dec:49: „Koszt ~6 200 treningów” | **Wdrożyć po D1, D3, D5 i D19.** **Rewizja 4:** selekcja θ i krzywe P4 przy b = 100 (D4: horyzont miary głównej), przy D19 (ii)–(iv): tor G ≈ ramiona 6,7 + selekcja 0,8 + krzywe P4 0,8 ≈ **8 worker-h** (przy D19 (i) ≈ 16; przy awariach mostu w każdym ramieniu ≈ 8 + 9 × 3,2 ≈ 37); liczby poniżej („selekcja θ ≈ 5,8”, „krzywe ≈ 6”, „19”, „48”) dotyczą wariantu z selekcją i krzywymi przy b = 350. Przy D1 (b), D3 (a), D5 (a), D9 (a): plan G7: „9 ramion × 10 przestrzeni × 60 seedów, tylko b = 350 (D3). Na ramię (b = 350, 9 przestrzeni v005, 270 runów, rekordy `c674c91e`): `wall_seconds` 1 334 s = zapytania do benchmarku 1 231 s + optymalizator 103 s; JAHS 1 246 s, w tym oczekiwanie na załadowanie mostu 301 s (`surrogate_load_seconds` — mierzony wewnątrz pierwszego zapytania, więc zawarty w wall: `measurement/resources.py:6-11`, `jahs_bench_201.py:318-347`); NB201 74 s, NHB 11 s, FCNet 3 s. Tor G razem: ramiona ≈ 6,7 + selekcja θ ≈ 5,8 + krzywe P4 (KG, NKG-zamknięty) ≈ 6 ≈ **19 worker-h ≈ 3–4 h zegara przy 6 workerach**. Założenia: czasy z v005 (6 workerów na 16 vCPU, most dzielony z innymi metodami); zimny start mostu poza runami i NHB-II-Plus NIESPRAWDZONE; pilotaż kosztu przed G7. Poza wall: CPU mostu JAHS na innych rdzeniach — mediana `bridge_cpu_seconds` na run b = 350: C10 17 s, CRC 56 s, FMN 56 s [SPR] (recenzja przyjęła 17 s dla wszystkich) → ≤ 1,1 h CPU na ramię; to górna granica, bo most dzielony obsługiwał w tym czasie też inne workery. **Ryzyko awarii mostu:** w v005 9 000 linii FAIL, wszystkie JAHS; ramię P3-eLyMPuS — 360 [SPR, `logs/worker-*.log`], ≈ 3,2 worker-h straty (recenzja §4); przy awarii w każdym ramieniu tor G ≈ 19 + 9 × 3,2 ≈ 48 worker-h. Ochrona: sprawdzenie mostu przed etapem i zatrzymanie etapu po pierwszej awarii mostu (recenzja §4). Wcześniejsze 2–5 h na ramię (plan:46) nie ma pomiaru ładowania mostu”; dec:48: „selekcja θ: 20 konfiguracji (D5) × 8 q × 30 seedów dev, b = 350 = 4 800 runów ≈ 6 worker-h (JAHS ≈ 5,5 h)”; dec:49: „Koszt 417 · n · s treningów (G1-O5; n = 8, s = 2 → 6 672)” |
| P5 | sprz. 10 | plan:55-56 | „(a) jeśli zasianie grafu wymaga zmiany `v005/elympus.py`, puste eLyMPuS trzeba przeliczyć (tanie, ~2–5 h) — wtedy porównanie pusty vs zasiany z tego samego kodu;” | „(a) ~~…~~ rozstrzygnięte w G0-6 (ii): V0 przeliczane zawsze na kodzie v006, porównanie pusty vs zasiany z tego samego kodu;” |
| P6 | #20 | plan:43 (G4, Co) | „(graf → VIG, warianty, logowanie: …)” | dopisać: „; adaptery NB201 cifar100 i ImageNet16-120 z tablicą energii HW-NAS-Bench per zbiór (G1-O6; potrzebne do selekcji θ, G1-14 P3) + W” |
| P7 | #24 | `v006-g0-elympus-report.md:14-15` | „Graf zmienia więc przy b ≤ 100 tylko linkage piramidy, a do mixing prawie nie dochodzi.” | dopisać po zdaniu: „**[ZA MOCNE — korekta 2026-11-22: zasiane krawędzie poszerzają kontekst g, więc `_find` rzadziej trafia i rzadziej uruchamia RecursiveLL także w wywołaniach weryfikowanych (`elympus.py:89-97`); KG może więc oszczędzać na RLL przy b ≤ 100]**” |
| P8 | #30 | `v006-g0-domain-knowledge.md:508` (L5) | „**Do powtórzenia w G3**, gdy będziemy liczyć bazę właściwą (protokół G1-6).” | „… (protokół G1-6); odniesienie szumu na rozłącznych seedach (NHB 555 vs 888), nie 222 vs średnia 3 seedów.” |
| P9 | #33 | `v006-g0-literature.md:31`, `:193` | l. 31: „Baluja, IJAR 2002 i rozdział 2006 (abstrakty)”; l. 193: „efekt dopiero przy b ≥ 200 (Sadowski)” | l. 31: „Baluja, IJAR 2002 (pełny tekst, §6.2)”; l. 193: „brak korzyści z linkage przy małych populacjach (Sadowski); „b ≥ 200” to nasze przełożenie [MÓJ WNIOSEK]” |
| P10 | §2 raportu, #8 | dec:10 (G1-1), dec:80 (G1-T3), dec:96 (G1-O3), dec:69 (G0-A1) | — | G1-1 i G1-T3: dopisać „**Zależne od a) i b)** (mail 2026-11-18)”; G1-O3: „**Zależne od d)** (porządek wartości)”; G0-A1: dopisać do argumentu W „leniwa dominacja (G1-T1 pyt. 2) nie zmienia argumentu: ruch nadal wymaga dominacji, każdy cel porównywany osobno” |
| P11 | #13, sprz. 12 | dec:83 (G1-T6, Stan) | — | dopisać: „Do prerejestracji v006 i Limitations v006 (ograniczenie projektu, nieusuwalne pomiarem): pomiary G0 L1–L6 liczono na tablicach testowych (FCNet ×4, NHB, NB201 cifar10-valid); wpłynęły na G1-7 (L6) i G1-O11 (L5). W v006 FCNet nie jest „outside the design loop” — zdanie `limitations/main.tex:22` dotyczy projektu P3Net v005” **+ (Rewizja 6) lista decyzji projektu v006 opartych na rekordach `c674c91e` (seedy 62–91 = dane testowe v005; to nie wyciek do ramion v006, które biegną na świeżych seedach, D11):**<br>(1) przesłanka i moc: plan:11 / F-3 (Q7, 33/36), D1 (\|δ\| ≤ 0,21 przy b ≤ 100, #26, #27);<br>(2) D2: cele C / @75 / B jako mediany kanonicznego P3 z tych rekordów, wybór celu i horyzontu po cenzurze (#28, tabele D2), wybór (d) po czułości na kontraście zastępczym (z −2,35 vs −1,83);<br>(3) D3: własność prefiksu (1 620/1 620) → jeden run b = 350;<br>(4) D10: liczba wywołań FIHC (9/540) → brak ramienia V0-wiernego;<br>(5) D19: udziały iteracji i RLL, górne granice δ, wybór opcji (iv′) i hipotezy zastępczej (horyzont 350, cele @100 / @200 / @350);<br>(6) G0-6: 0,2–1,9 % ewaluacji niepoprawnych komórek → poprawka kodu v006;<br>(7) raport G0 §3 i F-2 (`v006-g0-elympus-report.md:40-58`, `v006-g0-options.md:61-62`): liczby ukończonych wywołań FIHC → wniosek „zysk musi powstać w 1. wywołaniu FIHC”, czyli motywacja drogi (ii) / NKG (G1-1, G1-5).<br>Tylko do kosztu, bez wpływu na wnioskowanie: P4, D5, D9, D17, D18, G1-14 (Koszt). **Kompletność:** sprawdzone wyszukaniem odwołań do `c674c91e`, `per_run.csv`, `cost_to_target`, `q7_elympus`, `raw/`, `logs/`, zdarzeń w tym pliku oraz `c674c91e` / Q7 w `v006-g1-decisions.md` i `v006-plan.md` [SPR]; D14 cytuje `c674c91e` jako kod N-5, nie dane; w `v006-g0-*.md` i `v006-g0-checks/*.py` odwołania tylko w raporcie G0 (§3) i options (F-2, F-3) — ujęte w (1) i (7) |
| P12 | sprz. 7 | dec:47 (G1-13) | „**zależności specyficzne** dla konkretnego problemu eLyMPuS odkrywa sam w trakcie runu” | dopisać: „(w NKG-zamkniętym tylko przez CheckCircuits — G1-T3; reguła zachowania: D8)” |
| P13 | sprz. 14 | plan:48 (G9, Co) | „Metoda (proposed_optimizer), Setup, …” | dopisać: „Setup: zdanie o NHB-II vs II-Plus (`setup/main.tex:15-17`) do zmiany — II-Plus wchodzi w v006 (G1-T4)” |
| P14 | #26, sprz. 15 | plan:11; `v006-g0-options.md:63` (F-3); `v006-g0-elympus-report.md:56` | plan: „gdzie w v005 P3-eLyMPuS z pustym grafem był gorszy od kanonicznego P3 w 33/36 komórek (Q7)” | „gdzie w v005 P3-eLyMPuS z pustym grafem miał gorszy wynik od kanonicznego P3 w 33/36 komórek co do znaku δ (Q7, opisowe); różnica istotna (MWU, p < 0,05, bez korekty) w 3/36, przy b ≤ 100 w 0/18 (\|δ\| ≤ 0,21)”. W F-3 i w raporcie G0 to samo doprecyzowanie. Sformułowanie celu v006 („ratuje”) → D1 |

## 4. Pytania decyzyjne do autora

Każde pytanie: kontekst, opcje, rekomendacja. Koszty CPU liczone z sumy `wall_seconds` w `per_run.csv` [SPR]: jedno
ramię P3-eLyMPuS przy b = 350 na 9 przestrzeniach v005 = 270 runów ≈ 1 334 s, z czego JAHS 1 246 s (w tym
ładowanie mostu 301 s); przy b = 100 — 178 s, JAHS 165 s, bez ładowania mostu [SPR]. `wall_seconds` obejmuje zapytania
do mostu JAHS i oczekiwanie na jego załadowanie (P4, §7). NHB-II-Plus — NIESPRAWDZONE.

### D1. Przesłanka i hipoteza główna (#26, #27) — DECYZYJNA

**Kontekst.** Plan (plan:11) uzasadnia v006 stratą P3-eLyMPuS „33/36”, ale przy b ≤ 100 żadna różnica nie jest
istotna, a |δ| ≤ 0,21. Przy 30 seedach na ramię test w komórce wykrywa dopiero δ ≈ 0,40. 9 ramion × 10 przestrzeni ×
4 budżety daje ponad 300 testów bez hipotezy głównej.

| Opcja | Treść | Skutki dla rejestru | Koszt | Literatura | Ryzyko |
|---|---|---|---|---|---|
| (a) | Przesłanka: „czy przeniesiona struktura zmniejsza budżet do celu względem V0” (nie „ratuje”). **Dwie hipotezy potwierdzające:** KG vs V0 i NKG-zamknięty vs V0 na mierze D2; **warstwowy test rangowy (van Elteren), warstwa = przestrzeń, jednostka = run**, Holm na 2 hipotezach. Wniosek ograniczony do badanych przestrzeni (efekt stały); spójność między rodzinami (JAHS, FCNet, NB201, NHB, NHB-II-Plus) opisowo: znak i δ per rodzina, bez testu. Testy per komórka eksploracyjne | G1-14 (testy „jak w artykule” → warstwowy), G1-T7; plan:11 | 0 | brak źródła (van Elteren, modele mieszane — brak PDF-u i wpisu w refs.bib [SPR, `notes/articles`]; **wymaga PDF-u przed użyciem w tekście**); Lindauer–Hutter BP5 (ablacja) [s. 9, z raportu, nie sprawdzałem] | przy jednorodnym efekcie 300 runów na ramię (30 × 10), moc 0,8, α = 0,025 (pierwszy krok Holma): wykrywa δ ≈ 0,14 (d = 3,08·√(2/N), δ = 2Φ(d/√2) − 1; przy α = 0,05: 0,13); zgodne z recenzją #27 (δ = 0,15 → moc 0,82). Remisy z cenzury (D2) i efekt niejednorodny obniżają moc |
| (b) | (a) + **60 seedów** na ramiona v006 (porównania v006–v006); porównanie z kanonicznym P3 na 30 rekordach | G1-O2 bez zmian (dev), D11 | ramiona G ×2: ≈ +3,3 worker-h (przy D3 a) | brak źródła | test warstwowy: wykrywalne δ ≈ 0,10 przy α = 0,025 (0,09 przy 0,05; recenzja #27: δ = 0,10 → moc 0,77); w komórce δ ≈ 0,28 zamiast 0,40 (mój rachunek); kanoniczne P3 nadal 30 |
| (c) | Testy per komórka jak v005 (MWU + Holm w komórce), bez hipotezy zbiorczej | — | 0 | prerejestracja v005 | wynik „0 istotnych” jest przewidywalny (#27); zarzut „forking paths” |
| odrzucone | Wilcoxon na δ 10 komórek / test na poziomie rodzin / model mieszany z rodziną jako efektem losowym | — | — | — | Wilcoxon na komórkach zawyża moc, jeśli wniosek ma dotyczyć populacji przestrzeni (7 z 10 przestrzeni w 2 rodzinach — pseudo-replikacja). Na 5 rodzinach Wilcoxon ma min. p dwustronne 2/2⁵ = 0,0625, więc przy α = 0,05 istotność jest nieosiągalna. Model mieszany ≈ t na 5 średnich (df = 4) wymaga efektu ≈ 1,7 SD między rodzinami (mój przybliżony rachunek), a wariancja z 5 poziomów jest niestabilna |

**Rekomendacja: (b).** Test warstwowy z runem jako jednostką nie robi pseudo-replikacji, bo wniosek dotyczy badanych
przestrzeni, i daje moc przy małych efektach; 60 seedów kosztuje kilka worker-h. Zmiana przesłanki z „ratuje” na
„zmniejsza budżet do celu” jest uczciwa wobec #26. **Treść i horyzont obu hipotez — D19** (KG przy b ≤ 100 różni się
od V0 prawie wyłącznie rzadszym RLL).

### D2. Miara główna: budżet do celu (#3, #28, +B) — DECYZYJNA

**Kontekst.** G1-T7 = „ewaluacje do X % HV, jak cost-to-target v005”, ale X nieustalone, cel zależy od zbioru ramion,
6/9 przestrzeni ma IGD+, a przy celu 90 % ~2/3 runów przy b ≤ 100 nie osiąga celu (cenzurowanie).

| Opcja | Treść | Skutki | Koszt | Literatura | Ryzyko |
|---|---|---|---|---|---|
**Odsetek runów, które osiągnęły cel** przy b = 50 / 100 / 200 / 350, kanoniczne P3 / P3-eLyMPuS v005 (`per_run.csv`,
9 przestrzeni; HV na JAHS, IGD+ gdzie indziej; wartość przy b = jakość w chwili b, bo historie są prefiksami, D3) [SPR]:

| Cel (ze stałego odniesienia: rekordy kanonicznego P3 v005, nie zależy od zbioru ramion) | b = 50 | b = 100 | b = 200 | b = 350 | cenzura przy 350 |
|---|---|---|---|---|---|
| A: 95 % mediany przy b = 350 (pierwsza wersja D2) | 0,27 / 0,26 | 0,34 / 0,31 | 0,49 / 0,44 | 0,69 / 0,60 | 0,31 / 0,40 |
| **B: mediana przy b = 100** | 0,26 / 0,22 | 0,50 / 0,40 | 0,86 / 0,74 | 0,98 / 0,93 | **0,02 / 0,07** |
| C: mediana przy b = 50 | 0,50 / 0,45 | 0,79 / 0,69 | 0,97 / 0,91 | 1,00 / 1,00 | 0,00 / 0,00 |

Przy A do b = 100 cel osiąga tylko 31–34 % runów, więc w obszarze hipotezy (b ≤ 100) dominuje cenzura. Przy B z
horyzontem 350 ok. połowa runów osiąga cel dopiero między b = 100 a 350, więc miara nadal mierzy głównie obszar b > 100.
C z horyzontem 100 mierzy wprost obszar hipotezy; cenzura per przestrzeń (P3-eLyMPuS, brak celu przy b = 100) jest
równa: 20–43 % (FCNet 20–43, JAHS 27–40, NB201 27, NHB 23) [SPR, `per_run.csv`; zgodne z recenzją #28 po rewizji]. B i C
nie potrzebują reguły „IGD+ ≤ odniesienie / X”; jej jedynym źródłem jest nasza decyzja v005
(`v005-preregistration.md:84`), bez literatury.

| Opcja | Treść | Skutki | Koszt | Literatura | Ryzyko |
|---|---|---|---|---|---|
| (a) | **Cel C:** mediana końcowej jakości kanonicznego P3 v005 przy b = 50 w komórce (rekordy `c674c91e`; na NHB-II-Plus — kanoniczne P3 z N-5); osiągnięcie: HV ≥ cel albo IGD+ ≤ cel; **horyzont 100**, run bez celu = **101**; horyzont 350 (brak celu = 351) i cel B — eksploracyjnie. Odsetek runów z celem przy b = 50 i 100 — opisowo (ta sama informacja co cenzura na horyzoncie 100) | G1-T7, G1-14 (K2); z D3 (a) jedna trajektoria = jedna wartość na run | 0 | cenzura jak w ERT (COCO, `Hansen2016b` w refs.bib — **brak PDF-u** [SPR, `notes/articles`]; **wymaga PDF-u przed użyciem w tekście**) | odniesienie z seedów 62–91 to stała, nie dane testowe v006 (D11); 31 % remisów na 101 obniża moc testu rangowego (D1) |
| (b) | Jak (a), ale analiza przeżycia: Kaplan–Meier + log-rank per komórka; RMST do 350 jako δ | jw. | 0 | brak źródła (brak PDF-u) | metoda nowa dla czytelnika GECCO; połączenie z testem warstwowym D1 mniej oczywiste |
| (c) | Miara główna = HV / IGD+ przy b = 50 i 100 (jak v005), budżet do celu wspierająco | G1-T7 i G1-14 (K2) zmienione | 0 | prerejestracja v005 | nie mierzy wprost celu autora („mniej ewaluacji”, options:6-8) |
| **(d)** (Rewizja 5) | **Trzy cele w horyzoncie 100:** mediany kanonicznego P3 v005 przy b = 50 (C), 75 (pośredni, z prefiksów runów b = 350) i 100 (B). Miara na run: **średnia z trzech budżetów do celu** (brak celu = 101). To jest równoważne polu pod ECDF budżetu do celu w stylu COCO dla tego runu, bo średnia = 101 − Σ_{t=1..100} ECDF_run(t). Horyzont 350 eksploracyjnie | G1-T7, G1-14 K2; D1 bez zmian (jedna liczba na run, test warstwowy); D4 bez zmian (mediana miary na run) | 0 | ECDF budżetu do celu — COCO (`Hansen2016b`) — **wymaga PDF-u**; średnia po celach i cel pośredni — nasz wybór, brak źródła | cele pochodzą z kanonicznego P3; cel 75 to arbitralny punkt środkowy |

**Rekomendacja: (a).** Cel C z horyzontem 100 mierzy dokładnie obszar hipotezy (b ≤ 100), nie zależy od zbioru ramion,
a cenzura (20–43 % per przestrzeń) jest równa między przestrzeniami. Razem z D3 (a) daje jedną liczbę na run. Zgodne z
rekomendacją recenzji po rewizji (#3, #28).

**Co mierzy cel C (Rewizja 4).** C to próg jakości wczesnej fazy runu. Na przestrzeniach z IGD+ cel C jest 4,3–11,8 razy
gorszy od mediany kanonicznego P3 przy b = 350; na JAHS HV celu = 97–98 % mediany przy b = 350 [SPR, `per_run.csv`].
Runy P3-eLyMPuS, które osiągnęły C do b = 100, robią to w 1. iteracji (pierwsze wywołanie FIHC) w 157 ze 187 przypadków
(84 %; podział historii na iteracje heurystyką, zob. D19), a w iteracji ≥ 3 najwyżej w 9 (zdarzenia `iteration` w
runach b = 100) [SPR]. Miara mierzy więc szybkość pierwszego przebiegu FIHC. Do tekstu: „budżet do jakości, którą
kanoniczne P3 ma po 50 ewaluacjach”, a nie „mniej ewaluacji do dobrych rozwiązań”. Twierdzenia o dobrych rozwiązaniach
należą do horyzontu 350 (eksploracyjnie). Wyższy cel przy horyzoncie 100 (B) daje cenzurę 60 % dla P3-eLyMPuS (tabela
wyżej), więc C zostaje, a zmienia się opis. Dobór celu do mechanizmu — D19.

**Opcja (d) na rekordach `c674c91e` (Rewizja 5) [SPR].**
- **Cenzura P3-eLyMPuS na horyzoncie 100** (kolejno cel @50 / @75 / @100): 0,31 / 0,49 / 0,60 (per przestrzeń
  0,20–0,43 / 0,40–0,53 / 0,50–0,73).
- **Miara zagregowana:** wszystkie trzy cele chybione w 31 % runów (tyle samo co przy samym C). Ma 137 różnych wartości
  na 270 runów, przy samym C — 79, więc remisów jest mniej.
- ~~Czułość na zastępczym kontraście (z = −2,35 vs −1,83)~~ — **usunięte w Rewizji 9.** Kontrast (kanoniczne P3 vs
  P3-eLyMPuS) faworyzuje kanoniczne P3, bo cele pochodzą z jego median, i był liczony na seedach testowych v005 (62–91).
  Nie jest podstawą wyboru (d); pozycja (2) w P11 zostaje, bo wybór celów nadal opiera się na tych rekordach.
- **Moc dla NKG-zamkniętego:** bez runów NKG niepoliczalna. Przy 60 seedach i α = 0,05 nominalnie wykrywa δ ≈ 0,09
  (D19 (iv′)). Mniej remisów przybliża rzeczywistą moc do tej wartości.

**Rekomendacja po Rewizji 5: (d)** (uzasadnienie poprawione w Rewizji 9 — tylko z projektu):
- ten sam horyzont i ta sama cenzura „wszystko chybione” co (a), ale próg nie jest pojedynczym, niskim punktem
  (zarzut trywialności);
- mniej remisów: 137 zamiast 79 różnych wartości na 270 runów;
- precedens kilku celów w v005: `analysis_v005/spec.py:49`, `TARGETS = (0.90, 0.95, 0.99)` [SPR];
- D1 i D4 bez zmian.

Opis w tekście: „budżet do jakości kanonicznego P3 po 50, 75 i 100 ewaluacjach, uśredniony”.

### D3. Budżety: osobne runy czy jeden run b = 350 obcinany (#14) — DECYZYJNA

**Kontekst.** Dla P3 (oba warianty v005) runy przy b < 350 są dokładnymi prefiksami runu b = 350 (1 620/1 620 [SPR]).

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | Ramiona v006 tylko przy b = 350; wyniki przy 50 / 100 / 200 z prefiksu; **W: „historia przy b = prefiks historii przy 350”** (test na pilotażu dla każdego ramienia v006) | G1-T4 (budżety zostają jako punkty analizy), G1-14 koszt, P4 | ramiona G: 4× mniej runów, 2× mniej ewaluacji, CPU −35 % (≈ 1 335 zamiast ≈ 2 030 s na ramię na 9 przestrzeniach) | komórki różnych budżetów zależne (te same runy), więc nie wolno ich łączyć w jednym teście zbiorczym (D1 łączy po przestrzeniach) |
| (b) | Osobne runy jak v005 | — | jak dziś | redundancja; brak ryzyka formalnego |

Literatura: brak źródła. **Rekomendacja: (a).** Wynik się nie zmienia (prefiks sprawdzony), a koszt i jedna trajektoria
na run upraszczają D2; własność W chroni przed ramieniem, które czyta budżet.

### D4. Reguła wyboru θ\* (#1, sprz. 4) — DECYZYJNA

**Kontekst.** K2 łączy „oszczędność i jakość” bez reguły; nie wiadomo, czy θ\* jest per fold, per przestrzeń czy per
budżet, co z remisem i czy q = 100 % („graf pełny”, wbrew G1-13) może wygrać.

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | θ\* **per cel rotacji (fold)**: q\* = argmin po siatce q (bez q = 100 %) **mediany budżetu do celu (D2)** na 30 seedach dev, uśrednionej po zbiorach źródłowych foldu; remis (równe mediany) → mniejsze q (rzadszy graf, G1-13); q = 100 % tylko jako punkt krzywej P4 | G1-14 K2 (jakość zawarta w osiągnięciu celu), G1-13 („nigdy graf pełny” = θ\* nigdy pełny) | jak D5 | q\* może się różnić między foldami tej samej przestrzeni — raportować |
| (b) | Jedno q\* na **rodzinę przestrzeni** (mediana po wszystkich foldach rodziny) | G1-14 P3 słabsze (mniej rotacji) | jw. | dla foldu A wybór zależy od wyników na foldach, w których A było źródłem; nie dane testowe A, ale sąsiedztwo |
| (c) | Leksykograficznie: najpierw odrzuć q gorsze od V0 w HV / IGD+ przy b = 350 (p < 0,05), potem min budżetu do celu | K2 dosłownie | jw. | dwa kroki, więcej swobody badacza |

Literatura: Lindauer–Hutter BP12 (raportować strojenie własnej metody; z rejestru, nie sprawdzałem); brak źródła dla
samej reguły. **Rekomendacja: (a)** — jedna miara skalarna, rozstrzygnięty remis i wykluczenie grafu pełnego
usuwają sprzeczność 4. **Rewizja 4:** miara wyboru = miara hipotezy, w której θ\* jest używane. Przy horyzoncie 100
wystarczą runy selekcji przy b = 100 (prefiks, D3). **Ramię, na którym wybiera się q\*, zależy od D19**: przy b ≤ 100
budżet do celu KG prawie nie zależy od q (D19), więc wybór q\* na KG byłby bliski losowemu.

### D5. Zagnieżdżenie rotacji w selekcji θ (#2) — DECYZYJNA

**Kontekst.** Run selekcji na zbiorze źródłowym S potrzebuje bazy; jeśli bazę dla S liczyć z „pozostałych zbiorów”,
wchodzi do niej cel T (sprzeczne z G1-T6).

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | **Rotacja zagnieżdżona:** dla celu T i źródła S baza = źródła \ {S, T}. JAHS: 3 × 2 = 6 konfiguracji (baza z 1 zbioru), FCNet: 4 × 3 = 12 (baza z 2), NB201: 2 (cifar100 ↔ ImageNet16-120, baza z 1); razem 20. Selekcja tylko dla KG (NKG-zamknięty i θ_hi NKG-1/x biorą θ\* z KG, O9). W: pochodzenie bazy w runach selekcji | G1-14 P3, G1-T6 (W rozszerzona), G1-O7 (przy 1 źródle łączenie trywialne) | 4 800 runów; **przy b = 100 (D4, Rewizja 4) ≈ 0,8 worker-h** (JAHS 1 440 × 1,84 s ≈ 0,73 h; NB201 480 × 0,40 s ≈ 0,05 h; FCNet 2 880 × 0,004 s ≈ 0) [SPR, średnie `wall_seconds` P3-eLyMPuS b = 100]; przy b = 350 (D19 (i)) ≈ 5,9 worker-h; + ładowanie mostu JAHS | skład bazy w selekcji (1–2 źródła) ≠ w teście (2–3) — q\* może być nieoptymalne dla bazy z większej liczby źródeł; zapisać |
| (b) | **Bez selekcji:** q ustalone z góry w prerejestracji (np. środek siatki), wynik = pełna krzywa P4 | G1-14 (θ „optymalne” upada), D4 zbędne | −0,8 worker-h (−5,9 przy b = 350) | brak źródła | arbitralne q; za to odpada zarzut asymetrii strojenia (raport §5.1) |
| (c) | q\* z innej rodziny (jak NHB ← NB201, O11) dla wszystkich przestrzeni | G1-14 P3 upada; spójne z O11 / O13 | jak (a) bez JAHS lub mniej | — | transfer q między rodzinami bez uzasadnienia |

Literatura: precedens rotacji — Hauschild i in. ECJ 2012, 10-fold CV (z raportu §6.1, s. 16; nie sprawdzałem tej
strony). **Rekomendacja: (a).** To jedyna opcja zgodna z G1-T6 i G1-14 naraz, przy koszcie poniżej 1 worker-h (b = 100).
Różnicę składu bazy (zastrzeżenie) trzeba zapisać w prerejestracji. „Selekcja tylko dla KG” — do zmiany przy D19 (ii)–(iv):
tam ramieniem selekcji jest NKG-zamknięty.

### D6. Specyfikacja siły pary D i progu q (#5, #6, #25, #29) — DECYZYJNA (wspólna przyczyna, §5)

**Kontekst.** G1-7 mówi „siła pary = zmierzone D”, ale nie ustala, które D, w którym kierunku, czy znormalizowane
względem k, czy q liczone jest osobno dla każdego celu, jak traktować pary z D = 0 i remisy, ani na jakim poziomie
liczyć N. Bez tego implementujący zgaduje (F1 z audytu v005).

| Pod-pytanie | Opcje | Rekomendacja |
|---|---|---|
| (i) które D | D_rank (pełny porządek, zgodny z d) i weryfikacją porządku) / D_argmin (tylko najlepsza wartość) | **D_rank** — **zależne od d)**; przy odpowiedzi „nie” na d) → D_argmin |
| (ii) kierunek | max(D(g←v), D(v←g)) symetrycznie / średnia / skierowane (vig[g] ∋ v tylko z D(g←v)) | **max symetryczne:** nadmiarowa krawędź jest bezpieczna (G1-4, LyMPuS Tw. 1 dla nadzbioru — z raportu G0 §1), VIG v005 jest symetryczny (`elympus.py:126-128`), a niezależność wymaga słabości w obu kierunkach (ostrożnie dla NKG) |
| (iii) normalizacja k | surowe D_rank / odsetek par wartości g ze zmianą znaku (średnia zamiast `any`) | **średnia po parach wartości g**, a **N liczone tą samą formułą** (dziś oba używają `.any(-1)`, `nhb_dep.py:59-67`): D = 0 nadal ⇔ brak zmiany; ranking niezależny od k (#25). **L1–L3 bez przeliczania:** liczono je na tablicach testowych (#13), G1-O9 stoi na regule odczytu, nie na ich liczbach, a prognozę #15 sprawdza się w G3 na źródłach bazy (D9 a). L5 (podstawa G1-O11) powtarzane w G3 z ostateczną definicją (P8; ~2,5 min CPU) |
| (iv) q | per cel osobno, ranking **tylko par z D > 0**, q = 100 % = wszystkie pary z D > 0; remis na progu → wszystkie pary z D ≥ D_progu wchodzą | **tak:** JAHS f2 → graf pusty przy każdym q (zgodne z F-6); znika sprzeczność 5 (q = 100 % ≠ pary z D = 0) |
| (v) poziom agregacji | (a) dwie definicje w jednym ramieniu (pojedynczy seed dla O9, średnia dla rankingu) — odrzucone; (b) D na średniej, N bootstrapem — na wycinku NHB z s = 2 niewykonalne; (c) jeden poziom = poziom celu przestrzeni (FCNet średnia 4, NB201 średnia, NHB 1 seed), N zawyżone; (d) **jeden poziom = pojedyncza replika** dla D (ranking q i O9) i N | **(d)** (zmiana po rewizji recenzji #29): FCNet — D na połówce A (seedy 0, 1), N = A vs B (2, 3); NB201 cifar100 / ImageNet16-120 — D na seedzie a, N = a vs b w kontekstach z 2 seedami; wycinek NHB (s = 2) — D na seedzie 1, N = 1 vs 2; JAHS deterministyczny, N = 0. D i N na tym samym poziomie szumu, więc reguła O9 (max D ≤ N) nie ma obciążenia z #29. **NB201 sprawdzone (Rewizja 4):**
w cifar100 i ImageNet16-120 (200 epok) każda z 15 625 komórek ma ≥ 2 seedy (7 456 — 2, 8 169 — 3); wszystkie 3 125
kontekstów na zmienną i wszystkie 625 przekrojów 2D na parę mają komplet; seedy 777 i 888 są w każdej komórce (próbka co 7.
komórki: 2 233 z 2 233) [SPR, archiwum NATS-tss, `get_dataset_seeds`]. D na seedzie 777, N = 777 vs 888 na pełnej
tablicy; N nie spada do 0. Znane obciążenie do zapisu: D zawiera szum jednej repliki (podobny dla wszystkich par). Przewaga nad (c): (c) zostawia zawyżone N, czyli więcej fałszywych niezależności w NKG-1/x |

Skutki: G1-7, G1-O1, G1-O7 (agregacja po źródłach dotyczy D z (i)–(iii)), G1-O9 (poziom N). Koszt: 0 (skrypt bazy w
G4). L1–L3 bez przeliczania (uzasadnienie w (iii)). Literatura: „percentage of pairs marked as dependent”
(`przewozniczek2026noisedpx` §2, z rejestru O1); dla (ii)–(v) brak źródła. Ryzyko: (v)(d) zwiększa szum D w rankingu q.
Reguła O9 i tak jest **zależna od c)**.

### D7. Treść wersji zepsutych (#4) — DECYZYJNA

**Kontekst.** G1-8 / G1-T3: 3 ramiona (słaba / zła / losowa) dla NKG-zamkniętego, bez treści.

| Opcja | Treść | Ryzyko |
|---|---|---|
| (a) | Liczone od G przy θ\*, per cel: **losowa** = tyle samo krawędzi, losowane jednostajnie z wszystkich par; **słaba** = 10 % krawędzi zamienionych na niezależność + tyle samo niezależności na krawędzie (gęstość stała); **zła** = 50 % takich zamian; zepsucie losowane **per run** z osobnego strumienia RNG (np. seed run + 10⁶), log zepsutych par | 10 % / 50 % — nasz wybór |
| (b) | Jak (a), ale zepsucie stałe per (przestrzeń, cel), jeden seed zepsucia | wynik zależy od jednego losowania |
| (c) | „słaba” = baza z mniejszej liczby kontekstów (np. n/4) zamiast odwróceń | mierzy jakość źródła, nie kontrolowany błąd; trudniej porównać z literaturą |

Skutki: G1-8, G1-T3 (liczba ramion bez zmian). Koszt: 0 ponad G1-T3. Literatura: PriorBand s. 4, Fig. 2 — „good prior” /
„bad prior” [SPR]; πBO s. 4 — „misleading priors” [SPR]; Baluja „100 %” / „50 %” (z raportu §6.1, s. 14, nie
sprawdzałem); próg jakości linkage GECCO'20 (z options T5, nie sprawdzałem). **Rekomendacja: (a)** — zamiany zachowują
gęstość, więc wersje różnią się tylko trafnością. Losowanie per run uśrednia po zepsuciach.

### D8. NKG na brzegach: pusty graf, sprzeczne odkrycie, CheckCircuits (#9, #10, sprz. 7) — DECYZYJNA

**Kontekst.** (i) Reguła (1) OneOverX („weryfikuj, gdy wszystkie VIG puste”) wymusza weryfikację w NKG-zamkniętym przy
q = 0 %. (ii) Brak reguły, gdy RLL (w NKG-1/x przy weryfikacji zmiennej z parą nieznaną albo w CheckCircuits w obu NKG)
odkryje krawędź wbrew zadeklarowanej niezależności.

| Pod-pytanie | Opcje | Rekomendacja |
|---|---|---|
| (i) | (a) w NKG reguła per zmienna ma pierwszeństwo przed (1); (b) (1) ma pierwszeństwo | **(a):** świat zamknięty z G = ∅ = LyMPuS z pustym G; tylko wtedy punkt q = 0 % jest kontrolą z #16 |
| (ii) | (a) krawędź dodana, para → „zależna”, log „błąd wiedzy” (eLyMPuS tylko dodaje krawędzie; G1-4); (b) odkrycie ignorowane dla par zadeklarowanych (pełne zaufanie); (c) jak (a) + wszystkie pary g → „nieznana”, g wraca do 1/x | **(a):** zgodne z mechanizmem i G1-4; (c) → `v007-ideas.md` (zaufanie per zmienna aktualizowane w runie) |

Skutki: G1-1, G1-T3, G1-13 (P12). W: „NKG-zamknięty przy G = ∅ nie wykonuje żadnej weryfikacji poza CheckCircuits”;
„odkrycie wbrew niezależności zmienia stan pary i jest logowane”. Koszt: 0. Literatura: LyMPuS §3.1 (pełny znany G, bez
weryfikacji — z raportu §6.1, s. 2, 4); brak źródła dla (ii). **Zależne od a) i b).**

### D9. Lista ramion: NKG-1/x ≈ KG i kontrola „bez weryfikacji, bez wiedzy” (#15, #16) — DECYZYJNA

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | 9 ramion bez zmian; do prerejestracji przewidywanie „NKG-1/x ≈ KG dla f1”, sprawdzone przed zamrożeniem liczbą par ≤ N na **źródłach** bazy (G3, CPU); krzywa P4 liczona także dla NKG-zamkniętego, a jej punkt q = 0 % (przy D8 (i)(a)) = kontrola | G1-T3, G1-14 P4 | krzywa P4 NKG-zamkniętego: 8 q × 10 × 30 = 2 400 runów; przy b = 100 (horyzont miary głównej) ≈ 0,4 worker-h (8 × 178 s, 9 przestrzeni v005; NHB-II-Plus NIESPRAWDZONE), przy b = 350 ≈ 2,3–3,0 (bez / z ładowaniem mostu) | — |
| (b) | Zastąpić NKG-1/x kontrolą „NKG-zamknięty, G = ∅” | K-2 („do both”) częściowo upada; G1-O9 (B) zbędne | 0 | sprzeczne z sugestią promotora |
| (c) | (a) + kontrola jako osobne 10. ramię zamiast punktu krzywej | G1-T3 | ≈ 0,4 worker-h (b = 350, 10 przestrzeni) | — |

Literatura: brak źródła. **Rekomendacja: (a)** — zachowuje K-2, kontrola wychodzi z krzywej P4, a przewidywanie
zapisane z góry zamienia możliwy remis NKG-1/x z KG w wynik potwierdzający.

### D10. Leniwa dominacja a wierność V0 (#17) — DECYZYJNA

**Kontekst.** T1 pyt. 2 (b) włącza leniwą dominację także do V0 („bez osobnego ramienia”), więc V0 ≠ eLyMPuS z
publikacji (poziom 1 planu). Reguła T1 („gdy pamięć f2 mówi »kandydat ściśle gorszy«”) nie mówi, co się dzieje, gdy
odpowiedź o f2 pochodzi z prawdziwej ewaluacji, która zwraca też f1. Przy regule dosłownej trajektoria zmienia się także
w wywołaniach weryfikowanych (brak wpisu i RLL dla f1). Przy regule doprecyzowanej — nie: w wywołaniu weryfikowanym
`_pc_gen` liczy `_compute` (`elympus.py:94`), ewaluacja zwraca (f1, f2), drugie pytanie trafia w cache
(`common.py:103-105`). Wywołanie nieweryfikowane w V0 zdarza się najwcześniej w 3. wywołaniu FIHC, a reguła (1)
(`elympus.py:156-166`) weryfikuje, dopóki VIG pusty. Przy b ≤ 100 dwa wywołania FIHC ukończyło 9/540 runów
P3-eLyMPuS v005 (b = 50: 0/270; b = 100: FCNet 1/120, NB201 8/30) [SPR].

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | **Reguła doprecyzowana:** f1 pomijane tylko, gdy odpowiedź o f2 pochodzi z pamięci bez weryfikacji; w wywołaniu weryfikowanym kolejność pytań jak v005 (f1, potem f2). W: „w wywołaniu weryfikowanym historia identyczna jak bez leniwej dominacji” (ta sama kolejność potrzebna, bo przy wyczerpaniu budżetu w środku kroku inna kolejność daje inną historię). Odstępstwo w karcie. Wyniki V0 przy b = 200 / 350 opisywać jako „eLyMPuS + leniwa dominacja”. Rekordy `c674c91e` **nie zastępują** V0-wiernego (brak poprawki G0-6, 0,2–1,9 % ewaluacji; inne seedy, D11) — tylko opisowe tło | T1 pyt. 2 doprecyzowane, decyzja „bez osobnego ramienia” zostaje; plan:50-53 do doprecyzowania | 0 | efekt leniwej dominacji przy b ≥ 200 nierozdzielony; dla hipotezy b ≤ 100 bez znaczenia w V0 i KG; w NKG leniwa dominacja działa od 1. wywołania (zmienne bez weryfikacji) — wliczona w efekt NKG |
| (b) | Reguła dosłowna + ramię **V0-wierne** (bez leniwej dominacji, z poprawką G0-6) | otwiera decyzję T1 („bez osobnego ramienia”); G1-T3: 10 ramion | ≈ 0,4 worker-h (b = 350) | — |
| (c) | Leniwa dominacja tylko w KG / NKG, V0 wierne | T1 (b) upada | 0 | efekt grafu pomieszany z leniwą dominacją |

Literatura: brak źródła (pomysł z raportu G0 §4.3, [MÓJ WNIOSEK]). **Rekomendacja: (a)** — usuwa niejednoznaczność u
źródła, nie otwiera decyzji autora, a przy b ≤ 100 V0 jest wtedy praktycznie wiernym eLyMPuS.

**Zastrzeżenie do prerejestracji (Rewizja 4, poprawione w Rewizji 9):** w NKG (obu) efekt względem V0 = pominięta
weryfikacja + leniwa dominacja. Leniwa dominacja działa tylko na odpowiedziach z pamięci bez weryfikacji, a te w NKG
pojawiają się właśnie dzięki pominiętej weryfikacji. ~~Bez rozdzielenia~~ Efekt leniwej dominacji jest **rozdzielany
w przybliżeniu pierwszego rzędu przez log ewaluacji oszczędzonych na pominiętych obliczeniach f1**, gdy odpowiedź o f2
rozstrzyga porównanie. Liczą się tylko pominięcia, w których f1 wymagałoby `_compute` (brak wpisu), bo odpowiedź f1 z
pamięci nie kosztuje ewaluacji. Nowe ramię nie jest potrzebne. To przybliżenie, nie kontrfakt: po pominięciu
trajektoria się rozchodzi. **Do miar mechanizmu (G1-T7):** „ewaluacje oszczędzone przez leniwą dominację (per run,
per cel)”, logowane od pierwszego runu. Zdanie do prerejestracji: „Efekt NKG obejmuje leniwą dominację; jej udział
szacujemy z logu (przybliżenie pierwszego rzędu)”.

### D11. Seedy ramion v006 (#12) — DECYZYJNA

| Opcja | Treść | Skutki | Koszt | Ryzyko |
|---|---|---|---|---|
| (a) | Ramiona toru G (V0, KG, NKG, zepsute, oracle) na **świeżych seedach 122–151** (122–181 przy D1 (b)); porównania z rekordami v005 (62–91) niesparowane (MWU); Q-3 i N-5 bez zmian (62–91) | plan:12, plan:45 (G6), prerejestracja v006 | 0 | — |
| (b) | 62–91 + jawne odstępstwo w prerejestracji v006 („projekt v006 korzystał z rekordów P3-eLyMPuS i kanonicznego P3 na 62–91: liczby FIHC, komórki niepoprawne”) | prerejestracja | 0 | słabsze „confirmatory” |

Literatura: Lindauer–Hutter przyp. 4 (test tylko do raportu końcowego; z rejestru). **Rekomendacja: (a)** — nic nie
kosztuje, a zdanie „seeds never run before” zostaje prawdziwe także dla v006.

### D12. Wartość niepoprawna a punkt odniesienia porządku (#8) — DECYZYJNA (mała)

| Opcja | Treść | Ryzyko |
|---|---|---|
| (a) | Porządek = pełny porządek par wartości poprawnych (bez punktu odniesienia); wpisy o różnych zbiorach wartości poprawnych porównywane na części wspólnej | **zależne od d)** — przy „nie” trzeba wybrać (b) |
| (b) | Odniesienie = pierwsza wartość poprawna (najbliżej v005) | porządek zależy od numeracji wartości |
| (c) | Odniesienie = bieżąca wartość g w x | inny niż v005 i publikacja |

Skutki: G1-O3 (doprecyzowanie), D6 (i). Koszt: kod v006. Literatura: brak (LyMPuS / eLyMPuS — zmienne binarne, dec:96).
**Rekomendacja: (a)**, spójne z D_rank i roboczym stanowiskiem d) = tak.

### D13. NHB-II-Plus: co jest f2 i czy niezależności z jednego kontekstu nowych HP (#19) — DECYZYJNA

**Kontekst.** f2 dla II-Plus jest otwarte w N-2. Czas inferencji z tablicy nie zależy od HP (PDF s. 5 [SPR]); czas
treningu = XGBoost (s. 6 [SPR]). Pary wspólne z wycinka G1-15 zmierzono przy SGD-Nesterov 0,9 i WD 5e-4 (NHB-II s. 6
[SPR]).

| Pod-pytanie | Opcje | Rekomendacja |
|---|---|---|
| (i) f2 | (a) czas treningu (surogat XGBoost, 12 epok) — jak f2 NHB, baza f2 z G1-15 (transfer 4090 → V100, jak NHB); (b) czas inferencji (urządzenie do wyboru) — pary f2 z HP niezależne z definicji (jak F-6), pary komórka–komórka dla f2 bez źródła („nieznana”) | **(a)**, jako **wymaganie wobec N-2** (jak G1-O15); przy (b) G1-O12 dla f2 do ponownego otwarcia |
| (ii) niezależności par wspólnych | (a) użyć jak na NHB + zdanie w Limitations (ograniczenie projektu, nie będzie mierzone); (b) na II-Plus pary wspólne tylko jako zależności (KG), dla NKG „nieznana” | **(b):** zgodne z asymetrią kosztu błędu z G1-O7; fałszywa niezależność w innym kontekście optymalizatora jest groźniejsza od brakującej krawędzi |

Skutki: G1-O12, G1-O13 (q od 28 par bez zmian dla KG), N-2. Koszt: 0. Ryzyko (ii)(b): NKG na II-Plus prawie bez
niezależności dla f1, czyli NKG ≈ V0 na tej przestrzeni; przewidywanie zapisać w prerejestracji.

### D14. NHB-II-Plus: kodowanie momentum przy Adamie (#11) — DECYZJA BLOKU N-2 (nie toru G)

**Kontekst.** Kodowanie zmiennych zmienia przestrzeń wszystkim baseline'om N-5, więc to decyzja N-1/N-2. Tor G
zgłasza tylko wymaganie. Sprawdzone w kodzie v005 [SPR]: metody tworzą genotypy same, z pominięciem API przestrzeni —
`Genotype(values=…)` w `baselines/bob.py:117,125`, `baselines/library.py:106,187,227,429`, `baselines/nsga_net.py:47,68`,
`baselines/reinforce.py:120`, `common.py:64`, `mf.py:524`, `elympus.py:82,97`; `with_values` w `p3/fihc.py:39`,
`p3/mixing.py:32`, `baselines/regevo.py:79`, `baselines/mo_ls.py:42`, `baselines/library.py:279`. `SearchSpace`
(`p3net/problem/genotype.py:67-90`) ma tylko `sample_uniform` i `contains`, bez haka do kanonizacji; cache i budżet są
wewnątrz kodu metody (`stepper.py:85-95`), a adapter widzi genotyp dopiero za cache.

| Opcja | Treść | Skutki | Ryzyko |
|---|---|---|---|
| (a) | W nowej przestrzeni NHB-II-Plus **jedna zmienna „optymalizator × momentum”** (SGD × 3, RMSprop × 3, Adam = 7 wartości); adapter rozkodowuje ją na definicję benchmarku; brak duplikatów we wszystkich ramionach bez zmiany kodu metod (Z-7) | G1-O14 do ponownego otwarcia (para momentum–optymalizator znika, reguła „ruch pomijany” zbędna); odstępstwo od definicji benchmarku w karcie N-1 | inna struktura niż w artykule NHB-II-Plus |
| (b) | Dwie zmienne + kanonizacja genotypu w przestrzeni | **niewykonalne przy Z-7:** wymaga zmiany kodu metod v005 albo klasy `Genotype` (`p3net/problem`, używanej przez v005) | — |
| (b′) | (z recenzji #11 po rewizji) Kanonizacja w kluczu `EvalCache` / `Budget.charge` (`v005/common.py:69-110`; `EvalCache(` w 7 plikach v005, 11 wywołań [SPR]); runner liczy każdą propozycję bez deduplikacji (`harness/runner.py:65-77` [SPR]) | **niewykonalne przy obecnych zasadach:** wstrzyknięcie wymaga zmiany v005 (Z-7, plan:29: „Kod v005 … nietknięty”) albo podklas w v006, a wtedy baseline'y N-5 nie biegną na kodzie `c674c91e` — sprzeczne z plan:113 („kod `c674c91e` bez zmian (adapter benchmarku jako jedyny nowy kod)”). Wykonalne tylko po zmianie Z-7 / N-5 przez autora | — |
| (c) | Dwie zmienne zgodne z benchmarkiem; G1-O14 bez zmian; duplikaty funkcjonalne liczone i raportowane (jak `duplicates.csv` v005) | — | budżet ramion na II-Plus częściowo marnowany (lokalne przeszukiwanie przy Adamie próbuje wartości momentum) |

Literatura: SMAC3 §2 (warunkowość w modelu optymalizatora — z rejestru O14). Koszt: 0. **Rekomendacja dla N-2:** (c),
jeśli pilotaż N-4 pokaże mały odsetek duplikatów funkcjonalnych (NIESPRAWDZONE), w przeciwnym razie (a); (b′) tylko,
jeśli autor zmieni Z-7 dla N-5. Recenzja (#11) stawia (b′) pierwsze, a scalenie ostatnie — kolejność (c) przed (a)
jest wspólna.

### D15. Kalibracja n (#21) — DECYZYJNA (mała)

| Opcja | Treść | Ryzyko |
|---|---|---|
| (a) | Kryterium: zbiór top q % stabilny (np. Jaccard ≥ 0,9 między n a 2n) **dla każdego q siatki**; dane: NB201 cifar100 / ImageNet16-120 (krawędź–krawędź) + tablice z parami HP spoza NHB (FCNet, JAHS przez most), które nie są instancjami NHB | FCNet / JAHS to instancje testowe **swoich** przestrzeni; n dla bazy NHB nie jest jednak „wartością z instancji testowej NHB” (G1-T6) — potwierdzić |
| (b) | (a) tylko na NB201 + zdanie w prerejestracji „brak par HP w kalibracji” | n może być za małe dla par LR / batch |

Skutki: G1-O5. Koszt: CPU, minuty–godziny (NIESPRAWDZONE). Próg 0,9 — nasz wybór, brak źródła. **Rekomendacja: (a)**.

### D16. Procedura G1-6 i kontrola z literaturą (#23) — DECYZYJNA

| Opcja | Treść | Skutki | Ryzyko |
|---|---|---|---|
| (a) | Rozpisać 13 kroków w G1 (wejście, wyjście, kto, kiedy); **promotor przegląda całą tabelę** par z wpisem z literatury (jak w przygotowanym mailu); kappa na pełnym zbiorze, autor + promotor; przedmiot kodowania: „pomiar vs literatura” per para (zgodne / sprzeczne / brak źródła); test–retest autora tylko jako zapas, gdy promotor nie zdąży | G1-6, G1-12 bez zmian | zależy od czasu promotora |
| (b) | Jak (a), ale promotor koduje **losową próbkę** par | G1-12 zmienione; zmienia prośbę z maila | kappa z małej próbki ma szeroki przedział (niżej) |

Literatura: Kitchenham §6.2.3 [SPR, strona PDF 28]: „agreement … can be measured using the Cohen Kappa statistic [9]” —
bez minimalnej liczby par; strona PDF 41: „supervisors could perform data extraction on a random sample … Alternatively,
a test-retest process”. Cohen 1968 — brak PDF-u. **Odsetek próbki i minimalna liczba par: brak źródła.** Mój rachunek
(przybliżony wzór na błąd standardowy kappa, bez źródła w repozytorium): przy zgodności obserwowanej 0,85 i oczekiwanej
0,5 przedział 95 % ±0,2 wymaga ≈ 50 par, ±0,15 ≈ 90 par. Tabela par ma rząd dziesiątek–setek wpisów (NIESPRAWDZONE),
więc próbka 20 % dałaby przedział szerszy niż ±0,2. Zgodne z symulacją recenzji (#23 po rewizji: κ = 0,6, n = 60 →
95 % przedział [0,37; 0,78], ~190 par w tabeli, 20 % = 38 — za mało); jeśli autor wybierze próbkę: **≥ 60 par**,
warstwowo, z nadreprezentacją par ze źródłem (rozmiar — rachunek, brak źródła). Strony Kitchenhama: recenzja podaje
numerację druku (s. 20, 33), ja strony PDF (28, 41) — te same fragmenty. **Rekomendacja: (a)** — zgodne z mailem i z G1-12; próbka nie
daje sensownej kappy. Nie zależy od a–d.

### D17. Pomiar „cieniowy” trafności odpowiedzi (#31) — DECYZYJNA

| Opcja | Treść | Koszt | Ryzyko |
|---|---|---|---|
| (a) | Każdą odpowiedź z listy bez weryfikacji sprawdzić na tablicy / surogacie **poza budżetem i poza cache**; log trafna / błędna; W: „historia runu z pomiarem cieniowym = bez niego” | tablice ≈ 0; JAHS: k zapytań × odpowiedź, 0,027 s / zapytanie [SPR: (benchmark 1 147 s − ładowanie 301 s) / 31 500 zapytań, P3-eLyMPuS b = 350, JAHS ×3]; NHB-II-Plus — NIESPRAWDZONE | wyciek do trajektorii, jeśli W zawiedzie |
| (b) | Bez pomiaru cieniowego; trafność tylko na wywołaniach weryfikowanych | 0 | brak miary błędów tam, gdzie mają skutek (NKG) |

Skutki: G1-T7 (miary mechanizmu). **Rekomendacja: (a)** — bez tego hipoteza o błędach wiedzy w NKG jest
niemierzalna. Wyłączenie JAHS rozważyć dopiero po pilotażu kosztu.

### D18. Pomiar bazy na JAHS (+A) — DECYZYJNA

**Kontekst.** G1-10 (b) zakłada „pełny pomiar tablicy innego zbioru”; JAHS to surogat z 4,5 mln konfiguracji na zbiór.
Jeden kontekst (punkt bazowy + wszystkie siatki 2D przez niego) = 1 + 39 + 673 = **713 zapytań** (mój rachunek, zgodny
z raportem).

| Opcja | Treść | Koszt | Ryzyko |
|---|---|---|---|
| (a) | Wycinek jak G1-O5: n losowych kontekstów × 713 zapytań, n z D15 | n × ~19 s na zbiór (0,027 s / zapytanie [SPR, zob. D17]; tryb wsadowy NIESPRAWDZONY) | może przegapić krawędzie (jak G1-15) |
| (b) | Pełna siatka surogatu | 4,5 mln × 0,027 s ≈ 34 h na zbiór, ~100 h na 3 zbiory jednowątkowo bez wsadów | koszt; most 12–15 GB, 1 zbiór naraz; awarie mostu (P4) |

Skutki: G1-10 (b) dla JAHS („pełny pomiar” → wycinek), D7-2. **Rekomendacja: (a)** — ta sama procedura co dla NHB,
koszt pomijalny. Oracle (G1-O10) na JAHS liczony tak samo, na instancji docelowej.

### D19. Hipotezy a miejsce działania mechanizmu (uwaga 1 do Rewizji 3; D1, D2, D10, #17) — DECYZYJNA

**Kontekst (kod).** `OneOverX.start_call` (`elympus.py:149-176`) weryfikuje wywołania FIHC 1 i 2 niezależnie od
stanu VIG: przy 1. `next_check` 0 → −1, przy 2. 1 → 0. Pierwsze wywołanie bez weryfikacji to najwcześniej 3., i to
tylko wtedy, gdy 2. nie odkryło zależności. Dotyczy to V0 i KG [SPR]. W wywołaniu weryfikowanym każde porównanie
liczy `_compute` (`elympus.py:89-99`), więc ruchy FIHC są te same co w V0. Zasiany VIG zmienia tylko dwie rzeczy:
- `_find` z szerszym kontekstem rzadziej trafia, więc RLL uruchamia się rzadziej (P7);
- linkage piramidy (`vig_known`, `elympus.py:243-257`) zmienia mixing, ale ten zaczyna się dopiero po 2. wywołaniu FIHC
  (w 1. iteracji piramida ma 1 rozwiązanie, `engine.py`: `_run`).

W NKG zmienne zadeklarowane jako niezależne nie są weryfikowane już w 1. wywołaniu.

**Rachunki na rekordach `c674c91e` (P3-eLyMPuS = V0 v005, 9 przestrzeni × 30 seedów) [SPR]:**
- **Iteracje (zdarzenia `iteration` / `fihc_end` w runach b = 50 i 100).**
  - Przy b = 50 żaden run nie zaczyna 3. iteracji (jedno wywołanie trwa: 209/270, dwa: 61/270).
  - Przy b = 100 trzecią iterację zaczyna 9/270 runów (FCNet 1, NB201 / NHB 8), zawsze po ewaluacji 50.
  - Ewaluacje w wywołaniach FIHC ≥ 3 i w mixing (jedyne miejsca, gdzie KG może pominąć weryfikację albo zmienić linkage):
    **0 % przy b ≤ 50, ≤ 1,7 % przy b ≤ 100** (≤ 9 × 50 / 27 000).
- **RLL (heurystyka na historiach).**
  - Kolejne ewaluacje dzielę na „linie” (różnice tylko w jednej pozycji). Linia zawierająca wcześniej ocenione
    rozwiązanie = przegląd FIHC. Linia bez takiego rozwiązania, bliska historii (Hamming < 3) = przegląd RLL. Linia
    daleka = nowa iteracja.
  - Liczba iteracji z heurystyki zgadza się ze zdarzeniami w 244/270 runów przy b = 50 i 205/270 przy b = 100, więc to
    przybliżenie.
  - Udział ewaluacji RLL: ≈ 10,5 % przy b ≤ 50 i ≈ 15 % przy b ≤ 100 (per przestrzeń 6–19 %). Przed osiągnięciem celu C:
    mediana 5,3 % budżetu do celu.
- **Górna granica efektu KG przy horyzoncie 100.** Gdyby KG usunął cały RLL przed celem (proporcjonalne skrócenie budżetu
  do celu V0 o r, cenzura 101), Cliff δ (średnia po 9 przestrzeniach) wyniósłby:

  | r | δ |
  |---|---|
  | 5 % (≈ mediana RLL przed celem) | 0,04 |
  | 10 % | 0,07 |
  | 15 % | 0,10 |

  Dla porównania: test warstwowy z 60 seedami wykrywa δ ≈ 0,10 (D1).

Wniosek: przy horyzoncie 100 KG różni się od V0 z konstrukcji prawie wyłącznie rzadszym RLL. Oczekiwane δ ≤ ≈ 0,04,
moc testu przewagi ≈ 0,17 (α = 0,025) — przybliżenie normalne, SE(δ) ≈ 0,033 przy 600 runach na ramię.
Dla porównania przy horyzoncie 350:
- dla celu B moment osiągnięcia celu pada w iteracji ≥ 3 w 30–102 z 252 runów, które osiągnęły cel (12–40 %; przedziały
  z prefiksów b = 50 / 100 / 200 / 350);
- na JAHS w 1–17 z 84.

Tam mechanizm KG działa tylko w części runów.

| Opcja | Treść | Skutki dla D1–D4 | Moc (60 seedów, 10 przestrzeni, przybliżenie) | Ryzyko |
|---|---|---|---|---|
| (i) | Hipotezy dobrane do mechanizmu: **H1 NKG-zamknięty vs V0** (cel C, horyzont 100); **H2 KG vs V0** (cel B, horyzont 350, brak celu = 351; cenzura P3-eLyMPuS 7 %) | D1: Holm na 2 hipotezach o różnych miarach. D2: dwie miary główne. D3 bez zmian. D4/D5: q\* KG wybierany na mierze B/350, więc selekcja przy b = 350 (≈ 5,9 worker-h); NKG-zamknięty bierze θ\* z KG (O9) wybrane na innej mierze niż jego hipoteza | H1: wykrywalne δ ≈ 0,10. H2: efekt rozcieńczony (mechanizm w 12–40 % runów); moc NIESPRAWDZONA (brak runów KG) | horyzont dobierany per hipoteza po obejrzeniu rekordów v005 — trzeba uzasadnić mechanizmem (ten rachunek); dwie miary to więcej swobody badacza |
| (ii) | Obie hipotezy (KG, NKG-zamknięty vs V0) przy horyzoncie 100, test przewagi, Holm; w prerejestracji przewidywanie „KG ≈ V0 (δ ≤ 0,04)” | D1, D2, D3 bez zmian; D4/D5: selekcja na **NKG-zamkniętym** (na KG q\* byłoby bliskie losowemu) | KG: przy δ = 0,04 moc ≈ 0,17 → wynik nieistotny prawie pewny; NKG: wykrywalne δ ≈ 0,10 | wynik nieistotny ≠ równoważność; Holm „zużywa” α na hipotezę z przewidywanym zerem |
| (iii) | Horyzont 100 dla obu. **H1 NKG-zamknięty vs V0 — przewaga**; **H2 KG vs V0 — równoważność** (TOST na δ, margines Δ w prerejestracji). KG przy horyzoncie 350 — eksploracyjnie | D1: Holm na 2 (przewaga + równoważność); D2, D3 bez zmian; D4/D5: selekcja na NKG-zamkniętym | H1 jak wyżej; H2 przy prawdziwym δ = 0,04: Δ = 0,10 → moc ≈ 0,52, Δ = 0,15 → ≈ 0,94 (przy δ = 0,07: 0,23 / 0,77) | margines Δ to nasz wybór, bez źródła (precedens: TOST w v005, `q3_tost.csv`); jeśli KG jednak oszczędza ≥ 10 % (δ ≥ 0,07), równoważność może upaść przy Δ = 0,10 |
| (iv) | Jedna hipoteza główna: **NKG-zamknięty vs V0**, cel C, horyzont 100, α = 0,05 bez Holma; KG opisowo (horyzonty 100 i 350) | D1: 1 hipoteza; D4/D5: selekcja na NKG-zamkniętym | NKG: wykrywalne δ ≈ 0,09 | KG (źródło grafu, K-2) bez wniosku potwierdzającego |
| **(iv′)** (Rewizja 5) | Jak (iv), plus w prerejestracji **przewidywanie z kodu: „KG ≈ V0 przy horyzoncie 100”** jako **kontrola mechanizmu**, raportowana opisowo (δ z 95 % przedziałem bootstrap), bez testu i bez α. Interpretację ustala się z góry: przedział w całości > 0 oznacza, że KG oszczędza więcej, niż przewiduje analiza kodu (rzadszy RLL, D19), co trzeba wyjaśnić w tekście jako wynik eksploracyjny. KG przy horyzoncie 350 — eksploracyjnie | jak (iv); miara z D2 (d) | NKG: δ ≈ 0,09; KG: szerokość przedziału ≈ ±0,065 (SE 0,033) | jak (iv); kontrola to nie test — nie daje twierdzenia o równoważności |

**Cel C a pytanie „mniej ewaluacji” — opis w D2 („Co mierzy cel C”):** C to jakość wczesnej fazy runu (84 % trafień w
1. wywołaniu FIHC). Pasuje do mechanizmu NKG, który działa od 1. wywołania, ale nie do KG. Przy każdej opcji zdanie
o „mniejszej liczbie ewaluacji” trzeba ograniczyć do tego progu.

Koszt: (i) selekcja ≈ 5,9 + krzywa P4 KG przy 350 ≈ 3,0 + krzywa NKG przy 100 ≈ 0,4 worker-h (tor G ≈ 16); (ii)–(iv)
selekcja ≈ 0,8 + krzywe przy 100 ≈ 0,8 (tor G ≈ 8). Literatura: brak źródła dla doboru horyzontu; TOST — brak PDF-u w
`notes/articles` (NIESPRAWDZONE). **Zależne od b)** (pomijanie weryfikacji per zmienna, `domain-knowledge:626` [SPR]): (ii)–(iv) opierają hipotezę
potwierdzającą na NKG.
~~Rekomendacja: (iii)~~ **Rekomendacja po Rewizji 5: (iv′)** (decyzja autora).

**(iii) vs (iv′)** — w trzech pierwszych punktach przewagę ma (iv′):

| Kryterium | (iii) | (iv′) |
|---|---|---|
| margines Δ | potrzebny; brak źródła, nasz wybór | niepotrzebny |
| moc części KG | TOST przy Δ = 0,10: ≈ 0,52 (przy δ = 0,07: 0,23); dopiero Δ = 0,15 daje 0,94, a to margines tak szeroki, że równoważność traci treść | brak testu, przedział ±0,065 |
| moc hipotezy NKG | α = 0,025 (Holm) → wykrywalne δ ≈ 0,10 | α = 0,05 → ≈ 0,09 |
| źródło metody | TOST: brak PDF-u (Schuirmann 1987 ani inny w `notes/articles` [SPR]), wymaga PDF-u | bootstrap CI — w praktykach v005 (dec:48 „bootstrap CI”); PDF źródła NIESPRAWDZONY |
| wartość naukowa twierdzenia o KG | równoważność wynika z kodu (`OneOverX`, D19), więc test potwierdza implementację, nie hipotezę o wiedzy; recenzent może to uznać za test tautologii | ta sama informacja jako kontrola mechanizmu (jak własność W), bez udawania hipotezy |
| ryzyko | — | jedna hipoteza potwierdzająca, więc całość zależy od b) (niżej) |

Uzasadnienie: (iv′) daje największą moc tam, gdzie mechanizm działa, nie wymaga arbitralnego Δ ani brakującego źródła,
a przewidywanie z kodu i tak zostaje sprawdzone (przedział δ).

**Rewizja 8 — korekta (iii) vs (iv′) i opcja (iii″).** Trzy przesłanki z tabeli wyżej są błędne:
- **„Margines Δ bez źródła” — nieprawda.** v005 ma procedurę TOST (`v005-preregistration.md:70-72`,
  `analysis_v005/tests.py:7, 65-66` [SPR]): 90 % percentile bootstrap CI δ Cliffa (4 000 powtórzeń), m = 0,33 („small”)
  i obok m = 0,147 („negligible”), Romano i in. 2006 (`refs.bib: romano2006appropriate`, cytowanie już w
  `chapters/setup/main.tex:77`). PDF-u Romano nie ma w repozytorium [SPR, wyszukanie po nazwie]: **wymaga PDF-u przed
  użyciem w tekście v006**. Dotyczy też istniejącego cytowania w `setup/main.tex:77`.
- **„Moc ≈ 0,52” — dotyczy tylko Δ = 0,10.** Przy m = 0,147 moc wynosi ≈ 0,93 dla δ = 0,04 (przybliżenie normalne).
  Wartość dla procedury łącznej — niżej.
- **„Δ = 0,15 traci treść” — nieprawda:** 0,147 to próg „negligible”.
- **„Holm odbiera moc NKG” — nie musi.** Można przyjąć strukturę v005: przewaga (Q2) i równoważność (Q3) jako osobne
  pytania. Wtedy NKG ma α = 0,05, jak w (iv′).

Prawdziwy argument za (iv′) zostaje jeden: równoważność KG ≈ V0 przy b ≤ 100 jest mechaniczna. v005 przyznał to samo
dla P3Net (`chapters/limitations/main.tex:45`: „equivalence verdicts in that range are largely mechanical”). Za (iii″)
przemawia G1-5 (cel autora: rozdzielić, który rodzaj wiedzy daje oszczędność). **Rekomendacja naprawiacza wycofana:
(iii″) i (iv′) — decyzja autora bez rekomendacji.**

**(iii″):**
- **H1:** NKG-zamknięty vs V0 — przewaga, α = 0,05, miara D2 (d), horyzont 100, test warstwowy (D1).
- **Osobne pytanie (jak v005 Q3):** KG vs V0 — równoważność, procedura łączna niżej, zapisana w prerejestracji jako
  przewidywanie z mechanizmu (`OneOverX`, D19).
- **Do Limitations:** zdanie w stylu v005:45 (równoważność mechaniczna w obszarze b ≤ 100).

**Procedura łączna TOST dla KG vs V0 (Rewizja 8).** v005 liczył TOST per komórka. Moc ≈ 0,93 zakłada wynik łączny
po przestrzeniach, więc procedura musi być zapisana jawnie:
1. **δ zbiorcze** = średnia δ Cliffa z przestrzeni, z równymi wagami. Przy równej liczbie runów na przestrzeń (60 na
   ramię) to waga proporcjonalna do liczby runów i ta sama co w teście van Elterena (wagi 1/(N+1) równe), więc
   zgodne z D1. Znak: dodatni = KG szybszy.
2. **90 % CI:** warstwowy bootstrap percentylowy, 4 000 powtórzeń. W każdym powtórzeniu runy losowane ze zwracaniem
   osobno w każdej przestrzeni i w każdym ramieniu, δ liczone per przestrzeń i uśrednione jak w 1.
3. **Werdykt jak v005** (`tests.py:65-66`), z tą samą kolejnością: **equivalent**, gdy CI ⊂ (−m, m) (ma pierwszeństwo);
   **different**, gdy CI wyklucza 0; inaczej **inconclusive**.
4. **Marginesy:** m = 0,147 główny dla wyniku łącznego, m = 0,33 obok. To odwrotnie niż w v005 (tam w zdaniach m = 0,33);
   uzasadnienie: przy SE łącznym ≈ 0,034 margines 0,33 przesądza wynik. Odstępstwo od v005 zapisać w prerejestracji.
5. **Per przestrzeń — eksploracyjnie** (δ, CI, werdykt przy obu m). Przy 60 seedach połowa szerokości 90 % CI per
   przestrzeń ≈ 1,645 · 0,106 ≈ 0,17 > 0,147, więc przy m = 0,147 per przestrzeń prawie zawsze wychodzi
   „inconclusive”. Zapisać z góry, jak v005 dla E1 (`limitations/main.tex:47`).

**Sprawdzenie mocy dla tej procedury** [symulacja na rekordach `c674c91e`].
- **Dane:** rozkład miary D2 (d) P3-eLyMPuS (V0 v005) per przestrzeń, 9 przestrzeni v005 (bez NHB-II-Plus), 60 runów
  na ramię, 1 000 powtórzeń eksperymentu.
- **KG:** proporcjonalne skrócenie miary o r (brak celu bez zmian).
- **Bootstrap:** 400 powtórzeń na 15 eksperymentów; połowa szerokości CI = 0,056 = 1,645 · SD, czyli przybliżenie
  normalne jest trafne.

| r (oszczędność KG) | średnie δ | SD δ zbiorczego | P(equivalent, m = 0,147) |
|---|---|---|---|
| 0 | 0,00 | 0,034 | **0,99** |
| 0,05 | 0,05 | 0,034 | **0,85** |
| 0,10 | 0,09 | 0,035 | **0,52** |

SD zgadza się z przybliżeniem 0,033. Przy 10 przestrzeniach SD maleje o ≈ 5 %.

**Korekta wobec poprzedniej liczby:** ≈ 0,93 dotyczyło δ = 0,04 (cel C). Na mierze (d) to samo r = 5 % daje δ ≈ 0,05
i moc 0,85. Cele @75 i @100 są osiągane później, a udział RLL do b ≤ 100 wynosi ≈ 15 % (D19). Realistyczne r dla (d)
mieści się więc między 0,05 a 0,15, a moc równoważności — między ≈ 0,85 a < 0,52. Przy r ≈ 0,10 lub wyższym
prawdopodobny jest werdykt „different”, czyli KG oszczędza na RLL. To byłby wynik merytoryczny, nie porażka
procedury; zapisać interpretację z góry.

**Interpretacja werdyktów TOST dla KG vs V0 — do prerejestracji (Rewizja 9).** Znak δ: dodatni = KG szybszy. Wszystkie
werdykty dotyczą horyzontu 100, czyli wywołań FIHC 1–2 (`OneOverX`, D19). O późniejszym działaniu wiedzy o
zależnościach mówi tylko KG przy 350, eksploracyjnie.

| Werdykt | Znaczenie mechanizmu | Odpowiedź na G1-5 („który rodzaj wiedzy daje oszczędność”) |
|---|---|---|
| **equivalent** (CI ⊂ (−0,147; 0,147)) | Przewidywanie z kodu potwierdzone: wiedza o zależnościach nie zmienia budżetu do celu, bo wywołania 1–2 są weryfikowane, a rzadszy RLL daje pomijalną różnicę | Przy b ≤ 100 oszczędność, jeśli jest (H1), pochodzi z wiedzy o niezależności. Wiedza o zależnościach: **wynik zgodny z przewidywaniem z konstrukcji 1/x; test nie mówi o jakości wiedzy o zależnościach**. W Limitations zdanie o równoważności mechanicznej (jak v005:45) |
| **different, δ > 0 (KG szybszy)** | KG oszczędza na rzadszym RLL (szerszy kontekst `_find`, P7) więcej, niż zakłada górna granica δ ≤ ≈ 0,05 przy r = 5 % | Oba rodzaje wiedzy oszczędzają, przez różne mechanizmy: zależności przez RLL, niezależności przez pominiętą weryfikację. Porównanie wielkości δ_KG i δ_NKG — opisowo. Potwierdzić logiem: liczba ewaluacji RLL na run KG vs V0 (miara mechanizmu z G1-T7) |
| **different, δ < 0 (KG wolniejszy)** | Nie wynika z analizy kodu jako oszczędność, ale ma możliwy mechanizm. Ewaluacje RLL to prawdziwe ewaluacje nowych rozwiązań: punkty pośrednie podziału, `_compute(mid, var)` w `implementation/lib/src/p3net/v005/elympus.py:120`, w `_rll_gen` (l. 106–130). Wchodzą do archiwum i mogą poprawiać front. Rzadszy RLL w KG = mniej takich punktów. Druga możliwość: błąd implementacji | **Warunkowo.** Teza „przy b ≤ 100 wiedza o zależnościach szkodzi, bo zabiera eksplorację przez RLL” — **tylko jeśli** log źródła ewaluacji (FIHC / RLL / mixing, miara G1-T7) pokaże w V0 istotny udział punktów frontu z RLL, a w KG mniej ewaluacji RLL; przedtem testy W dla KG. **Bez tego potwierdzenia: anomalia, bez wniosku dla G1-5** (G1-5 rozstrzygnięte tylko przez H1) |
| **inconclusive** | CI zawiera 0 i wychodzi poza ±0,147 (prawdopodobne przy r ≈ 0,10, moc 0,52) | Brak twierdzenia o KG przy b ≤ 100; G1-5 rozstrzygnięte tylko dla wiedzy o niezależności (jak w (iv′)); KG przy 350 eksploracyjnie |

**Odpowiedź na G1-5 w zależności od H1 (Rewizja 10).** Kolumna G1-5 w tabeli wyżej zakłada odrzucenie H1. Pełne
kombinacje (wszystkie przy horyzoncie 100; „KG wolniejszy” zawsze warunkowo, zob. wyżej):

| Werdykt KG vs V0 | **H1 odrzucona** (NKG-zamknięty szybszy od V0) | **H1 nieodrzucona** |
|---|---|---|
| **equivalent** | Oszczędność daje wiedza o niezależności. KG zgodne z przewidywaniem z konstrukcji 1/x; test nie mówi o jakości wiedzy o zależnościach | Żaden rodzaj wiedzy nie daje potwierdzonej oszczędności przy b ≤ 100 — **wynik negatywny v006 przy małym budżecie**. KG — jak w lewej kolumnie |
| **KG szybszy** (different, δ > 0) | Oba rodzaje wiedzy oszczędzają, przez różne mechanizmy (RLL vs pominięta weryfikacja); wielkości δ porównać opisowo; mechanizm KG potwierdzić logiem liczby ewaluacji RLL | Oszczędność daje wiedza o zależnościach (przez rzadszy RLL), a wiedza o niezależności nie ma potwierdzonego efektu. **Odwrotnie niż przewidywania v006** — opisać jako taki; KG to osobne pytanie (TOST), nie hipoteza potwierdzająca przewagi, więc twierdzenie o oszczędności KG jest słabsze niż przy H1 |
| **KG wolniejszy** (different, δ < 0) | Oszczędność daje wiedza o niezależności. KG: po potwierdzeniu logiem — wiedza o zależnościach szkodzi przy małym budżecie (mniej eksploracji przez RLL); bez potwierdzenia — anomalia | Żaden rodzaj wiedzy nie daje potwierdzonej oszczędności; KG po potwierdzeniu logiem szkodzi, bez potwierdzenia — anomalia. **Wynik negatywny v006 przy małym budżecie** |
| **inconclusive** | Oszczędność daje wiedza o niezależności; o KG brak twierdzenia (jak (iv′)) | Brak potwierdzonej oszczędności z żadnego rodzaju wiedzy; o KG brak twierdzenia. **Wynik negatywny v006 przy małym budżecie** |

We wszystkich komórkach KG przy horyzoncie 350 to wynik eksploracyjny. Nie zmienia odpowiedzi na G1-5 dla b ≤ 100.

**Kierunek θ\* w każdej opcji (Rewizja 5).** Bez tego implementujący zgaduje (F1 z v005).

| Opcja D19 | Ramię selekcji q\* (D4, D5) | Miara selekcji | KG | NKG-zamknięty | NKG-1/x (θ_hi) | Wersje zepsute (D7) | Oracle (G1-O10) |
|---|---|---|---|---|---|---|---|
| (i) | KG | cel B, horyzont 350 (selekcja przy b = 350) | q\* | G = KG przy q\* (G1-O9 bez zmian) | q\* | od G przy q\* | baza z instancji docelowej przy q\* |
| (ii), (iii), (iv), (iv′) | **NKG-zamknięty** | miara D2 (d) (lub (a)), horyzont 100 (selekcja przy b = 100) | **bierze q\* z NKG-zamkniętego** (top q\* par) | q\* | q\* | od G przy q\* | jw. |

**Wpisy rejestru do zmiany przy (ii)–(iv′):**
- **G1-O9**, „NKG-zamknięty — (i) ten sam θ\* co KG” → „q\* wybierane na NKG-zamkniętym (D19); KG, NKG-1/x (θ_hi), wersje
  zepsute i oracle używają tego q\*”.
- **G1-14 K2**, „θ optymalne = najlepszy wynik P3-eLyMPuS z bazą” → „… P3-eLyMPuS-NKG-zamknięty z bazą przy danym q, miara
  D2, horyzont 100”.
- **D4 (a)**: „mediana miary D2 NKG-zamkniętego”.
- **D5 (a)**: „Selekcja tylko dla KG” → „tylko dla NKG-zamkniętego”.
- G1-O10 bez zmian w treści („przy q\*”).

Zastrzeżenie do zapisu: q\* optymalne dla NKG nie musi być optymalne dla KG przy 350 (eksploracyjnie). Krzywa P4 dla KG
pokazuje tę wrażliwość. Przy (i) zmienia się tylko G1-14 K2 i D4 (miara B/350).

**Zależność od promotora (Rewizja 5, uwaga 4).** Przy (ii)–(iv′) hipoteza potwierdzająca stoi na NKG.

| Odpowiedź | Co upada | Co powtórzyć | Koszt (worker-h; ramię ≈ 0,74 = 6,7 / 9 przy b = 350, 60 seedów, 9 przestrzeni v005; NHB-II-Plus NIESPRAWDZONE) | Czy zostaje hipoteza potwierdzająca |
|---|---|---|---|---|
| **b-1) „nie” — pominięcie weryfikacji daje błędne działanie mechanizmu** (np. gwarancja per zmienna z GECCO'26 §3.1 nie obejmuje pamięci z kontekstami innych zmiennych albo psuje harmonogram / CheckCircuits) | mechanizm NKG (G1-1) — obu ramion NKG | przeprojektowanie NKG (polityka weryfikacji, kod, testy W) + 6 ramion: NKG-zamknięty, NKG-1/x, 3 zepsute, oracle NKG ≈ 4,4; selekcja q\* (≈ 0,8) i krzywa P4 NKG (≈ 0,4) → **≈ 5,6 worker-h + ~1 dzień kodu**, jeśli po runach; przed G6 — 0 runów, samo przeprojektowanie | H1 upada do czasu przeprojektowania; po nim — H1 na nowym NKG. Bez nowego NKG: KG przy 100 ≈ V0 z konstrukcji; zastępcza — niżej („Hipoteza zastępcza”) |
| **b-2) „nie” — brak gwarancji teoretycznej, ale mechanizm działa poprawnie** (pominięcie weryfikacji nie jest objęte twierdzeniem, ale nie łamie kodu ani algorytmu) | tylko uzasadnienie teoretyczne drogi (ii): zdanie „oparcie w źródle: gwarancja per zmienna z GECCO'26 §3.1” (`v006-g0-domain-knowledge.md:342`) | nic; zmiana sformułowania: NKG = wariant empiryczny, poprawność odpowiedzi mierzona pomiarem cieniowym (D17) i wersjami zepsutymi (D7), nie zakładana | 0 | **tak** — H1 bez zmian w liczbach; w tekście „empirycznie”, bez powołania na gwarancję |
| **c) „nie”** (niezależność ≠ wiedza o f_true; szum to błąd wiedzy) | reguła G1-O9 (B) dla NKG-1/x (max D ≤ N) i interpretacja NKG jako „wiedzy o niezależności” | NKG-1/x z θ_lo = (D = 0) (opcja A z G1-O9) ≈ 0,74; NKG-zamknięty bez powtórki (ramię nie używa N), zmienia się tylko interpretacja: oszczędność z założenia „świat zamknięty”, a błędy z szumu = błędy wiedzy, mierzone pomiarem cieniowym (D17) i wersjami zepsutymi | **tak** — H1 NKG-zamknięty vs V0 bez zmian w liczbach; w tekście ostrożniejsze sformułowanie |

Treść pytania b) (`v006-g0-domain-knowledge.md:626` [SPR]): „pomijanie weryfikacji per zmienna niczego nie psuje”.
Oparcie w źródle to gwarancja per zmienna (l. 260–261: „gdy sąsiedztwo g w eG równa się sąsiedztwu w G”). Odpowiedź
„nie” może więc znaczyć (b-1) albo (b-2). Tylko (b-1) wymaga powtórki.

**Hipoteza zastępcza przy (b-1) — rachunek (Rewizja 6) [SPR, rekordy `c674c91e`, P3-eLyMPuS = V0 v005].**

Metoda:
- KG może się różnić od V0 w trzech miejscach: RLL (cały run), wywołania FIHC ≥ 3 i mixing. Dwa ostatnie zaczynają się
  dopiero po 2. końcu FIHC, z kodu.
- Początek tego obszaru szacuję z przedziału ze zdarzeń `fihc_end` w prefiksach b = 50 / 100 / 200 / 350: dolna i górna
  granica.
- RLL liczę heurystyką z D19.
- Górna granica efektu: KG oszczędza ułamek s ewaluacji „różnicowalnych” przed celem (proporcjonalne skrócenie budżetu
  do celu, brak celu = 351).
- s < 1, bo V0 też pomija weryfikację wg 1/x, a KG oszczędza tylko różnicę. Wartości s nie da się poznać bez runów KG.
- Moc: test przewagi, α = 0,05, 60 seedów × 10 przestrzeni, SE(δ) ≈ 0,033 (przybliżenie normalne).

| Miara (horyzont 350) | udział ewaluacji „różnicowalnych” przed celem (mediana) | wszystkie cele chybione | δ / moc przy s = 1 | s = 0,5 | s = 0,25 |
|---|---|---|---|---|---|
| cel B (@100) | 0,15–0,22 | 0,07 | 0,16–0,29 / ≈ 1 | 0,09–0,14 / 0,72–0,98 | 0,05–0,07 / **0,35–0,58** |
| cel @200 | 0,23–0,50 | 0,31 | 0,19–0,28 | — | — |
| cel @350 | 0,27–0,59 | 0,61 | 0,08–0,11 (cenzura) | — | — |
| **zagregowana @100 / @200 / @350** (jak D2 (d)) | 0,24–0,45 | 0,07 | 0,22–0,32 / ≈ 1 | 0,13–0,19 / 0,97–1,00 | 0,08–0,11 / **0,68–0,93** |

**Wniosek wprost.** Przy (b-1) v006 nie ma hipotezy potwierdzającej o zapewnionej mocy. Z miarą B moc spada do
0,35–0,58 już przy s = 0,25. Lepsza zastępcza, uzasadniona mechanizmem, a nie wynikami KG: miara zagregowana z celami
@100 / @200 / @350 przy horyzoncie 350. KG działa dopiero po 2. końcu FIHC, więc cele osiągane później obejmują większą
część obszaru, w którym działa mechanizm (0,24–0,45 zamiast 0,15–0,22). Cenzura zostaje niska (7 %). Moc nadal zależy
od s: 0,68–0,93 przy s = 0,25.

Zastrzeżenie do P11: udziały pochodzą z rekordów V0 v005 (struktura faz runu, nie wyniki KG), ale to dane testowe v005.

**Propozycja ochrony (porządkowa, do prerejestracji):** zapisać z góry **plan warunkowy**: „jeśli przed zamrożeniem (G6)
odpowiedź na b) brzmi (b-1), hipotezą potwierdzającą jest KG vs V0, miara zagregowana @100 / @200 / @350, horyzont 350
(D19 (i) z miarą jak D2 (d)), z selekcją q\* na KG”.

Przed zamrożeniem warto zrobić **pilotaż KG vs V0 na seedach deweloperskich** (30 z puli 1–60, G1-O2; b = 350;
10 przestrzeni; ≈ 0,75 worker-h; po kodzie z G4). Pilotaż mierzy s: oszczędność KG w obszarze po 2. końcu FIHC. Jeśli
moc przy zmierzonym s < 0,8, zapisać w prerejestracji wprost, że przy (b-1) wynik KG jest eksploracyjny. Seedy
deweloperskie nie są danymi testowymi (G1-14 P2). Przy (b-2) plan warunkowy nie jest potrzebny.

**Rewizja 7 — gdzie liczyć pilotaż.** ~~10 przestrzeni~~. Pilotaż ma iść **wyłącznie na konfiguracjach selekcji z D5**:
instancje źródłowe i baza z rotacji zagnieżdżonej (źródła \ {S, T}). Na instancjach docelowych liczyć go nie wolno.

Powód: s, moc i wybór hipotezy zastępczej to decyzje o projekcie analizy. Pilotaż na instancji docelowej, nawet na
seedach deweloperskich, przenosiłby wartości z tej instancji do projektu. To narusza G1-T6 (dec:83: „żadna wartość z
instancji testowej nie wpływa na bazę ani na θ”) co do ducha. Dosłowna treść wymienia tylko bazę i θ, więc do
prerejestracji trzeba rozszerzyć zasadę: „… ani na projekt analizy (miara, hipoteza, plan warunkowy)”.

Zakres pilotażu:
- **KG** przy q\* foldu na 20 konfiguracjach × 30 seedów deweloperskich (600 runów).
- **V0** na każdej instancji źródłowej raz: 9 instancji, czyli JAHS 3, FCNet 4, NB201 cifar100 i ImageNet16-120 2 (270 runów).
  V0 nie ma bazy, więc nie zależy od konfiguracji.

Koszt przy b = 350, czasy na run z P3-eLyMPuS v005 (JAHS 13,85 s z ładowaniem mostu, NB201 2,46 s, FCNet 0,025 s) [SPR, `per_run.csv`]:

| Ramię | JAHS | NB201 | FCNet | Razem |
|---|---|---|---|---|
| KG | 180 × 13,85 ≈ 2 490 s | 60 × 2,46 ≈ 150 s | 360 × 0,025 ≈ 9 s | |
| V0 | 90 × 13,85 ≈ 1 250 s | 60 × 2,46 ≈ 150 s | 120 × 0,025 ≈ 3 s | |
| **Suma** | | | | **≈ 4 050 s ≈ 1,1 worker-h** |

Zastrzeżenia:
- Czas NB201 cifar100 i ImageNet16-120 przyjęty jak cifar10-valid (NIESPRAWDZONE).
- NHB i NHB-II-Plus nie mają konfiguracji źródłowych w D5 (baza z innej rodziny, O11), więc pilotaż ich nie obejmuje.
- Założenie do zapisu: s ze źródeł przenosi się na cele.

**Bez dodatkowego kosztu w scenariuszu awaryjnym:** jeśli przed G6 zapadnie (b-1), selekcja q\* idzie na KG przy
b = 350 (D19 (i)). Jej runy na tych samych konfiguracjach zawierają już KG przy q\* i V0 (punkt q = 0 % siatki,
G1-O1: q = 0 % = pusty graf). Wtedy s liczy się z runów selekcji, a pilotaż nie jest potrzebny. Osobny pilotaż (≈ 1,1
worker-h) jest potrzebny tylko wtedy, gdy liczy się go przed odpowiedzią promotora, obok selekcji (iv′) przy b = 100 na
NKG-zamkniętym. Odpowiedź po G6 = jawne odstępstwo, raport obu wyników. Przy odpowiedzi przed G6
żadne ramię nie jest jeszcze policzone, więc koszt powtórki = 0 (zostaje tylko przeprojektowanie).

## 5. Wspólne przyczyny i kolejność wdrażania

**Wspólne przyczyny.**
1. **Reguła decyzji eksperymentu nie jest zapisana jako algorytm** (#1, #2, #3, #14, #26–#28, +B, sprz. 3–4).
   Naprawa u źródła: jedna karta „plan analizy głównej” w rejestrze — D1 + D2 + D3 + D4 + D5 + D19 razem (hipoteza, miara,
   budżety, selekcja, rotacja). Te pięć decyzji trzeba podjąć jednym blokiem, bo każda zmienia przedmiot pozostałych.
2. **Definicja pomiaru bazy nie jest zapisana jako algorytm** (#5, #6, #25, #29, #21, +A) → D6 + D15 + D18 jako jedna
   karta „procedura pomiaru bazy” (to zarazem rozpisanie kroku „procedura pomiaru” z G1-6, D16).
3. **Zachowanie NKG na brzegach nieokreślone** (#9, #10, #16, sprz. 7) → D8, z którego wynika D9.
4. **Projekt v006 oparty na danych testowych v005** (#12, #13, #30) → D11 + P11 + P8.
5. **NHB-II-Plus zależy od otwartego N-2** (#11, #19) → D13 + D14 jako wymagania wobec N-2, jak G1-O15.
6. **Nieaktualne liczby po kolejnych decyzjach** (sprz. 1, 2, 3, 9, 10) → P4 + P5, po D3 i D5.

**Spójność propozycji (przegląd całości).** D2 (a) + D3 (a) dają jedną wartość na run; test warstwowy D1 łączy po
przestrzeniach, nie po budżetach — zgodne z zastrzeżeniem D3 (a). Odsetek runów z celem przy b = 50 i 100 (D2) jest opisowy:
na horyzoncie 100 to ta sama informacja co cenzura, nie osobna hipoteza. D4 (a) wybiera q\* po medianie budżetu do celu
z horyzontem 100 (D2). D4 (a) wymaga D2. D5 (a) zakłada selekcję tylko dla
KG, co zgadza się z G1-O9; przy D19 (ii)–(iv) selekcja przechodzi na NKG-zamknięty (KG przy b ≤ 100 prawie nie zależy
od q), a θ\* nadal wspólne dla KG i NKG. D19 rozstrzyga też, czy runy selekcji wystarczą przy b = 100 (tak przy
(ii)–(iv)). D8 (i)(a) jest warunkiem kontroli z D9 (a). D6 (i) i D12 (a) zależą razem od d). D6 (iii) i
P8 (powtórka L5) muszą używać tej samej definicji D. D11 (a) i D1 (b) wymagają tego samego zakresu seedów (122–181).
Przy D9 (a) i D10 (a) lista ramion zostaje bez zmian: **9 ramion**. D14 nie należy do toru G (wymaganie wobec N-2).
Sprzeczności między propozycjami nie znalazłem.

**Zgodność z recenzją po jej rewizji (stan 2026-11-22).** Zgodne: #3/#28 ↔ D2 (cel C, horyzont 100; liczby cenzury
identyczne), #17 ↔ D10, #26 (waga „ważne”) ↔ P14 + D1, #27 ↔ D1 (test warstwowy na runach, 60 seedów; moce zgodne po
uwzględnieniu α), #29 ↔ D6 (v)(d), #23 ↔ D16 (rachunek kappy zgodny; wybór pełna tabela / próbka = decyzja autora),
#11 ↔ D14 (decyzja N-2; (c) przed (a)). Po drugiej rewizji recenzji zamknięte także: L1–L3 bez przeliczania (#25,
#29 ↔ D6), (b′) łamie Z-7 (#11 ↔ D14), koszt selekcji θ ≈ 6 i krzywych P4 ≈ 3 worker-h (§4 ↔ P4), CPU mostu ≈ 1,08 h
na ramię (§4 ↔ P4), #14 = 1 620/1 620.

**Drobne usterki w recenzji po drugiej rewizji (do poprawy przez jej autora; żadna nie zmienia propozycji):**
1. §4 „Selekcja θ” i „Rozbicie ramienia”: FCNet 0,17 s na run to wartość jednego runu (max); średnia `wall_seconds`
   P3-eLyMPuS FCNet b = 350 = 0,025 s (`per_run.csv` i `raw/`, 120 runów) [SPR]. Selekcja: FCNet 0,02 h zamiast 0,14 h
   (razem ≈ 5,9 zamiast 6,0 worker-h); „FCNet ×4 ≈ 0,006 h” → ≈ 0,001 h (suma 0,371 h jest poprawna).
2. #1, rekomendacja: „mediana budżetu do celu … uśredniona po budżetach” — nieaktualne wobec #3 (horyzont 100, jedna
   wartość na run) i #14 (jedna trajektoria).
3. §1, ryzyko 3: „koszt CPU ramion G plan zawyża ok. 4–9×” — po wierszu „Awarie mostu JAHS” w §4 (≈ 32 worker-h, „rząd
   szacunku autora”) to zdanie wymaga zastrzeżenia: zawyża obliczenia, nie ryzyko awarii.
4. §4 „Awarie mostu”: 3,5 + 9 × 3,2 ≈ 32 worker-h dotyczy samych ramion (30 seedów, 4 budżety); przy 60 seedach,
   selekcji θ i krzywych P4 (P4 w tym pliku) ≈ 48 worker-h — różnica zakresu, nie sprzeczność.
5. §4 „CPU mostu”: brak zastrzeżenia, że most był dzielony z innymi workerami, więc 1,08 h to górna granica.

**Kolejność.**
1. Blok D1–D5 + D19 (wspólna przyczyna 1; D19 przed D4 i D5).
2. D6, D15, D18 (wspólna przyczyna 2); D16 (procedura, w której mieszczą się).
3. D8 → D9; D7; D10; D12.
4. D11, D13, D14, D17.
5. Porządkowe P1–P3 i P5–P14 od razu (niezależne); P4 po bloku 1.
6. Po odpowiedzi promotora: a), b) → D8, G1-1, G1-T3; c) → G1-O9, D6 (v); d) → D6 (i), D12.

**Ryzyko zależności od promotora (Rewizja 5).** Przy D19 (ii)–(iv′) jedyna hipoteza potwierdzająca opiera się na NKG.
- **„Nie” na b) w sensie (b-1)** (mechanizm działa błędnie) usuwa ją do czasu przeprojektowania NKG: ≈ 5,6 worker-h
  + ~1 dzień kodu, jeśli po runach; 0 runów, jeśli przed G6. Zastępcza (KG, miara zagregowana, horyzont 350) ma moc
  0,68–0,93 przy s = 0,25 (D19) — bez gwarancji.
- **„Nie” w sensie (b-2)** (brak gwarancji, mechanizm poprawny): nic do powtórzenia, H1 zostaje, zmienia się
  sformułowanie (NKG jako wariant empiryczny).
- **„Nie” na c)** zostawia ją (NKG-zamknięty nie używa N), wymaga powtórki NKG-1/x (≈ 0,74 worker-h) i zmiany
  interpretacji.

Ochrona: plan warunkowy w prerejestracji (D19: przy „nie” na b) przed G6 → D19 (i)). Odpowiedź przed G6 to najtańsza
droga, więc warto przypomnieć promotorowi przed zamrożeniem.

## 6. Wpisy proponowane do `v007-ideas.md`

| Data | Pomysł | Skąd |
|---|---|---|
| 2026-11-22 | Zaufanie do wiedzy aktualizowane per zmienna w runie: odkrycie krawędzi wbrew zadeklarowanej niezależności przywraca weryfikację 1/x dla wszystkich par tej zmiennej (D8 (ii)(c)) | `v006-g1-validation-fixes.md` D8 |
| 2026-11-22 | Adaptacyjna polityka weryfikacji sterowana trafnością odpowiedzi z pomiaru cieniowego (D17) — rozwinięcie wpisu „polityka weryfikacji pod mały budżet” | D17 |
| 2026-11-22 | Skierowany VIG (kontekst g tylko z D(g←v)) zamiast symetrycznego — węższe konteksty, więcej trafień; wymaga zmiany RecursiveLL | D6 (ii) |
| 2026-11-22 | Pomiar czasu inferencji komórek NHB-II-Plus na własnym GPU jako źródło bazy f2 komórka–komórka (jeśli N-2 wybierze czas inferencji) | D13 (i)(b) |

## 7. Czego nie sprawdziłem i dlaczego

- Przyczyna awarii mostu JAHS w v005 i to, czy 32 s między próbami to praca workera (za recenzją §6.4).
- Czy w v006 most jest ładowany raz na kampanię, czy raz na ramię (zależy od G4).
- D19: podział historii na iteracje i RLL to heurystyka (zgodność liczby iteracji ze zdarzeniami 244/270 przy b = 50,
  205/270 przy b = 100). Udział RLL jest przybliżony, a δ dla KG to górna granica przy proporcjonalnym skróceniu,
  nie pomiar runów KG. Moce: przybliżenie normalne, bez remisów z cenzury i bez warstw. TOST — bez PDF-u.
- Seedy 777 / 888 w każdej komórce NB201 (D6 (v)(d)): sprawdzone na próbce co 7. komórki (2 233), liczby seedów
  na wszystkich 15 625.
- Tryb wsadowy zapytań JAHS (bez uruchamiania mostu). Sprawdzone w rewizji: `wall_seconds` obejmuje zapytania i
  oczekiwanie na załadowanie mostu (P4); 0,027 s na zapytanie (D17). Niesprawdzone: zimny start mostu poza runami i to, czy `surrogate_load_seconds`
  obejmuje pełne ładowanie modeli (~12 GB); log mostu pokazuje 6 ładowań XGBoost w 8 s (22:41:13–21).
- Koszt w warunkach v006 (bez innych metod na maszynie) — czasy z v005 mogą się różnić, kierunek nieznany.
- Metody spoza `p3net/v005/` (`experiments/methods/*`): tylko lista plików z bezpośrednim tworzeniem genotypów, bez
  czytania kodu; odsetek duplikatów funkcjonalnych przy Adamie w metodach N-5 (D14).
- Moce w D1: przybliżenie normalne, efekt jednorodny, bez symulacji. Odsetki celu w D2 — na rekordach v005, nie na
  ramionach v006; bez NHB-II-Plus. Liczba wpisów tabeli par (D16) i wzór na przedział kappy (bez źródła).
- Liczba runów z 3. wywołaniem FIHC (D10) — z rekordów v005; V0 z poprawką G0-6 może dać nieco inne liczby.
- NHB-II-Plus: dane, API, koszt zapytań — brak w repozytorium (jak w raporcie).
- Czas treningu na RTX 4090 i ceny RunPod — wymagają źródła zewnętrznego.
- Cytaty nieotwierane przeze mnie: Baluja s. 14 („100 %” / „50 %”), GECCO'20 (próg jakości), Lindauer–Hutter BP5 / BP12 /
  przyp. 4 (sprawdziłem tylko s. 10 „ought to count as part of its runtime”), LyMPuS §3.1, Hauschild s. 16 (10-fold CV;
  sprawdziłem s. 13: p_min = 0,2). Numery sekcji Kitchenhama §6.2.3 / §6.4.3 — cytaty znalazłem na stronach PDF 28 i 41.
- Wyniki L1–L6 (`.out`) — nie przeliczałem, czytałem tylko kod w miejscach wskazanych przez raport.
- Czy pickle HW-NAS-Bench zawiera energię dla cifar100 / ImageNet16-120 na tym samym urządzeniu (D5, P6) — pliku nie
  otwierałem; G1-O6 powołuje Li i in. 2021 §3.
- Własność prefiksu (D3) dla kodu v006 — kod jeszcze nie istnieje; stąd W i test na pilotażu.
- Raport §4 (tabela kosztów) i §5 (zarzuty recenzenta) — weryfikowałem tylko liczby użyte w propozycjach.
- `v006-carryover.md` E pkt 4 — nie czytałem ponownie; polegam na cytacie w dec:81.

## 8. Rewizja 4 — odpowiedzi na uwagi do pliku

| Uwaga | Stanowisko | Dowód | Zmiana w pliku |
|---|---|---|---|
| 1. Hipoteza główna a miejsce działania mechanizmu | **PRZYZNAJĘ RACJĘ** | `OneOverX` weryfikuje wywołania 1–2 niezależnie od VIG (`elympus.py:149-176`). Wywołania FIHC ≥ 3 i mixing to 0 % ewaluacji przy b ≤ 50 i ≤ 1,7 % przy b ≤ 100 (zdarzenia w runach b = 50 / 100). RLL ≈ 10–15 % ewaluacji, przed celem C mediana 5,3 % (heurystyka). Górna granica efektu KG δ ≈ 0,04 przy mocy ≈ 0,17. Cel C: 84 % trafień w 1. wywołaniu FIHC; IGD+ celu 4,3–11,8 razy gorsze od końcowego, HV 97–98 % | D19 (4 opcje, skutki dla D1–D5, moce); D2 „Co mierzy cel C”; D1, D4, D5 — odesłania |
| 2. D6 (v)(d): seedy NB201 | **PODTRZYMUJĘ** | cifar100 i ImageNet16-120 (200 epok): 15 625/15 625 komórek ma ≥ 2 seedy; wszystkie konteksty (3 125 na zmienną) i przekroje 2D (625 na parę) kompletne; seedy 777 i 888 wspólne. N nie spada do 0; opcja zastępcza zbędna | D6 (v) — liczby; §7 |
| 3a. Selekcja θ i krzywe P4 przy b = 100 | **PRZYZNAJĘ RACJĘ** (przy D19 (ii)–(iv)) | b = 100: 178 s na ramię (9 przestrzeni), JAHS 1,84 s / run, NB201 0,40 s, bez ładowania mostu [`per_run.csv`]. Selekcja ≈ 0,8 zamiast 5,9 worker-h, krzywe P4 ≈ 0,8 zamiast ≈ 6. Przy D19 (i) selekcja KG musi zostać przy 350 | D4, D5, D9, P4, §1 |
| 3b. Van Elteren, ERT/COCO bez PDF-u | **PRZYZNAJĘ RACJĘ** | brak plików w `notes/articles` (wyszukanie po nazwach) | D1, D2: „wymaga PDF-u przed użyciem w tekście” |
| 3c. NKG: weryfikacja + leniwa dominacja nierozdzielone | **PRZYZNAJĘ RACJĘ** | leniwa dominacja działa na odpowiedziach z pamięci bez weryfikacji, które w NKG pojawiają się przez pominiętą weryfikację | D10 — zastrzeżenie do prerejestracji |
| 3d. Nieaktualne zdania | **PRZYZNAJĘ RACJĘ** | §4 wstęp sprzeczny z §7; akapit D6 o rozbieżności zamkniętej w §5; nagłówek rewizji 1 z celem przy b = 100 | usunięte / poprawione |

### Rewizja 5 — odpowiedzi na uwagi do Rewizji 4

| Uwaga | Stanowisko | Dowód | Zmiana w pliku |
|---|---|---|---|
| 1. D19: (iv′) zamiast (iii) | **ZMIENIAM** (rekomendacja (iii) → (iv′)) | TOST przy Δ = 0,10 ma moc ≈ 0,52, a Δ nie ma źródła. Brak PDF-u TOST w `notes/articles` (wyszukanie: Schuirmann / equivalence / TOST — 0 plików). Równoważność KG ≈ V0 wynika z `OneOverX` (wywołania 1–2 zawsze weryfikowane), więc jako hipoteza testowałaby kod. (iv′) daje α = 0,05 dla NKG (δ ≈ 0,09 zamiast 0,10) | D19: wiersz (iv′), tabela (iii) vs (iv′), nowa rekomendacja |
| 2. Kierunek θ\* | **PRZYZNAJĘ RACJĘ** | G1-O9 (dec:107): „NKG-zamknięty — (i) ten sam θ\* co KG”; przy selekcji na NKG-zamkniętym kierunek się odwraca | D19: tabela źródła q\* per opcja i ramię; lista zmian G1-O9, G1-14 K2, D4, D5 (G1-O10 bez zmian) |
| 3. Kilka celów w horyzoncie 100 | **PRZYZNAJĘ RACJĘ** (nowa rekomendacja D2 (d)) | Cenzura @50 / @75 / @100: 0,31 / 0,49 / 0,60; „wszystkie chybione” 0,31; 137 vs 79 różnych wartości; test warstwowy na kontraście zastępczym: z −2,35 (zagregowana) vs −1,83 (C). Średnia po celach = 101 − pole pod ECDF runu, więc D1 i D4 bez zmian. ECDF (COCO) — wymaga PDF-u | D2: opcja (d), rachunki, rekomendacja (d) |
| 4. Ryzyko zależności od b) / c) | **PRZYZNAJĘ RACJĘ** | „Nie” na b): upadają oba NKG → ≈ 5,6 worker-h + kod, bez hipotezy potwierdzającej przy (iv′). „Nie” na c): powtórka tylko NKG-1/x (≈ 0,74), NKG-zamknięty nie używa N (G1-O9 (i)), więc H1 zostaje | D19: tabela skutków + plan warunkowy; §5: akapit o ryzyku |

### Rewizja 6 — odpowiedzi na uwagi do Rewizji 5

| Uwaga | Stanowisko | Dowód | Zmiana w pliku |
|---|---|---|---|
| 1. Moc hipotezy zastępczej przy „nie” na b) | **PRZYZNAJĘ RACJĘ** (i **ZMIENIAM** zastępczą: B → miara zagregowana @100 / @200 / @350, horyzont 350) | Przed celem B KG może różnić się od V0 w 15–22 % ewaluacji (RLL + wywołania FIHC ≥ 3 + mixing; przedziały ze zdarzeń `fihc_end` w prefiksach). Moc zależy od nieznanego s (oszczędność KG w tym obszarze): przy s = 0,25 dla B 0,35–0,58, dla miary zagregowanej (24–45 % obszaru, cenzura 7 %) 0,68–0,93. Wprost: przy (b-1) nie ma hipotezy potwierdzającej o zapewnionej mocy | D19: tabela, wniosek, nowy plan warunkowy, pilotaż KG na seedach deweloperskich (≈ 0,75 worker-h) do zmierzenia s |
| 2. (b-1) vs (b-2) | **PRZYZNAJĘ RACJĘ** | Pytanie b) = „pomijanie weryfikacji per zmienna niczego nie psuje” (`domain-knowledge:626`), oparte na gwarancji per zmienna (l. 260–261, 342). (b-2) odbiera tylko uzasadnienie teoretyczne: 0 powtórek, H1 zostaje. (b-1) wymaga przeprojektowania: ≈ 5,6 worker-h + kod po runach, 0 przed G6 | D19: dwa wiersze zamiast jednego; §5 |
| 3. Decyzje oparte na rekordach v005 → P11 | **PRZYZNAJĘ RACJĘ** | Wybór (d) policzono na seedach 62–91. Wyszukanie odwołań do rekordów w tym pliku, rejestrze, planie i notatkach G0 dało 7 pozycji wpływających na projekt (plan:11 / F-3, D1, D2, D3, D10, D19, G0-6, G0 §3 / F-2) oraz pozycje kosztowe | P11: lista (1)–(7) + pozycje tylko kosztowe + opis sprawdzenia kompletności |

### Rewizja 7 — odpowiedź na uwagę do Rewizji 6

| Uwaga | Stanowisko | Dowód | Zmiana w pliku |
|---|---|---|---|
| Pilotaż KG vs V0 na konfiguracjach selekcji z D5, nie na instancjach docelowych | **PRZYZNAJĘ RACJĘ** | W Rewizji 6 pilotaż szedł na „10 przestrzeniach”, czyli na instancjach docelowych. s, moc i wybór hipotezy zastępczej to decyzje o analizie, więc wartości z instancji docelowej wpływałyby na projekt. G1-T6 (dec:83) chroni dosłownie bazę i θ, więc proponuję rozszerzyć ją o projekt analizy. Koszt na 20 konfiguracjach D5 (KG 600 runów, V0 270 runów na 9 instancjach źródłowych, b = 350) ≈ 1,1 worker-h; 0, jeśli selekcja idzie na KG przy b = 350 (D19 (i)), bo q = 0 % = V0 | D19: akapit „Rewizja 7 — gdzie liczyć pilotaż” |

### Rewizja 8 — odpowiedź na uwagę do korekty D19 / (iii″)

| Uwaga | Stanowisko | Dowód | Zmiana w pliku |
|---|---|---|---|
| 1. Procedura łączna TOST i moc | **PRZYZNAJĘ RACJĘ** (i **ZMIENIAM** liczbę mocy) | v005 liczy TOST per komórka (`tests.py:65-66`). Procedura łączna: średnia δ z równymi wagami (zgodna z D1), warstwowy bootstrap 4 000 powtórzeń, werdykt jak v005 (equivalent ma pierwszeństwo), m = 0,147 główny, per przestrzeń eksploracyjnie (połowa CI ≈ 0,17 > 0,147). Symulacja na rekordach (miara D2 (d), 9 przestrzeni, 60 runów na ramię): SD δ 0,034 (przybliżenie 0,033 trafne), bootstrap CI = 1,645 · SD. Moc: 0,99 / 0,85 / 0,52 przy r = 0 / 0,05 / 0,10. Wcześniejsze 0,93 dotyczyło celu C i δ = 0,04; na (d) przy realistycznym r = 0,05–0,15 moc wynosi 0,85 do < 0,52 | D19: korekta przesłanek, (iii″), procedura, tabela mocy, rekomendacja wycofana |
| 2. Romano 2006 bez PDF-u | **PRZYZNAJĘ RACJĘ** | brak PDF-u w repozytorium (wyszukanie po nazwie); cytowanie w `chapters/setup/main.tex:77` [SPR] | D19: „wymaga PDF-u przed użyciem w tekście v006; dotyczy też `setup/main.tex:77`” |

### Rewizja 9 — odpowiedzi na uwagi do Rewizji 8

| Uwaga | Stanowisko | Dowód | Zmiana w pliku |
|---|---|---|---|
| 1a. D2 (d) bez porównania czułości | **PRZYZNAJĘ RACJĘ** (korekta zgłoszona przeze mnie, nienaniesiona) | Kontrast faworyzuje kanoniczne P3 (cele z jego median) i był liczony na seedach 62–91. Precedens kilku celów: `analysis_v005/spec.py:49`, `TARGETS = (0.90, 0.95, 0.99)` [SPR] | D2: porównanie z skreślone, uzasadnienie z projektu; P11 (2) bez zmian |
| 1b. D10: leniwa dominacja rozdzielana logiem | **PRZYZNAJĘ RACJĘ** (j.w.) | Leniwa dominacja oszczędza ewaluacje tylko wtedy, gdy pominięte f1 wymagałoby `_compute` (brak wpisu w pamięci); takie pominięcia da się policzyć w runie. Przybliżenie pierwszego rzędu, bo trajektoria potem się rozchodzi | D10: zastrzeżenie przepisane; nowa miara mechanizmu (G1-T7) |
| 2. Interpretacja werdyktów TOST i G1-5 | **PRZYZNAJĘ RACJĘ** | Kierunek „KG wolniejszy” ma możliwy mechanizm w kodzie: RLL ewaluuje nowe punkty pośrednie (`_rll_gen`, `implementation/lib/src/p3net/v005/elympus.py:106-130`, ewaluacja punktu pośredniego l. 120; zakres poprawiony w Rewizji 10), które trafiają do archiwum; rzadszy RLL w KG to mniej takich punktów. Bez logu nie da się tego odróżnić od błędu implementacji | D19: tabela 4 werdyktów × mechanizm × G1-5, kombinacja z H1; dwie nowe miary G1-T7 (liczba ewaluacji RLL na run; źródło każdej ewaluacji i udział punktów frontu z RLL) |

### Rewizja 10 — odpowiedzi na uwagi do Rewizji 9

| Uwaga | Stanowisko | Dowód | Zmiana w pliku |
|---|---|---|---|
| 1. G1-5 zależne od H1 (2 × 4) | **PRZYZNAJĘ RACJĘ** | Kolumna G1-5 w Rewizji 9 milcząco zakładała odrzucenie H1; przy H1 nieodrzuconej trzy z czterech werdyktów KG dają wynik negatywny v006 przy małym budżecie, a „KG szybszy” odwraca przewidywania v006 | D19: tabela 2 × 4 |
| 2. Sformułowanie „equivalent” | **PRZYZNAJĘ RACJĘ** | „Brak efektu z konstrukcji 1/x” to twierdzenie przyczynowe, którego test równoważności nie dowodzi; test sprawdza tylko zgodność z przewidywaniem | D19: wiersz „equivalent” |
| 3. „KG wolniejszy” warunkowo; pełna ścieżka | **PRZYZNAJĘ RACJĘ** (i poprawiam zakres) | Teza o szkodzie wymaga logu źródła ewaluacji; bez niego anomalia także dla G1-5. Zakres `110-128` był nieprecyzyjny: `_rll_gen` = `implementation/lib/src/p3net/v005/elympus.py:106-130`, ewaluacja punktu pośredniego l. 120 [SPR, grep] | D19: wiersz „KG wolniejszy”; §8 Rewizja 9: ścieżka i zakres |
