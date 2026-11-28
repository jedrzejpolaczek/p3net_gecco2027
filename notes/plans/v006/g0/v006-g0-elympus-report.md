# v006 G0 — eLyMPuS z grafem: jak działa dziś i co z tego wynika dla konstrukcji (2026-11-17)

Wejście do G1. Źródła: karta `notes/archive/v005/plans/v005-sources/elympus.md`, kod
`implementation/lib/src/p3net/v005/elympus.py`, `p3/engine.py`, `p3/linkage.py`, `p3/pyramid.py`, rekordy przebiegu
`c674c91e` (ramiona `v005_p3_elympus`, `v005_p3_canonical`). Bez nowego liczenia — tylko odczyt rekordów.

## 1. Krótko

1. **Zasianie grafu jest technicznie trywialne** — VIG to `dict[int, set[int]]` per cel (`ELyMPuS.vig`), wypełniany dziś
   tylko przez `RecursiveLL`. Wystarczy wypełnić go przed startem (podklasa w `p3net/v006/`, kod v005 nietknięty).
   Graf trafia wtedy automatycznie w trzy miejsca: kontekst list par, linkage piramidy (E-4) i harmonogram 1/x.
2. **Ale samo zasianie nic nie da przy b ≤ 100.** Run przy b = 50 kończy się wewnątrz pierwszego wywołania FIHC, a przy
   b = 100 — w pierwszym lub drugim. Harmonogram 1/x **zawsze weryfikuje wywołania 1 i 2** (potem 4, 7, 11, …), a
   weryfikacja = prawdziwe ewaluacje. Graf zmienia więc przy b ≤ 100 tylko linkage piramidy, a do mixing prawie nie
   dochodzi. **[ZA MOCNE — korekta 2026-11-22 (P7): zasiane krawędzie poszerzają kontekst g, więc `_find` rzadziej trafia i rzadziej uruchamia RecursiveLL także w wywołaniach weryfikowanych (`v005/elympus.py:89-97`); KG może więc oszczędzać na RLL przy b ≤ 100]** Hipoteza v006 wymaga **zmiany polityki weryfikacji** — to jest sedno projektu, nie format grafu.
3. **„Pewna” i „hipoteza” dotyczą niezależności, nie zależności.** eLyMPuS tylko dodaje krawędzie; nadmiarowa krawędź
   nie psuje poprawności (Tw. 1 działa dla nadzbioru VIG), kosztuje tylko trafienia. Brak krawędzi jest w eLyMPuS
   **zawsze hipotezą** sprawdzaną przez 1/x. Wiedza, która oszczędza budżet, to wiedza o **niezależnościach**.
4. **Znalezisko z v005 (nie ze sprawdzania v006):** P3-eLyMPuS ocenia komórki bez ścieżki wejście–wyjście —
   0.2–1.9 % ewaluacji, do 30/30 runów na NB201; kanoniczne P3: 0. Szczegóły §6.

## 2. Mechanizm dziś (kod v005)

| Element | Gdzie | Co robi | Jak graf na to wpływa |
|---|---|---|---|
| VIG | `ELyMPuS.vig` (po jednym na f1 i f2, E-2 a) | sąsiedzi zmiennej g = jej kontekst | zasiany = większy kontekst od startu |
| Lista par | `ELyMPuS.entries[g]` | wpis = rozwiązanie + wartości celu dla **wszystkich k wartości g** (Z-E1); trafienie, gdy rozwiązanie zgadza się z zapytaniem na kontekście g | pełniejszy VIG = mniej trafień, ale poprawnych |
| `partial_compare` | `_pc_gen` | trafienie bez weryfikacji → wynik z listy, 0 ewaluacji; inaczej k prawdziwych ewaluacji (cache H_t darmowy); trafienie z różną odpowiedzią → `RecursiveLL` | — |
| `RecursiveLL` | `_rll_gen` | połowienie zbioru różniących się zmiennych, krawędź g–v w obie strony | odkrywa tylko to, czego graf nie ma |
| 1/x | `OneOverX` | weryfikacja **całego wywołania FIHC**: wywołania 1, 2, 4, 7, 11…; zawsze gdy VIG pusty (reguła 1), po odkryciu (2), reset przy powtórzonym optimum (3) | zasiany VIG wyłącza tylko regułę 1; wywołania 1 i 2 i tak weryfikują |
| FIHC-eLyMPuS | `_fihc_elympus_gen` | ruch przy dominacji z wyników **obu** celów; prawdziwa ewaluacja, gdy którykolwiek cel nie ma trafienia; `CheckCircuits` | — |
| Linkage piramidy | `vig_known` + `linkage._penalty` (E-4, Z-E7) | +1 do odległości pary, której **żaden** VIG nie zna | zasiane pary od razu „znane” → klastry wzdłuż grafu |
| Mixing | `engine._mix_real` | eLyMPuS nieużywany (Z-E4) | tylko przez klastry |

