# P3-eLyMPuS z przeniesioną strukturą zależności — karta metody (tor G, plan (b-1))

Status: **ZATWIERDZONA** (2026-11-24, autor projektu; razem z propozycjami z §13). Decyzje D-G1–D-G16, tabela interpretacji §9,
własności W-G1–W-G22.

**Zasada karty (`CLAUDE.md` §4, „jedna wersja prawdy”).** Karta nie przepisuje treści rejestru: każda decyzja ma krótkie
brzmienie i ID źródłowe. Pełna treść, rachunki i dotychczasowe W: `../g1/v006-g1-decisions.md` (skrót `rej`),
`../g2/v006-g2-decisions.md` (skrót `g2`). Zakres zmian po b-1: `../g1/v006-g1-validation-fixes-4-addendum-5.md` §4.4
(skrót `ad5`) i `…-addendum-6.md` §4 (skrót `ad6`).

**Klasyfikacja b) = b-1** (decyzja autora 2026-11-24, `rej` U-3a). Obowiązuje `rej` Plan (b-1). Ramiona NKG
(pomijanie weryfikacji na podstawie niezależności) **wypadają**. Wpisy dotyczące wyłącznie NKG zostają w rejestrze dla
śladu i karta ich nie implementuje (lista w §16).

## 1. Źródła

- eLyMPuS: Przewoźniczek, Chicano, Komarnicki, Tinós, *LyMPuS — Limited Perfect Monotonical Surrogates*, GECCO'26
  (`przewozniczek2026lympus`), PDF w `notes/articles/linkage learn/` (wersja ze strony autora i arXiv); test
  niemonotoniczności i klauzule C1–C6, s. 2; ~~Twierdzenie 1 (fałszywa krawędź kosztuje tylko trafienia)~~ → wniosek z Twierdzenia 1: fałszywa krawędź kosztuje tylko trafienia (kontekst nadzbioru sąsiadów zawiera kontekst prawdziwy; treść twierdzenia tego nie mówi wprost) (poprawka opisowa 2026-11-28, decyzja autora; recenzja 3), 3A F8).
- Kod bazowy: `implementation/lib/src/p3net/v005/elympus.py` (`_sign` :48-49, `_ordering` :85-87, `_pc_gen` :89-99,
  `_rll_gen` od :106), P3: `p3/engine.py`, `p3/fihc.py`, `p3/mixing.py`. Kod v005 nietknięty (R2-D17); metoda = nowy
  pakiet `implementation/lib/src/p3net/v006/`.
- Konsultacje z M. Przewoźniczkiem: `rej` K-1, K-2 (2026-11-18), U-3a (2026-11-24).
- Pozostałe źródła przy decyzjach w rejestrze (G1-7, G1-13, G1-O7, G1-V2, A1 i in.).

## 2. Ramiona (plan (b-1))

| Ramię | Definicja | Przestrzenie | ID |
|---|---|---|---|
| **V0** | eLyMPuS v005 + pomijanie komórek niepoprawnych (G0-6) + pełny porządek wartości (G1-V12) + leniwa dominacja (G1-V10, R2-D7); pusty graf (= q = 0, θ = ∞) | 10 | G1-V10, R2-P15 |
| **V0-v005-order** | V0 z porządkiem v005 (odniesienie = pierwsza wartość poprawna); wrażliwość, eksploracyjnie | 9 (bez II-Plus) | R2-D8 |
| **KG** | V0 + graf zależności przy q\*: krawędzie przez `vig_known`, pozostałe pary kara +1 w linkage (droga iii) | 10 | G1-T1 (a), G1-T3, Plan (b-1) |
| **KG-losowy** | KG z grafem losowym o gęstości z q_r\*, per run ze strumienia seed + 10⁶ | 10 | R2-D20, Plan (b-1) |
| **słaba** | KG przy q\* z 10 % zamian krawędź ↔ para nieznana, gęstość stała | 9 | Plan (b-1), G1-V7, R2-D12 |
| **zła** | jak słaba, 50 % zamian | 9 | jw. |
| **oracle KG** | baza mierzona tą samą procedurą na instancji docelowej, przy q\*; ramię-miarka, wyłączone z W ochrony przed wyciekiem | 10 (II-Plus: 28 par, A7) | G1-O10, A7 |
| **MO-LS** | baseline local search z v005, kod bez zmian, seedy 122–181; porównanie KG vs MO-LS eksploracyjne | 10 | `g2` G2-D1 |

