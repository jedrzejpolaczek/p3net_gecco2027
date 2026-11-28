# Tabela par — karta (szkielet; procedura G1-6, kroki 2–5)

Status: **ZATWIERDZONA** (2026-11-25, autor projektu; razem z propozycją z §6 i dopowiedzeniem oceny w §3). Szkielet: format, liczności, skrypt listy par, reguły
i harmonogram wypełniania. **Wiersze z wartościami powstaną później** (§5). Decyzje wejściowe: `../g1/v006-g1-decisions.md`
G1-3, G1-6 (kroki 2–5), G1-9, G1-12, G1-V6, G1-V16, R2-P22, R3-N6; `../g2/v006-g2-decisions.md` G2-D5, G2-D7, G2-D8;
karty `elympus-domain-graph.md` (D-G1–D-G10), `domain-graph-lit-protocol.md`, `nashpobench2plus.md`.

## 1. Rola tabeli

Baza wiedzy KG jest **liczona** (G1-9): krawędzie = top q\* par wg D (karta `elympus-domain-graph.md` D-G3–D-G9).
Tabela par łączy pomiar z literaturą **wyłącznie do kontroli** i raportu: kodowanie „pomiar vs literatura” i kappa
(krok 5) nie zmieniają bazy, q, ramion ani hipotez (R2-P22, G1-V16).

## 2. Liczności (z definicji przestrzeni) [MÓJ RACHUNEK: C(n, 2)]

| Przestrzeń | Zmienne n | Pary | Wiersze (× 2 cele) |
|---|---|---|---|
| NB201 | 6 | 15 | 30 |
| JAHS-Bench-201 (× 3 zbiory) | 10 | 45 | 90 na zbiór |
| FCNet (× 4 zbiory) | 9 | 36 | 72 na zbiór |
| NAS-HPO-Bench-II | 8 | 28 | 56 |
| NAS-HPO-Bench-II-Plus | 12 | 66 (28 wspólnych z NHB-II, 38 z nowymi HP) | 132 |

Zmienne: `domain-graph-lit-protocol.md` §2; II-Plus: `nashpobench2plus.md` D-N1, D-N9.

## 3. Kolumny

| Kolumna | Treść | Kto, kiedy |
|---|---|---|
| przestrzeń, zbiór, para, cel | klucz wiersza; nazwy zmiennych jak w genotypie | skrypt (§4), G2 |
| D, N per źródło | siła pary i szum źródła (G1-V6, filtr B wg D-G4) | skrypt pomiaru, krok 3 (NB201 przed G6a; JAHS, FCNet po G6a; NHB po treningach G1-15) |
| krawędź w bazie per fold | tak / nie przy q\* foldu (top q\* par z D > 0) | skrypt, po selekcji (EX1) |
| definicja przestrzeni | krawędź z definicji, jeśli dotyczy (R3-N6) | skrypt (§4) |
| wpis literatury | praca, strona i cytat, typ (pomiar / reguła), reguła przełożenia R-1–R-5, stan | autor, wg protokołu |
| ocena | zgodne / sprzeczne / brak źródła (G2-D8: „zależna” z literatury przy D > N = zgodne, przy D ≤ N = sprzeczne; „niezależna” z literatury przy D ≤ N = zgodne, przy D > N = sprzeczne — to drugie dopowiedzenie [MÓJ WNIOSEK], G2-D8 mówi wprost tylko o „zależnej”) | Claude zestawia (krok 4) |
| kodowanie A, kodowanie B | „pomiar vs literatura”, autor i M. Przewoźniczek niezależnie | krok 5, między G6a i G6b |
| wynik po dyskusji | konsensus; nierozstrzygnięte = „brak źródła”, nigdy „niezależna” (G2-D5) | krok 5 |

- N wchodzi tylko do oceny kontrolnej (G2-D8), nie do żadnej decyzji ramienia (U-4 (2) po b-1).
- **Bez wycieku:** kolumny D, N i „krawędź w bazie” tylko ze źródeł; wiersze instancji docelowej nie mają wartości
  pomiaru z tej instancji (G1-T6). Oracle (G1-O10) to osobny plik, poza tabelą.

## 4. Skrypt listy par (część generowana z definicji przestrzeni)

- **Wejście:** definicje przestrzeni z `implementation/experiments/search_spaces/` (dla II-Plus: karta
  `nashpobench2plus.md` D-N1).