**Co znaczy „zależność” w eLyMPuS.** g zależy od v (dla celu k), gdy **uporządkowanie wartości g** zmienia się ze zmianą
v (zależność niemonotoniczna, C1–C3). Interakcja addytywna albo monotoniczna (np. v skaluje wszystkie wartości g tak samo)
**nie jest** zależnością. Wiedzę trzeba więc formułować jako „czy najlepsza wartość g zależy od v”, nie „czy g i v
oddziałują”. To węższe i łatwiejsze do uzasadnienia.

## 3. Gdzie idzie budżet (rekordy `c674c91e`, mediany z 30 seedów)

Ukończone wywołania FIHC na run:

| Przestrzeń | b = 50 | b = 100 | b = 200 | b = 350 |
|---|---|---|---|---|
| JAHS C10 / CRC / FMN — kanoniczne P3 | 0 / 0 / 0 | 1 / 0 / 1 | 2 / 1 / 2 | 3 / 3 / 3 |
| JAHS C10 / CRC / FMN — P3-eLyMPuS | 0 / 0 / 0 | 0 / 0 / 0 | 1 / 1 / 1 | 2 / 2 / 2 |
| NHB — kanoniczne / eLyMPuS | 0 / 0 | 1 / 1 | 3.5 / 2 | 6 / 4 |
| FCNet (×4) — kanoniczne / eLyMPuS | 0 / 0 | 1 / 1 | 3 / 2 | 6 / 4 |
| NB201 — kanoniczne / eLyMPuS | 1 / 1 | 2 / 1 | 4 / 3 | 8 / 6 |

Rachunek dla JAHS: jedno przejście FIHC = Σ(kᵢ − 1) = 6·4 + 7 + 5 + 2 + 1 = **39 ewaluacji**; lokalne optimum wymaga
≥ 2 przejść (ostatnie potwierdza brak ruchu) → **≥ 78 ewaluacji na pierwsze FIHC**. **[BŁĘDNE — korekta `v006-g0-options.md` §4: FIHC bez poprawy kończy po 39
ewaluacjach; koszt zależy od ostatniej poprawy]** Stąd 0 ukończonych FIHC przy b = 50.
eLyMPuS płaci jeszcze za `RecursiveLL` (punkty pośrednie podziału) — dlatego ma mniej ukończonych FIHC niż kanoniczne P3
(Q7: gorszy w 33/36 komórek co do znaku δ, opisowe; istotnie — MWU, p < 0,05, bez korekty — w 3/36, przy b ≤ 100 w 0/18 [P14, 2026-11-22]).

**Wniosek dla hipotezy b ≤ 100:** zysk musi powstać **w pierwszym wywołaniu FIHC**. Z poprawnym, rzadkim grafem i bez
weryfikacji drugie (potwierdzające) przejście jest w dużej części darmowe: wpis dla g zrobiony w przejściu 1 trafia, jeśli
od tamtej pory nie zmienił się żaden sąsiad g. **[ZANIŻONE — korekta `v006-g0-options.md` §4: zmienna bez sąsiadów trafia też w kolejnych wywołaniach; sufit
do zmierzenia, T4]** Górna granica oszczędności ≈ jedno przejście (~39 ewaluacji na JAHS) na
wywołanie — przy b = 100 to różnica między „FIHC nieukończone” a „FIHC ukończone + start mixing”.