- Na II-Plus: V0, KG, KG-losowy, oracle KG (+ MO-LS) (Plan (b-1)). Runy główne: 4 620 (`rej` Plan (b-1), `g2` G2-D1).
- Wszystkie ramiona: b = 350, wyniki przy 50 / 100 / 200 z prefiksu (G1-V3); seedy 122–181 (G1-V11).
- Przewaga informacyjna KG wobec V0 (graf ze źródeł; na II-Plus krawędź momentum–optymalizator z definicji,
  R3-N6) ujawniana w prerejestracji i tekście (`CLAUDE.md` §3).

## 3. Decyzje: baza wiedzy

| ID | Decyzja | Źródło |
|---|---|---|
| **D-G1** | Stany pary i celu (f1, f2): w KG tylko „zależna” (krawędź) i „nieznana”; zależności zawsze pewne | G1-3, G1-4, Plan (b-1) |
| **D-G2** | Baza liczona skryptem na danych rozłącznych z testowymi; literatura tylko do kontroli; rotacja: graf z pozostałych zbiorów, nigdy ze zbioru docelowego; tabela źródło → cel | G1-9, G1-10, `rej` „Źródło → cel” |
| **D-G3** | Siła pary D = D_rank (odsetek przypadków, w których zmienia się którekolwiek porównanie dwóch wartości g), max symetryczne, średnia po parach wartości; jedna replika dla D (FCNet seedy 0–1, NB201 777, wycinek NHB seed 1); N liczone tą samą formułą tylko jako opis szumu źródła | G1-V6 (i)–(iii), (v); U-4 (2) po b-1 |
| **D-G4** | **Filtr szumu B:** zmiana kolejności liczy się tylko przy \|Δ\| > c·2σ, Δ = [f(u,b) − f(w,b)] − [f(u,b′) − f(w,b′)]; σ z rozrzutu między seedami tej samej konfiguracji na źródłach; c = najmniejsze, przy którym na samym szumie (dwa seedy tej samej konfiguracji) odsetek par z D > 0 ≤ α = 0,05. Działa tylko w pomiarze bazy (ewaluacja w biegu deterministyczna); JAHS: σ = 0, filtr bez skutku | U-4, U-4 (1), U-4 (3) |
| **D-G5** | Ranking per cel tylko par z D > 0 (P⁺); remis na progu → wszystkie pary z D ≥ D_progu; k = 0 dla q = 0, k = max(⌈q·\|P⁺\|/100⌉, min(3, \|P⁺\|)) dla q > 0 | G1-V6 (iv), R2-D12, R2-D21 |
| **D-G6** | Łączenie źródeł w KG: siła pary = średnia D ze źródeł | G1-O7 (d) |
| **D-G7** | Siatka q = {0, 5, 10, 20, 30, 50, 75, 100}; selekcja na {5, …, 75}; jedno q\* na fold, osobno dla rankingu f1 i f2; remis → mniejsze q; brak par z D > 0 dla obu celów → brak grafu, log | R2-D2, R2-D12, R2-P14 |
| **D-G8** | Selekcja **q\* na KG przy b = 350**, q_r\* na KG-losowym; seedy 1–30; foldy zagnieżdżone (źródła \ {S, T}); miara selekcji = miara główna D-G12 | Plan (b-1), G1-V4, G1-V5, R2-D13, `ad5` §4.4 |
| **D-G9** | NHB i II-Plus: q przenoszone z NB201 regułą `transfer_q` (max plateau); II-Plus: k od P⁺ wśród 28 par wspólnych z NHB-II; 38 par z nowymi HP „nieznana”; para momentum–optymalizator = krawędź z definicji, poza P⁺ i k | A3, G1-O11, G1-O12, G1-O13, R2-P20, R3-N6 |
| **D-G10** | Źródła bazy: NB201 ← cifar100 + ImageNet16-120 (200 epok); JAHS, FCNet ← pozostałe zbiory (wycinek JAHS: n kontekstów × 713 zapytań); NHB i II-Plus ← wycinek CIFAR-100 (G1-15, RunPod RTX 4090 Secure, n = min(n_kal, n_bud)) | G1-O6, G1-V18, G1-15, SP2, R3-V |

## 4. Decyzje: mechanizm w eLyMPuS