- **Wyjście:** lista wierszy (przestrzeń, zbiór, para, cel) w ustalonym porządku: pary (i, j), i < j, wg kolejności
  współrzędnych genotypu; cel f1 przed f2; oraz kolumna „definicja przestrzeni” (dziś jedna pozycja: II-Plus
  momentum–optymalizator = krawędź, R3-N6).
- **Bez dostępu do wartości benchmarków** (tylko definicje).

| ID | Własność |
|---|---|
| W-P1 | Liczba par = C(n, 2) dla każdej przestrzeni (§2) |
| W-P2 | Nazwy zmiennych = nazwy współrzędnych genotypu; porządek deterministyczny |
| W-P3 | Skrypt nie otwiera żadnej tablicy ani surogatu (test na braku plików danych) |
| W-P4 | Na II-Plus dokładnie jedna krawędź z definicji (momentum–optymalizator); 28 par oznaczonych „wspólna z NHB-II” |
| W-P5 | Wiersze instancji docelowej mają puste kolumny pomiaru |
| W-P6 | Ocena (kolumna „ocena”) wynika deterministycznie z D, N i stanu literatury wg G2-D8 |
| W-P7 | Kappa liczona na kodowaniach A i B przed dyskusją; wynik po dyskusji nie zmienia kappy |
| W-P8 | Stan literatury pary = stan większości prac (głosy liczone po pracach, nie po twierdzeniach); ≥ 1 praca przeciwna → flaga „źródła sprzeczne (k z n)” z listą prac (G2-D14, dodane 2026-11-26); praca ze sprzecznymi twierdzeniami głosuje stanem przeważającym wśród swoich twierdzeń, przy remisie **nie głosuje** (decyzja autora 2026-11-26, Q2-18 (b), G2-D5) |
| W-P9 | Remis głosów „zależna” vs „niezależna” → „brak źródła”, nigdy „niezależna” (G2-D14, G2-D5) |
| W-P10 | Twierdzenie oznaczone R-6 (harmonogram, zmienna zastępcza, niestandardowa parametryzacja) nie zmienia stanu pary; jest widoczne w kolumnie kontekstu (G2-D14) |
| W-P11 | Reguła stanu: pomiar zależności → „zależna (nieliniowo)” (R-1), reguła analityczna → „zależna” (R-2), pomiar albo reguła niezależności → „niezależna” (R-3, R-3 analityczna); stan bez prac tylko-LLM liczony obok i różni się tylko usunięciem tych prac (G2-D8, G2-D14) |

## 5. Harmonogram wypełniania

1. Teraz (G2): skrypt listy par i pusty plik tabeli (G3 testy W-P1–W-P7, G4 kod).
2. Po wyszukiwaniu autora (protokół): kolumny literatury.
3. Krok 3: D, N — NB201 przed G6a; JAHS, FCNet po G6a (A4); NHB po treningach G1-15.
4. Po EX1: „krawędź w bazie per fold”.
5. Między G6a i G6b: kodowanie A i B, kappa, dyskusja (R2-P22).
6. G9: publikacja tabeli z kodowaniem i kappą (G1-6 krok 13).

## 6. Pytanie do autora

**Rozstrzygnięte 2026-11-25 (zatwierdzenie karty): propozycja przyjęta** — skrypt generuje listę par i tylko krawędzie z definicji przestrzeni (R3-N6); „krawędzie wspólnego węzła” to wpis kontrolny w tabeli, nie część bazy.

**Zakres „części strukturalnej”.** Plan G2 (`v006-plan.md:31`) i raport G0 (`../g0/v006-g0-elympus-report.md` §4.2)
mówią o części strukturalnej generowanej z definicji przestrzeni, np. dla komórki NB201 krawędzie ze wspólnym węzłem
(`../g0/v006-g0-literature.md` §4: „kandydat strukturalny”). To pochodzi sprzed G1-9 („baza jest liczona”). Po G1-9
baza KG powstaje tylko z pomiaru, a z definicji przestrzeni wchodzi jedynie krawędź momentum–optymalizator (R3-N6).
**Propozycja:** skrypt generuje listę par i tylko krawędzie z definicji (R3-N6); hipoteza „krawędzie wspólnego węzła”
nie wchodzi do bazy, a w tabeli jest wpisem kontrolnym typu „reguła strukturalna” obok literatury. [MÓJ WNIOSEK]