## 4. Konsekwencje dla konstrukcji — tematy na G1

### 4.1 Polityka weryfikacji (kluczowa)

| Wariant | Co | Przy b ≤ 100 |
|---|---|---|
| (a) jak v005 (1/x) | graf zasiany, weryfikacja wg 1/x | ≈ pusty graf (wywołania 1–2 weryfikowane); sam w sobie wynik: wąskim gardłem jest harmonogram, nie wiedza |
| (b) niezależności pewne | para (g, v) oznaczona „niezależna” nigdy nie jest weryfikowana; weryfikacja 1/x tylko dla par „nieznanych” | oszczędność od wywołania 1; błędna niezależność = trwale błędne odpowiedzi (siatka bezpieczeństwa: `CheckCircuits` dalej weryfikuje przy cyklu) |
| (c) niezależności jako hipoteza, harmonogram „zaufany” (→ `v007-ideas.md`, decyzja G1-2) | graf zasiany, 1/x startuje tak, jakby wywołania 1–2 już przeszły weryfikację bez odkrycia | oszczędność od wywołania 1, korekta przy 3. weryfikowanym wywołaniu |

Weryfikacja w v005 jest **per wywołanie**, nie per para — (b) wymaga weryfikacji per para (nowy mechanizm, odstępstwo od
publikacji, karta + W). Mapowanie na ustalenia 2026-11-16: „graf pewny” = (b), „graf jako hipoteza” = (a) lub (c).
Oczekiwanie autora („pewny lepszy”) jest zgodne z mechanizmem: tylko (b)/(c) mogą oszczędzać przy b ≤ 100.

### 4.2 Reprezentacja wiedzy

Proponuję **trzy stany na parę i cel**: zależna / niezależna / nieznana (do odkrywania). Zależne → krawędź w VIG od startu.
Niezależne → brak krawędzi + znacznik dla polityki weryfikacji (4.1 b). Nieznane → zachowanie eLyMPuS. Plik grafu:
tabela par z celem, stanem, uzasadnieniem i źródłem; część strukturalna generowana z definicji przestrzeni.

Uwaga do ustaleń 2026-11-16: „graf pewny” po stronie **krawędzi** nie ma sensu do testowania — krawędź nadmiarowa jest
bezpieczna, a eLyMPuS nie umie krawędzi usunąć. „Krawędź jako hipoteza” wymagałaby nowego testu usuwania krawędzi, który
kosztuje ewaluacje — sprzeczne z celem. Rekomenduję: krawędzie zawsze pewne; pewność/hipoteza tylko dla niezależności.

### 4.3 Dwa cele — gdzie naprawdę jest zysk

- Oszczędność wymaga trafienia **w obu** celach (E-2 a). Jeśli f1 ma gęsty VIG (w NAS+HPO prawie wszystko może zmieniać
  najlepszą wartość wszystkiego), kontekst f1 ≈ cały genotyp → brak trafień → brak oszczędności, niezależnie od f2.
  **Rzadkość f1 jest ryzykiem nr 1** — trzeba ją ocenić a priori w G1 (z literatury, nie z benchmarku).
- f2 jest prawie pewne i rzadkie: na JAHS f2 = liczba parametrów **liczona przez nas z komórki** (Setup) → HP nie
  wpływają na f2 (remis), krawędzie najpewniej addytywne → VIG f2 pusty, niezależności pewne (~~do potwierdzenia ze wzoru
  w kodzie, nie z tablic~~ sprawdzone 2026-11-18: dokładnie addytywne, `v006-g0-options.md` F-6). NHB / FCNet (czas treningu), NB201 (energia z HW-NAS-Bench) — tylko hipotezy.
- **Leniwa dominacja** (propozycja): ruch FIHC wymaga dominacji, więc jeśli f2 z trafienia mówi „kandydat ściśle gorszy”,
  ruch jest odrzucony **bez ewaluacji f1**. Na JAHS dotyczy to mniej więcej połowy zmian operacji na krawędziach. Wpis f2
  pochodzi z prawdziwych ewaluacji, więc nie łamie A3 („darmowe f2 dla nikogo”) — ale to zmiana logiki FIHC-eLyMPuS
  (dziś liczy oba cele zawsze) i musi mieć decyzję. Daje też naturalną ablację: wiedza tylko o f2 vs f1 + f2.