| ID | Decyzja | Źródło |
|---|---|---|
| **D-G11** | Graf → eLyMPuS i linkage: krawędzie bazy w `vig_known` od startu; pozostałe pary kara +1 w linkage piramidy (droga iii); weryfikacja 1/x **bez zmian** ~~jak w publikacji~~ jak w publikacji i kodzie referencyjnym (reguły „VIG pusty”, „po odkryciu”, reset — z kodu OLyMPuS, nie z publikacji; `v005/elympus.py:137-141` (poprawka opisowa 2026-11-28, decyzja autora; recenzja 3), 3A F9), we wszystkich ramionach; reguła „VIG pusty” wyłączona od 3. wywołania, gdy graf niepusty (log numeru wywołania każdej ewaluacji) | G1-T1 (a), G1-2, R2-D15 |
| — | Porównanie wartości: pełny porządek par wartości poprawnych, bez punktu odniesienia; wartość dająca komórkę niepoprawną = brak we wpisie, bez ewaluacji; wpisy o różnych zbiorach wartości poprawnych porównywane na części wspólnej | G1-V12, G1-O3, G0-6 (ii) |
| — | Leniwa dominacja („f2 najpierw”): f1 pomijane tylko, gdy odpowiedź o f2 z pamięci bez weryfikacji i r2 < 0; licznik pominięć i oszacowanie zysku (`virtual[g]`) | G1-V10, R2-D7 (A2 traci przedmiot po b-1) |
| — | Akceptacja ruchu w FIHC na dominancji: każdy cel porównywany osobno — chroni przed problemem „middle” (FOGA'25) | G0-A1; potwierdzone przez M. Przewoźniczka (U-3a, pyt. 5) |

## 5. Decyzje: miary i log

| ID | Decyzja | Źródło |
|---|---|---|
| **D-G12** | Miara główna (b-1): średnia trzech budżetów do celu przy celach @100 / @200 / @350 (mediany kanonicznego P3), HV ≥ cel albo IGD+ ≤ cel; brak celu = 351; horyzont 350. Wrażliwość eksploracyjna: kary PAR2, PAR10 z tych samych historii | Plan (b-1), G1-V2, R3-PAR, `ad5` §4.4 |
| **D-G13** | Cele: NB201 (cifar100, ImageNet16-120) z kanonicznego P3 przy b = 350 na seedach 182–211, prefiksy; II-Plus z N-5 (seedy 62–91, nowe runy); w hashu G6a / G6b | R2-D6, A8-I, A8-II |
| — | Log mechanizmu od pierwszego runu: źródło każdej ewaluacji (FIHC / RLL / mixing), numer wywołania, liczba ewaluacji RLL, udział punktów frontu z RLL, pominięcia leniwej dominacji, końcowy VIG (analiza G1-O8), duplikaty funkcjonalne (II-Plus) | G1-T7, G1-V19, R2-D15, G1-O8, R2-D14 |
| — | Pomiar cieniowy: odpowiedzi z pamięci bez weryfikacji sprawdzane poza budżetem i cache; tablice i II-Plus cały run, JAHS ewaluacje 1–100 (opisowo); historia z pomiarem = bez niego | R2-D11 po b-1 |

## 6. Decyzje: hipotezy i testy

| ID | Decyzja | Źródło |
|---|---|---|
| **D-G14** | **H1′:** KG vs V0, test (B) studentyzowana permutacja, dwustronnie, α = 0,05, K = 10 warstw (przestrzenie), n = 60 par (seedy), miara D-G12. **H2′:** KG vs KG-losowy, test (B), α = 0,05, **tylko po odrzuceniu H1′ na korzyść KG** (procedura sekwencyjna) | Plan (b-1), A1, R2-D9 |
| — | Test (B): algorytm A1 kroki 1–9; werdykty na T; T′ opisowo; analiza wrażliwości (A); zdania o FWER z A1 (bez „kontroluje FWER na 0,05 we wszystkich układach”) | A1, T/T′, R3-T |
| — | EX4 (pilotaż s, przed G6a, bo b_class = b-1 przed G6a): „moc < 0,8” → wynik KG eksploracyjny, tekst „nie wykazano mocy 0,8” | EX4 |
| — | Osobne pytanie, poza rodziną H1′: TOST KG vs V0 przy horyzoncie 100, m = 0,147 (0,33 w suplemencie), etykiety B̄, M1, Y | TOST, M1, R2-D10, `ad5` §4.4 |
| — | Eksploracyjnie / opisowo: V0-v005-order vs V0 (R2-D8); słaba, zła, oracle vs KG; KG vs MO-LS (G2-D1); efekt per rodzina i bez każdej rodziny (R2-D16); krzywe P4 dla KG (R2-D13, R2-P21) | jw. |
| — | ~~**[otwarte, zaległość `g2` G2-D13]** MDE i FWER testu (B) dla H1′ przy K = 10 — rachunek syntetyczny, start na „uruchom” autora~~ → wykonane 2026-11-25 (model syntetyczny): FWER 0,045–0,056 (średnia 0,0511 ± 0,0005); MDE (moc 0,8) δ = 0,024–0,098 zależnie od ρ i σ_KG; liczby i założenia: `../g2/v006-g2-decisions.md` G2-D13 (A1), pliki `../g2/calc/h1p_*.json` | A1, `ad5` §4.4 |

## 7. Decyzje: walidacje na źródłach

| ID | Decyzja | Źródło |
|---|---|---|
| **D-G15** | Walidacja filtra B: krawędzie top q\* z B i bez B vs wzorzec ze średniej po seedach — Jaccard, krawędzie fałszywe i brakujące, per cel; opisowo, bez stopu; kalibracja c i walidacja na rozłącznych seedach (NB201 bez trzeciego seeda: walidacja krzyżowa cifar100 ↔ ImageNet16-120) | `g2` G2-D2a, G2-D12 D1 |
| **D-G16** | Leave-one-source-out: odsetek krawędzi top q\* jednego źródła będących krawędziami top q\* odłożonego źródła, per cel; opisowo, z interpretacją w prerejestracji | `g2` G2-D2b |
| — | Zgodność grafu f2 NB201 cifar100 ↔ ImageNet16-120 przed G6a; NHB ↔ NB201: porównanie protokołów z PDF-ów | R2-D18 |
| — | Tabela par i kontrola z literaturą: procedura G1-6, kroki 1–5 (G2-D6–D8, G2-D5: kappa przed dyskusją, nierozstrzygnięte = „brak źródła”), między G6a i G6b; nie zmienia bazy, q, ramion ani hipotez | G1-V16, R2-P22 |

## 8. Kolejność, seedy, wyciek, awarie, kod

- Kolejność: G6a → treningi → bazy → selekcja (EX1) → EX6 → cele II-Plus → kappa → G6b → G7 (R2-D4). Przed G6a: CPU na
  NB201 cifar100 i ImageNet16-120 (kalibracja n, cele, EX2, EX3, EX4, R2-D18, walidacje D-G15 i D-G16 — `plan:25`),
  A5, N-4. Bazy JAHS i FCNet po G6a (A4, R2-P7).
- Seedy: selekcja 1–30, pilotaże 31–60 (~~wspólne~~ → EX2 / EX3 31–45, EX4 46–60, R5-A 2026-11-28), ramiona 122–181, P4 122–151, cele NB201 182–211, N-5 i Q-3 na II-Plus 62–91
  (R2-D13, A8-I, A8-II, `CLAUDE.md`).
- Wyciek: żadna wartość z instancji docelowej w bazie ani w q (G1-T6); przed G6b ramiona G na prawdziwych instancjach
  tylko z listy EX1–EX6 (A11), przy (b-1) ramiona EX wg planu (b-1); decyzje globalne tylko z NB201 cifar100 i
  ImageNet16-120 (R2-D5). Ujawnienie P11 (G1-T6).
- Awarie: R2-D19. Kod v005: AST = `c674c91e` (R2-D17).

## 9. Tabela interpretacji H1′ × H2′ (do prerejestracji)

Zakres każdego zdania: 10 badanych przestrzeni, budżet ≤ 350, miara D-G12; uogólnienie na inne problemy to
ekstrapolacja (`CLAUDE.md` §3). KG różni się od V0 pakietem: treść grafu, gęstość grafu i wyłączenie reguły „VIG pusty”
(R2-D15, R3-TXT); H2′ (graf losowy o gęstości z q_r\*) oddziela treść od gęstości. Mechanizm (np. rzadszy RLL) to
hipoteza sprawdzana logiem, nie wynik testu.

| H1′ (KG vs V0) | H2′ (KG vs KG-losowy) | Zdanie |
|---|---|---|
| odrzucona, KG szybszy | odrzucona, KG szybszy | Przeniesiona struktura zależności zmniejsza budżet do celu względem V0, a efekt zależy od treści grafu, nie tylko od jego gęstości. |
| odrzucona, KG szybszy | nieodrzucona | KG jest szybszy od V0; nie wykazano, że decyduje treść grafu — efekt może pochodzić z samej obecności krawędzi lub z wyłączenia reguły „VIG pusty”. |
| odrzucona, KG szybszy | odrzucona, losowy szybszy | KG jest szybszy od V0, ale graf losowy ~~o tej samej gęstości~~ z gęstością dobraną tą samą procedurą (q_r\*) (poprawka opisowa 2026-11-28, decyzja autora; recenzja 3), 3B R3B-07) jest szybszy od KG: korzyść nie wynika z treści przeniesionej struktury. |
| nieodrzucona | nie testowana (opisowo) | Nie wykazano różnicy między KG a V0 przy horyzoncie 350. Brak istotności nie oznacza równoważności; o równoważności przy horyzoncie 100 mówi osobno TOST. |
| odrzucona, V0 szybszy | nie testowana (opisowo) | Przeniesiona struktura zależności spowalnia P3-eLyMPuS względem V0 na badanych przestrzeniach. |

- **EX4 = „moc < 0,8”:** każde zdanie poprzedzone „Eksploracyjnie:” i uzupełnione „nie wykazano mocy 0,8”.
- Zdania z rodziny „equivalent” TOST i M1 dopisywane obok, bez zmiany werdyktu H1′.
- ~~**[otwarte, A9]**~~ **Rozstrzygnięte 2026-11-24** (§13 pyt. 1; przekreślenie 2026-11-28) A9 zabrania tytułu i abstraktu „wiedza dziedzinowa przyspiesza P3-eLyMPuS”; A9 pisane pod NKG
  i do przepisania po b-1 (`ad5` §4.4). Propozycja: zakaz zostaje dla wszystkich wierszy poza pierwszym; w pierwszym
  dopuszczalne „transferred dependency structure reduces the budget to target … on the studied spaces” (nie
  „wiedza dziedzinowa”, G1-11).

## 10. Własności do sprawdzenia testami (poziom 1)

Własności z rejestru obowiązują bez przepisywania (W przy: G1-V3, G1-V6, G1-V7, G1-V10, G1-V12, G1-O3, R2-D2, R2-D6,
R2-D7, R2-D11, R2-D12, R2-D13, R2-D15, R2-D17, R2-D18, R2-D19, R2-D20, R2-D21, A1, A3, A4, A7, A8-I, A8-II, A10, A11,
EX4, TOST, T/T′, M1, R3-PAR, R3-N6, Plan (b-1)). Nowe albo zmienione:

| ID | Własność |
|---|---|
| W-G1 | Graf pusty (q = 0): historia KG = historia V0 przy tym samym seedzie |
| W-G2 | Krawędzie bazy w `vig_known` przed 1. wywołaniem FIHC; pary spoza bazy z karą +1 w linkage |
| W-G3 | Weryfikacja 1/x w KG identyczna jak w V0 (harmonogram, RLL, CheckCircuits) poza regułą „VIG pusty” |
| W-G4 | Reguła „VIG pusty” wyłączona od 3. wywołania tylko przy niepustym grafie; log numeru wywołania |
| W-G5 | Filtr B: \|Δ\| ≤ c·2σ → porównanie traktowane jak remis; \|Δ\| > c·2σ → jak bez filtra |
| W-G6 | Filtr B z σ = 0 (JAHS) = brak filtra (bajtowo ta sama baza) |
| W-G7 | Kalibracja c: najmniejsze c z siatki, przy którym odsetek par z D > 0 na samym szumie ≤ 0,05; ~~seedy kalibracji rozłączne z seedami walidacji D-G15~~ jednostki (zbiór, seed) kalibracji rozłączne z jednostkami walidacji D-G15 (decyzja autora 2026-11-26, Q1-29) |
| W-G8 | Filtr B nie działa w biegu metody (ewaluacje deterministyczne); kod biegu nie importuje filtra |
| W-G9 | N liczone i raportowane, ale nie wchodzi do żadnej decyzji ramienia (U-4 (2) po b-1) |
| W-G10 | Selekcja q\* na KG przy b = 350, q_r\* na KG-losowym; seedy 1–30; wejście selekcji bez wartości z celu foldu |
| W-G11 | Słaba i zła: zamiana krawędź ↔ para nieznana, gęstość stała, liczba zamian wg R2-D12, strumień seed + 10⁶ |
| W-G12 | KG-losowy: gęstość z q_r\*, graf per run ze strumienia seed + 10⁶; ~~przy q_r\* = q\* oba ramiona identyczne i liczone raz (R2-D20)~~ → **zawsze losowy, także przy q_r\* = q\*** (R2-D20a, decyzja autora 2026-11-28; mój błąd przy przepisywaniu R2-D20) |
| W-G13 | Miara D-G12: brak celu = 351; cele @100 / @200 / @350; wartości @50–@100 z prefiksu zgodne z A8-I |
| W-G14 | Pomiar cieniowy: zakres JAHS 1–100 z flagą; tablice i II-Plus cały run; historia bez zmian |
| W-G15 | H2′ liczone potwierdzająco tylko po odrzuceniu H1′ na korzyść KG; inaczej opisowo bez p-value |
| W-G16 | Skrypt raportu wybiera zdanie §9 wyłącznie z werdyktów H1′, H2′ i klasy EX4 |
| W-G17 | Walidacje D-G15, D-G16 czytają tylko źródła, nigdy instancji docelowej; wyjście bez p-value |
| W-G18 | II-Plus: krawędź momentum–optymalizator w KG, KG-losowym i oracle; nie w V0; poza P⁺, k, losowaniem |
| W-G19 | MO-LS: konfiguracja v005 bajtowo poza seedem, przestrzenią i budżetem; porównanie poza rodziną H1′ |
| W-G20 | Brak ramion NKG w konfiguracji G6a i G6b; strażnik odmawia ramienia NKG |
| W-G21 | Log mechanizmu (§5) obecny od pierwszego runu każdego ramienia |
| W-G22 | Ramiona różnią się tylko grafem (KG, losowy, słaba, zła, oracle) albo porządkiem (V0-v005-order); reszta konfiguracji bajtowo jak V0 |