### 4.4 Linkage piramidy

Zasiany graf od razu kształtuje klastry (kara +1 dla par nieznanych, Z-E7: suma obu celów). Do decyzji (→ G1, temat „mechanizm”, 2026-11-21): czy pary
„niezależne” mają być karane jak nieznane (dziś: tak, bo nie są w VIG) i czy graf ma wpływać na linkage w ogóle (ablacja).
Efekt dopiero przy b ≥ 200 — przy b ≤ 100 mixing to 0–12 kroków na run.

### 4.5 Źródła wiedzy i wyciek

**Stan 2026-11-21:** zastąpione decyzjami `v006-g1-decisions.md` G1-9 (baza liczona na danych rozłącznych z testowymi),
G1-10 (rotacja między zbiorami), G1-15 (NHB: własny wycinek). Ochrona przed wyciekiem jako osobny punkt → G1.

- Dozwolone: definicja przestrzeni (struktura komórki NB201: krawędzie wspólnego węzła, `none` a ścieżki), sposób
  liczenia f2 w naszym kodzie, literatura HPO (LR ↔ batch, LR ↔ WD, LR ↔ aktywacja) i NAS (architektura ↔ HP).
- Niedozwolone: tablice testowanego benchmarku i rekordy v005 (to też jego tablice).
- Transfer (graf odkryty na C10 → start na CRC): C10 jest przestrzenią testową, więc graf z C10 wolno użyć tylko na
  innych zbiorach; graf z odkrycia zawiera tylko krawędzie — „niezależności” w nim to tylko brak odkrycia (słaba wiedza,
  wariant (a) lub (c), nie (b)). Run odkrywający: osobny budżet i seedy (np. b = 1000 jak E1), rozliczony w kosztach.

### 4.6 Warianty (propozycja do G1)

**Stan 2026-11-21:** zastąpione decyzjami G1-5 (dwa warianty), K-2 (świat zamknięty i pary nieznane), G1-14 (θ = ∞ = V0),
G0-6 (V0 przeliczone na kodzie v006); pełna lista ramion → G1, temat „warianty i kontrole”.

| Wariant | Graf | Weryfikacja | Pytanie |
|---|---|---|---|
| V0 pusty | — | 1/x | odniesienie; **przeliczony** (poprawka §6 zmienia kod) |
| V1 pewny | wiedza | (b) | czy wiedza ratuje b ≤ 100 |
| V2 hipoteza | wiedza | (a) lub (c) | ile kosztuje weryfikacja wiedzy |
| V3 transfer | odkryty na C10 | (a)/(c) | czy ręczna wiedza jest potrzebna |
| V4 tylko f2 (opcja) | wiedza o f2 | (b) | skąd zysk: f2 + leniwa dominacja vs f1 |

### 4.7 Miary (logowane od pierwszego runu, F8)

Na run: ewaluacje zaoszczędzone (trafienia bez weryfikacji), ewaluacje na weryfikację, na `RecursiveLL` i na
`CheckCircuits`; krawędzie odkryte (w tym sprzeczne z zasianą niezależnością = **błędy wiedzy**); trafność odpowiedzi z
list (mierzona na weryfikowanych wywołaniach); ukończone wywołania FIHC i ewaluacje do pierwszego lokalnego optimum;
liczba ewaluacji komórek niepoprawnych (asercja = 0).

## 5. Czego nie wiem / do potwierdzenia

- ~~Czy f2 na JAHS jest dokładnie addytywne w krawędziach — sprawdzić wzór w kodzie liczącym parametry (G2).~~ Sprawdzone: tak (`v006-g0-options.md` F-6).
- Czy promotor widzi weryfikację per para (4.1 b) jako zgodną z duchem eLyMPuS — pytanie do maila (G1). Stan 2026-11-21: wysłane jako pytanie b) (mail 2026-11-18); robocze stanowisko „tak”; G0 zamknięte bez odpowiedzi.
- Zysk 4.3 (leniwa dominacja) i 3 (drugie przejście) to rachunek z mechanizmu, nie pomiar (→ G1, temat „mechanizm”).