## 11. Odstępstwa od eLyMPuS (publikacja)

- Zmienne niebinarne: pełny porządek wartości zamiast porównania z jedną wartością (G1-V12; potwierdzone przez
  M. Przewoźniczka, U-3a pyt. 4).
- Graf startowy z bazy (`vig_known`), kara +1 w linkage, wyłączenie reguły „VIG pusty” przy niepustym grafie.
- Leniwa dominacja (nasz pomysł, raport G0 §4.3).
- Pomijanie komórek niepoprawnych (G0-6 (ii)).
- Filtr szumu B w pomiarze bazy (nie w metodzie); „weighted non-monotonicity check is not available” (GECCO'26 noised,
  s. 1) — B to nasza konstrukcja (U-4).

## 12. Wpisy rejestru niezaimplementowane po b-1

NKG-zamknięty, NKG-1/x i ich pochodne: G1-1, G1-1′, G1-V8, G1-O9 (reguła D ≤ N), A2, R2-D1 (H1–H3), R2-D3 (część NKG),
TOST i A10 w części NKG, tabele R3-TXT dla NKG. Zostają w rejestrze dla śladu.

## 13. Pytania do autora

**Rozstrzygnięte 2026-11-24 (zatwierdzenie karty przez autora): obie propozycje przyjęte.** Pytanie 1: zakaz z A9 dla wszystkich wierszy §9 poza pierwszym; w pierwszym dopuszczalne zdanie o przeniesionej strukturze zależności na badanych przestrzeniach, bez „wiedzy dziedzinowej”. Pytanie 2: EX2 po b-1 wg propozycji.

1. **§9, A9:** czy przyjąć propozycję co do tytułu i abstraktu (zakaz poza pierwszym wierszem tabeli)?
2. **A10 (EX2) po b-1:** kontrasty KG–V0 i KG–KG-losowy, ramiona V0, KG i graf losowy przy q ∈ {10, 30}, bez
   NKG-zamkniętego i bez kontroli q = 0 [MÓJ WNIOSEK z `ad5` §4.4 „wg listy ramion”]. Zatwierdzasz?

## 14. Doprecyzowania po pytaniach autorów testów G3 (decyzje autora 2026-11-26)

| ID | Doprecyzowanie | Pytanie |
|---|---|---|
| **D-G11a** | Krawędzie grafu celu c (baza ∪ `definition_edges`) są **wpisane do VIG `elympus[c]` przed 1. FIHC** (graf zasiany, G1-2; G1-T1 (a)), więc działają jako kontekst porównań i przez `vig_known` w linkage. Reguła „VIG pusty” patrzy **tylko na zależności odkryte** (bez zasianych); w KG działa w wywołaniach 1–2 jak w V0 i jest wyłączona od 3. wywołania (W-G4, R2-D15) | Q1-03 |
| **D-G4a** | Gdy żadne c z siatki nie spełnia warunku kalibracji (odsetek par z D > 0 na samym szumie ≤ 0,05): `calibrate_c` zwraca brak wyniku, wpis w logu; budowa bazy dla tego źródła wstrzymana — **stop do decyzji autora** | Q1-04 |
| **D-G12a** | Cel miary głównej osiągnięty, gdy **HV ≥ cel_HV albo IGD+ ≤ cel_IGD+** (którykolwiek); cele liczone dla obu wskaźników tam, gdzie oba są policzalne (IGD+ wymaga frontu odniesienia) (doprecyzowanie 2026-11-28, rejestr R6-B: „policzalne” = zdefiniowane w v005 albo U-2 → jeden wskaźnik na przestrzeń); budżet do celu = pierwsza ewaluacja spełniająca którykolwiek warunek | Q1-09 |