## 5a. Dwa poziomy eksploracji pomysłu (ustalenie z rozmowy 2026-11-17, kierunek zaakceptowany przez autora)

**Podział na wersje (decyzja autora 2026-11-17):** poziom 1 = v006, poziom 2 = **v007** — żeby nie dryfować i nie
dokładać do jednej wersji. W v006 pomysły poziomu 2 tylko zapisujemy (`notes/plans/v007-ideas.md`).

Mała szansa na zmianę pozycji P3 przy b ≤ 100 wynika w dużej części z tego, **jak P3 wpina eLyMPuS**, nie z samego
eLyMPuS: eLyMPuS tylko w FIHC (Z-E4), FIHC do optimum z każdego nowego rozwiązania, 1/x per wywołanie (zaprojektowane na
~10⁷ FFE), wiedza w linkage tylko jako kara +1. Stąd dwa poziomy, badane po kolei:

1. **Wierne P3-eLyMPuS + wiedza** — czysty test pomysłu promotora: mechanizm z publikacji (E-1 a), zmienia się tylko
   start (graf) i — jeśli G1 tak zdecyduje — polityka weryfikacji. Odpowiada: ile daje sama wiedza.
2. **P3 dopasowane do eLyMPuS** — nowa metoda (nasz wkład): eLyMPuS także w mixing, polityka weryfikacji pod mały budżet,
   wiedza w linkage piramidy. Odpowiada: ile daje dopasowanie optymalizatora do surogatu. Wymaga własnej karty,
   porównania z poziomem 1 i zgody promotora; pilnować dryfu (Z12 z v005) — karta jako stały wzorzec.

~~Do sprawdzenia przed G1~~ (nieaktualne 2026-11-21: poziom 2 = v007, wpis w `v007-ideas.md`): czy OLyMPuS ma tryby `limitedSurrogate_mixing` ≠ 0 (eLyMPuS w mixing) — wtedy poziom 2 może
oprzeć się na tym, co promotor już przewidział. Zastrzeżenie: nawet poziom 2 nie usuwa przewagi RS przy b = 50
(50 różnych punktów vs wspinaczka z jednego), może ją tylko zmniejszyć.

## 6. Znalezisko z v005: eLyMPuS ocenia niepoprawne komórki

`ELyMPuS._compute` (i punkty pośrednie `RecursiveLL`) ewaluuje **wszystkie** k wartości zmiennej bez `is_valid`;
`valid(cand)` sprawdza tylko kandydata ruchu. Kanoniczne P3 ocenia 0 takich komórek.

| Przestrzeń | b = 50 | b = 100 | b = 200 | b = 350 | runy dotknięte (b = 350) |
|---|---|---|---|---|---|
| NB201 | 1.5 % | 1.8 % | 1.9 % | 1.8 % | 30/30 |
| JAHS (3 zbiory) | 0.2–0.6 % | 0.4–0.6 % | 0.3–0.9 % | 0.4–0.8 % | 12–17/30 |
| NHB | 0.3 % | 0.3 % | 0.7 % | 0.6 % | 19/30 |

Skutki: (1) zdanie Setup „Cells without a path from input to output are rejected for every method” jest dla P3-eLyMPuS
nieprawdziwe; (2) Q7 lekko zaniża P3-eLyMPuS (budżet wydany na komórki spoza przestrzeni, które mogą też wejść do
wyniku); (3) brak testu W na to (W-E… nie obejmuje poprawności `_compute`). ~~Do decyzji autora~~ (rozstrzygnięte 2026-11-21, `v006-g1-decisions.md` G0-6: (i) B, (ii) A; wykonane): wpis do prerejestracji v005
§8 + zdanie w Limitations/Setup, oraz poprawka w v006 (co i tak wymusza przeliczenie V0). Kod v005 nietknięty.