| ID | Własność |
|---|---|
| W-G4a | KG: w wywołaniach 1–2 decyzja o weryfikacji = decyzja V0 przy tych samych zależnościach odkrytych; zasiane krawędzie nie liczą się do „VIG niepusty” |
| W-G7a | Brak c spełniającego warunek → brak wyniku kalibracji i wpis w logu; żadna wartość domyślna c |
| W-G13a | Budżet do celu = min(pierwsza ewaluacja z HV ≥ cel_HV, pierwsza z IGD+ ≤ cel_IGD+); brak obu → 351 |
- **Q1-29 (2026-11-26, decyzja autora):** W-G7 — rozłączność dotyczy jednostek (zbiór, seed), nie numerów seedów; plan G2-D12 D1 (cifar100 ↔ ImageNet16-120, seedy 777/888) ją spełnia.
- **Q1-32 (2026-11-26, decyzja autora):** strażnik W-G17 zna fold: `SOURCE_ONLY_GUARD(name, target)` odrzuca cel foldu i ~~`"NB201/cifar10"`~~ wszystkie „Wykluczone wszędzie” z rejestru `g1/v006-g1-decisions.md:186` (`"NB201/cifar10"`, `"NAS-HPO-Bench-II/cifar10"`, `"NAS-HPO-Bench-II-Plus/cifar10"`; poprawka 2026-11-26, Q1-34 — pierwszy zapis pominął NHB), pozostałe zbiory JAHS / FCNet przepuszcza jako źródła; ograniczenie „przed G6b tylko EX1–EX6” (A11) egzekwują skrypty, nie strażnik.
- **Q1-38 (2026-11-26, decyzja autora):** strażnik W-G17 odmawia (`ValueError`) każdej nazwy instancji spoza listy znanych instancji (`v006-interfaces.md` §10 I-S7, runda 3) — odmowa domyślna, żeby literówka nie przepuściła instancji docelowej.
- **D-G4b (2026-11-26, decyzja autora; I1-07):** kalibracja c **osobno dla każdej rodziny** i zawsze per fold, wyłącznie na źródłach foldu (c to parametr metody — `CLAUDE.md` §3, bez wartości z instancji docelowej). NB201: bez zmian (G2-D12 D1). **FCNet:** 4 powtórzenia na konfigurację (Klein, Hutter 2019, s. 2: „We repeated the training of each configuration 4 independent times with a different seed” [SPR]); ~~G1-V6 (v) zużywa seedy 0–1, więc c kalibrowane na szumie seedów **2 vs 3** [MÓJ WNIOSEK: seedy 2–3 wolne];~~ → **poprawka 2026-11-28 (decyzja autora; mój błąd):** G1-V6 (v) używa wszystkich 4 seedów — D na połówce A (seedy 0, 1), N = A vs B (seedy 2, 3) (`g1/v006-g1-validation-fixes-0.md:267` [SPR]); c kalibrowane na szumie **A vs B** (jak NB201: 777 vs 888); w każdym z 4 foldów kalibracja na pierwszym źródle, walidacja na drugim (kolejność źródeł: protein, slice, naval, parkinsons bez celu) [MÓJ WNIOSEK: reguła wyboru]. **NHB-II, II-Plus (wycinek G1-15):** brak wolnych seedów → c z foldu NB201. **JAHS:** N = 0 (G1-V6 (v)), filtr nie zmienia D.
- **D-G4c (2026-11-28, decyzja autora; recenzja 3A F1, synteza S7):** σ = **jedna stała na (źródło, cel)**: σ² = ½ · średnia (f_rep1 − f_rep2)² po ocenionych konfiguracjach (replika: NB201 seed 777 / 888, FCNet połówka A / B, wycinek NHB seed 1 / 2); kalibracja c liczy szum na **tej samej strukturze przypadków co D** (C(kb, 2) par wartości zmiennej kontekstu~~, z repliką zamiast zmiany kontekstu~~ → funkcja szumu e = (f_rep1 − f_rep2)/√2 liczona tą samą procedurą co D, I-D4; poprawka opisowa 2026-11-28, R5-C), tak by próg „≤ 5 % par z D > 0 na samym szumie” dotyczył D. Przed kalibracją na NB201 tani test na funkcji syntetycznej (start na „uruchom”, koszt podany przed startem). Zastępuje niedookreślenie D-G4 / W-G7 co do σ i struktury szumu (kod `graph.py:126, 153` do zmiany).
- **D-G15a (2026-11-28, decyzja autora; recenzje 3A F2, 3C C-13; S10):** wzorzec walidacji D-G15 z **repliki rozłącznej** z badanym grafem: NB201 — graf z 777, wzorzec z 888; FCNet — graf z połówki A, wzorzec z połówki B. ~~„wzorzec ze średniej po seedach”~~ (D-G15).
- **D-G15b (2026-11-28, decyzja autora; recenzja 3C C-05; S11):** walidacje D-G15 i D-G16 biegną **po EX1, przed G6b**, przy q\* foldu; ich interpretacja zapisana w G6a (przed danymi). Zastępuje umiejscowienie „przed G6a” (karta §8, `plan:25`).
- **D-G4d (2026-11-28, decyzja autora; recenzja 3C C-09; synteza S8):** na NB201 **każde źródło ma swoje c**: D z cifar100 filtrowane przez c_A (kalibracja na cifar100), D z ImageNet16-120 przez c_B (kalibracja na ImageNet16-120); walidacja krzyżowa jak G2-D12 D1. NHB-II i II-Plus (wycinek G1-15 = treningi CIFAR-100): **c_A** [MÓJ WNIOSEK przyjęty przez autora: najbliższy zbiór], z ujawnieniem różnicy sprzętu i protokołu (G1-15). Zastępuje `c_from = "NB201/cifar10-valid"` (D-G4b, I-L3) bez wskazania c_A / c_B. **Część o NHB-II i II-Plus zastąpiona przez D-G4g (2026-12-01).**
- **D-G4e (2026-11-28, decyzja autora; recenzja 3C C-08; synteza S9):** w foldzie zagnieżdżonym (T, S) c liczone **na źródłach \ {S, T}**, gdzie się da: FCNet — c per (T, S) z dwóch pozostałych źródeł (kalibracja na jednym, walidacja na drugim, szum połówek A vs B); NB201 — zostaje jedno źródło, więc c z S, z jawnym zastrzeżeniem w prerejestracji; JAHS — N = 0, nie dotyczy. Zastępuje „per cel, 1. źródło foldu” z D-G4b dla runów selekcji.
- **D-G13a (2026-11-28, decyzja autora; R4 S16):** cele miary dla 9 przestrzeni v005 (także źródeł S w EX1): @50, @75, @100, @200, @350 = mediany kanonicznego P3 z rekordów `c674c91e` (seedy 62–91), liczone skryptem i zapisane z hashem w G6a. Uzupełnia D-G13 (która wymieniała tylko źródła NB201 i II-Plus).
- **Ramiona eksploracyjne KG-f1, KG-f2 (2026-11-28, decyzja autora; R4 S22):** KG z grafem tylko dla jednego celu (drugi cel: graf pusty jak V0), tylko NB201 cifar10-valid, seedy 122–181, b = 350, opisowo, poza H1′ / H2′; przypisanie efektu KG do f1 i f2 (struktura f2 wspólna dla zbiorów z definicji, HW-NAS-Bench s. 4). Uzupełnia §2.
- **D-G4f (2026-11-30, decyzja autora; R11-A, R11-G):** c = kwantyl 0,99 |Δ| / (2σ) po przypadkach czystego szumu ze zmianą znaku
  (wszystkie pary razem, oba kierunki), w górę do 0,25. Zastępuje regułę „≤ 5 % par” z D-G4, D-G4a („brak c”), W-G7, W-G7a;
  D-G4c: reguła wyniku R11-C, pozostałe postanowienia o σ i funkcji szumu bez zmian. D-G4b, D-G4d, D-G4e: bez zmian (c wciąż osobno
  od mierzonego źródła).
- **D-G10a (2026-11-30, decyzja autora; R11-B, R11-F, R11-H):** konteksty: NB201 i FCNet wszystkie na parę; JAHS 64 (seed 6061); NHB n_bud
  (seed 6062), bez limitu, stop przy n_bud < 4. Zastępuje n_kal w D-G10, SP2 i G1-V15.
- **D-G4g (2026-12-01, decyzja autora; R13-N):** NHB-II i II-Plus (wycinek G1-15): c **z własnych treningów** (repliki 222 i 555) tą samą regułą co D-G4f, na tej samej liście kontekstów co D, f1 i f2 osobno.
  Zastępuje c_A z D-G4d dla tych dwóch przestrzeni; D-G4d dla NB201 bez zmian. Zgodność grafu z c_A tylko opisowo.
- **D-G4h (2026-12-01, decyzja autora; R13-P):** c jest własnością źródła: każde źródło z szumem (NB201, FCNet, NHB) ma własne c z własnych replik i filtruje nim tylko swoje D. Zastępuje D-G4b i D-G4e dla FCNet (c z innego zbioru foldu) i dla
  NB201 w foldzie (c z S). Na celu T i źródle S nie powstaje żadna wartość ich bazy. JAHS: σ = 0, c = 0.
