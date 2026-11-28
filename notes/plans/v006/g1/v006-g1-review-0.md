# v006 — niezależna recenzja projektu G0–G1 przed zamrożeniem (2026-11-22)

Recenzent: Claude (adwokat diabła). Zakres: plan, rejestr G1, pliki G0, g0-checks, carryover, v007-ideas, prerejestracja
v005 §2/§8, rozdziały, kod v005 (tylko odczyt), PDF-y i `refs.bib`. Raport składa się z części głównej i uzupełnienia
(punkty, których w części głównej nie sprawdzono). Plików w repozytorium nie zmieniano (poza zapisem tego raportu).
Oznaczenia: FAKT (z pliku / PDF / rachunku), OCENA (moja interpretacja), PYTANIE; NIESPRAWDZONE = brak weryfikacji w źródle.

**Sprostowanie do części głównej:** PDF Kitchenhama nie jest skanem — pypdf go nie odczytał, PyMuPDF wyciągnął tekst;
cytowane sekcje sprawdzone w §6.

**Rewizja 2026-11-22 (po drugiej opinii).** Zmienione punkty: #3, #11, #17, #23, #25, #26 (waga), #27, #28, #29, §4
(CPU mostu JAHS, rozbicie kosztu, narzut awarii mostu), §6.4. Druga rewizja tego samego dnia (po uwagach autora
propozycji napraw): #11, #14, #25, #29, §4 (selekcja θ, P4, CPU mostu). Treść sprzed rewizji nie jest zachowana w pliku; zmiany
oznaczono „[rew.]”.

## 1. Podsumowanie

Projekt nie jest gotowy do zamrożenia. Rejestr G1 jest dobrze udokumentowany, ale trzy decyzje nie mają treści
wykonalnej bez zgadywania: reguła wyboru θ\*/q\*, definicja i test „budżetu do celu”, treść wersji zepsutych — to ten
sam błąd co w v005 (karta F1). Mechanizm z kodu v005 przewiduje, że przy b ≤ 100 większość ramion da wynik zerowy;
jedyną realną dźwignią jest NKG-zamknięty, a jego uzasadnienie (gwarancja per zmienna) przy tablicach z pełnym grafem
G_NM w praktyce nie obowiązuje, więc wynik zależy od roboczego stanowiska c).

**Trzy największe ryzyka (część główna):**
1. **Wyciek przez zagnieżdżenie rotacji.** Wybór θ uruchamia P3-eLyMPuS na zbiorach źródłowych, a baza dla tych runów
   musi powstać bez zbioru docelowego — nigdzie tego nie zapisano.
2. **Mało miejsca na hipotezę przy nieproporcjonalnej złożoności.** 9 ramion, 2 progi, siatka q i 4 schematy źródeł,
   a NKG-1/x ≈ KG da się przewidzieć z L1–L3.
3. **Koszt skupia się na GPU** (wycinek G1-15, liniowy w nieskalibrowanym n). Koszt CPU ramion G plan zawyża ok. 4–9×,
   a da się go zmniejszyć jeszcze 4×.

**Po uzupełnieniu najważniejsze jest ryzyko z #27:** różnice rzędu obserwowanego w v005 (|δ| ≤ 0,21) są przy 30
seedach niewykrywalne w pojedynczej komórce, a test na 5 rodzinach przestrzeni jest przy α = 0,05 niewykonalny.
Hipoteza potwierdzająca musi być warunkowa na 10 instancjach (test warstwowy na poziomie runów). [rew.] #26 (brak
istotnej straty eLyMPuS w v005, 0/18 komórek przy b ≤ 100) jest krytyczne tylko wtedy, gdy artykuł zachowa
sformułowanie „ratuje” względem kanonicznego P3.

## 2. Znaleziska

| # | Wym. | Waga | Typ | Opis | Dowód | Rekomendacja |
|---|---|---|---|---|---|---|
| 1 | A/B | **krytyczne** | FAKT | Brak reguły wyboru θ\*. K2 łączy dwa kryteria („oszczędność **i** jakość”) bez reguły łączenia. Nie wiadomo, czy θ\* wybiera się per przestrzeń, per budżet czy globalnie, ani jak rozstrzygać remisy. | `v006-g1-decisions.md:48` (G1-14), `:94` (O1) | Jedna miara skalarna (np. mediana budżetu do celu na seedach dev, uśredniona po budżetach), poziom per przestrzeń, reguła remisu. Zapisać w G1. |
| 2 | B | **krytyczne** | FAKT + rachunek | Zagnieżdżenie rotacji. P3 (G1-14) wybiera θ, uruchamiając KG na zbiorach źródłowych, a baza dla takiego runu pochodzi z „pozostałych zbiorów”. Bez zagnieżdżenia obejmuje to zbiór docelowy (np. cel protein → run na naval z bazą z {parkinsons, slice, **protein**}) — wyciek do θ. Przy zagnieżdżeniu baza w selekcji ma inny skład niż przy teście (JAHS: 1 źródło zamiast 2). | `:44` (G1-10), `:48` P3 | Zapisać rotację zagnieżdżoną jawnie, z liczbą kombinacji: JAHS 3×2, FCNet 4×3, NB201 2 → 20 konfiguracji instancji. Własność W na pochodzenie bazy w runach selekcji. |
| 3 | B | **krytyczne** | FAKT | Główna miara (budżet do celu) nie ma definicji ani testu. W v005 była opisowa, a cel = X % „best median final quality in the cell”, więc zależy od zbioru ramion (oracle przesuwa cel). Brak reguły dla runów, które celu nie osiągną (cenzurowanie, częste przy b = 50 — zob. #28), i brak testu. | `v005-preregistration.md:83-84`, `v006-g1-decisions.md:84` (T7) | [rew.] Cel = **mediana kanonicznego P3 v005 przy b = 50** w komórce (`c674c91e`; na NHB-II-Plus z N-5) — stały, niezależny od ramion v006, bez X i reguły ilorazowej, tak samo dla HV i IGD+. Miara główna = ewaluacje do celu, **horyzont 100**, brak celu = 101. Odsetek runów z celem przy b = 50 i 100 opisowo (ta sama informacja co cenzura). Horyzont 350 eksploracyjnie. Przewidywana cenzura — #28. Cel z b = 350 odrzucony: mierzy głównie obszar b > 100. |
| 4 | A | ważne | FAKT | Wersje zepsute („słaby / zły / losowy”) bez treści: brak odsetka odwróceń, gęstości, wyboru par i seeda zepsucia. | `:42` (G1-8), `:80` (T3) | Np. losowy = ta sama gęstość; zły = X ∈ {10, 30, 50} % odwróconych stanów; seed zepsucia ≠ seed runu. |
| 5 | A/C | ważne | FAKT | Kierunek D nieokreślony. D(g←v) jest skierowane (`nhb_dep.py:37-64`), a VIG w kodzie symetryczny (RLL dodaje krawędź w obie strony). Nie wiadomo, czy krawędź powstaje z max, średniej czy z D(g←v) dla kontekstu g. | `elympus.py:126-128`, G1-7 `:41` | Decyzja w G1. |
| 6 | A | ważne | FAKT | q = 100 % „= θ = 0, pełny graf” przeczy regule „krawędź, gdy D > θ”: pary z D = 0 nie są krawędziami. Na JAHS f2 to **wszystkie 45 par** (f2 dokładnie addytywne, F-6, więc D_rank = 0), na FCNet f2 8 par. Brakuje reguły remisów w top q %. | `:94`, `:41`; `v006-g0-options.md:69-72`; L6 `domain-knowledge.md:536` | Zdefiniować ranking z remisami; q odnosić tylko do par z D > 0 albo zmienić definicję końca siatki. |
| 7 | A | ważne | FAKT | Sprzeczność w regule dla NKG-zamkniętego: G1-O7 „NKG: niezależna, gdy max D słabe”, G1-O9 (i) „G = KG przy θ\* (średnia D), reszta niezależna”. To różne grafy. | `:100` vs `:107` | Ograniczyć G1-O7 do NKG-1/x. |
| 8 | C | ważne | FAKT | Wartość niepoprawna = „brak” (G1-O3), a weryfikacja v005 porównuje porządek **względem f[0]**. W JAHS i NB201 indeks 0 to `none`, czyli dokładnie wartość unieważniająca komórkę; `_ordering` jest wtedy nieokreślone. | `elympus.py:86-87`, `nas_genotype.py:29-30`, `:96` | Reguła porządku na wartościach poprawnych (pełny porządek par = pytanie d) jako decyzja. Dziś stanowisko „tak” w sprawie d) jest tylko w plikach G0, nie w rejestrze. |
| 9 | C | ważne | FAKT | Reguła (1) OneOverX („weryfikuj, gdy VIG pusty”, liczona dla obu VIG) wymusi weryfikację w NKG-zamkniętym, gdy graf przy θ\* jest pusty, choć świat zamknięty mówi „wszystko niezależne”. Brak priorytetu reguł. | `elympus.py:149-160, 175-176` | Decyzja: w NKG reguła per zmienna ma pierwszeństwo przed regułą (1). |
| 10 | A/C | ważne | FAKT | Nie wiadomo, co się dzieje, gdy RLL albo CheckCircuits odkryje krawędź sprzeczną z zadeklarowaną niezależnością (NKG-1/x, NKG-zamknięty): czy stan zmienia się na „zależna”, czy działa reguła (2) 1/x. | report G0 §4.7 (mierzy „błędy wiedzy”), brak decyzji | Decyzja + W. |
| 11 | C | ważne | OCENA (z kodu) + FAKT [rew.] | Kanonizacja momentum „w adapterze” (G1-O14) nie chroni budżetu: genotypy różniące się tylko nieaktywnym momentum to różne klucze cache, więc mixing, inicjalizacja i baseline'y N-5 płacą za duplikaty. [rew.] Metody **nie** generują genotypów przez API przestrzeni: `SearchSpace` ma tylko `with_values`, `sample_uniform`, `contains` (`problem/genotype.py:53-87`), a `Genotype(values=…)` jest tworzony bezpośrednio w 13 plikach. Runner liczy każdą propozycję bez deduplikacji (`harness/runner.py:65-77`); cała deduplikacja i budżet v005 idą przez `EvalCache` (`v005/common.py:69-88`) i `Budget.charge` (l.103-110), 11 instancji w `v005/`. | `stepper.py:92-95`, `:122`, plan `:113`; kod jw. | [rew.] Kanonizacja w **kluczu `EvalCache`/`Budget.charge`**, nie przy generowaniu — wymaga wstrzyknięcia klasy w 11 konstruktorach (zmiana v005 albo podklasy w v006). Decyzja bloku N-1/N-2, nie toru G. [rew.] **(b′) łamie Z-7** („Kod v005 … nietknięty — warunek ważności baseline'ów z `c674c91e`”, `v006-plan.md:29`) i N-5 („kod `c674c91e` bez zmian (adapter benchmarku jako jedyny nowy kod)”, `:113`), więc jest wykonalna tylko po zmianie Z-7 przez autora. Bez tej zmiany zostają: raport duplikatów (`duplicates.csv`, jak v005) albo scalenie optymalizatora i momentum w jedną zmienną (zmienia definicję benchmarku dla wszystkich N-5). Wybór = decyzja autora. |
| 12 | B | ważne | FAKT | Seedy 62–91 przestały być „nieużyte do projektu”: projekt v006 oparto na rekordach P3-eLyMPuS i kanonicznego P3 na tych seedach (liczby FIHC, niepoprawne komórki). Zdanie z Limitations stanie się dla v006 fałszywe. Testy są niesparowane (MWU), więc świeże seedy są możliwe. | `v005-preregistration.md:32-33`, `chapters/limitations/main.tex:21-22`, report G0 §3, §6 | Ramiona v006 na nowych seedach (np. 122–151) albo jawne odstępstwo. |
| 13 | B | ważne | FAKT | Wyciek na poziomie projektu. L1–L6 mierzono na tablicach testowych (FCNet ×4, NHB, NB201 cifar10-valid), L5 wprost na NHB; na tej podstawie zmieniono G1-7, ustalono regułę D ≤ N (O9) i transfer q NB201 → NHB (O11). FCNet przestaje być „spaces outside the design loop”. | `domain-knowledge.md:448-544`, `limitations/main.tex:22-23`, `:109` | Opisać w prerejestracji jako ograniczenie projektu; zdanie o FCNet usunąć z tekstu v006. |
| 14 | C/D | ważne | FAKT (rachunek) | Runy przy b = 50/100/200 to dokładne prefiksy runu przy b = 350: sprawdzone **1 620/1 620** par (P3-eLyMPuS i kanoniczne, `c674c91e`; po 540 dla b = 50, 100 i 200, żadnej niezgodnej) [rew.; pierwotnie sprawdzono tylko b = 50]. Siatka 4 budżetów jest dla ramion P3 redundantna. | rachunek na `results/runs/c674c91e/raw` | Liczyć tylko b = 350 i obcinać (4× mniej runów, ~2× mniej ewaluacji); budżet do celu z jednej trajektorii; test W na niezależność od budżetu. |
| 15 | D | ważne | OCENA (z kodu i L1–L3) | NKG-1/x ≈ KG dla f1. Zmienna jest pomijana tylko, gdy **każda** jej para ma D > θ\* albo max D ≤ N, a L1–L3 pokazują bardzo mało par ≤ N (NHB f1 4/56, FCNet 1–5/72, NB201 0–1/30). Na JAHS N = 0, więc wymagane D = 0, czego dla f1 nikt nie zmierzył. Różnica NKG-1/x vs KG prawie wyłącznie przez f2 na JAHS. | `:107`; `domain-knowledge.md:450-486` | Przewidywanie wpisać do prerejestracji albo zastąpić ramię kontrolą z #16. |
| 16 | B | ważne | OCENA | Brak czystej kontroli „brak weryfikacji bez wiedzy” (świat zamknięty z pustym grafem = LyMPuS z pustym G). Graf losowy (G1-8) mierzy treść przy stałej gęstości, ale nie mówi, ile daje samo wyłączenie weryfikacji. | `:80` | Dodać ramię albo uzasadnić brak. |
| 17 | A/B | ważne | FAKT (kod + rachunek) [rew.] | Lazy dominance we wszystkich wariantach, łącznie z V0, zmienia logikę FIHC-eLyMPuS; V0 nie jest eLyMPuS z publikacji. [rew.] Reguła G1-T1 („gdy pamięć f2 mówi »ściśle gorszy«”) jest niejednoznaczna. Jeśli pomija f1 także po prawdziwej ewaluacji f2, pominięte pytanie nie kosztuje ewaluacji (genotypy w cache, `stepper.py:84-90`), ale nie powstaje wpis f1 (`elympus.py:97`), nie ma porównania porządku i RLL dla f1 (l.94-96) — zmienia się odkrywanie, harmonogram (l.152-153) i `vig_known`; trajektoria się zmienia (wcześniejsze „efekt ≈ 0” było błędne). Przy regule „f1 pomijane tylko, gdy odpowiedź o f2 jest z pamięci” wywołania weryfikowane działają jak v005 (zbiór ocenionych genotypów w kroku ten sam; różni się tylko kolejność, wynik może się zmienić tylko przy cięciu budżetu w środku kroku). Rekordy v005 P3-eLyMPuS (`fihc_end`, 270 runów): b = 50 → 0: 209, 1: 61; b = 100 → 0: 81, 1: 180, 2: 9; harmonogram weryfikuje wywołania 1, 2, 4, 7… (l.149-160), więc wywołanie 3 (możliwie nieweryfikowane) rozpoczyna przy b ≤ 100 najwyżej 3,3 % runów → efekt w V0 i KG ≈ 0; w NKG nie. | plan `:50-53`, report `:96-99`, `:78` (T1); kod jw. | [rew.] Doprecyzować T1: f1 pomijane tylko przy nieweryfikowanej odpowiedzi o f2. Własność W: w wywołaniu weryfikowanym zbiór ocenionych genotypów = wariant bez leniwej dominacji. Ramię V0-wierne zbędne, jeśli hipoteza dotyczy b ≤ 100 i obowiązuje ta reguła; wyniki V0 przy b = 200/350 opisywać jako „eLyMPuS + leniwa dominacja”. Rekordy `c674c91e` nie zastąpią V0-wiernego (brak poprawki G0-6, inne seedy). |
| 18 | B | ważne | FAKT | Źródło przypisane w G1-13 nie mówi tego, co mu przypisano: Klein, Hutter §4.3 mówią o **tej samej najlepszej konfiguracji między zbiorami** („0.0005 … can be used for all datasets”, s. 5–6), nie o zależności między zmiennymi. Rejestr G0 sam to zaznacza. | PDF Klein–Hutter s. 5–6; `domain-knowledge.md:118-120` vs `:47` | Usunąć z „reguł ogólnych zależności”. |
| 19 | B/C | ważne | FAKT | NHB-II-Plus. Pary wspólne zmierzone w wycinku G1-15 przy stałym SGD-Nesterov 0,9 i WD 5e-4 (protokół NHB-II, PDF s. 6) obowiązują tylko w jednym kontekście nowych HP (np. nie przy Adamie). f2 na NHB-II-Plus to czas inferencji z tablicy per architektura („inference time is independent of the training hyperparameters”, s. 5) albo czas treningu z XGBoost (s. 6); wycinek mierzy czas treningu na 4090 — być może inną wielkość niż f2. | `:120-121`, `:79` (T2); PDF NHB-II-Plus s. 4–6 | Do Limitations. f2 dla NHB-II-Plus rozstrzygnąć w N-2 **przed** G2. |
| 20 | C | ważne | FAKT | Wybór θ na NB201 wymaga optymalizatora na NB201 cifar100 / ImageNet16-120 z energią HW-NAS-Bench per zbiór. Takich adapterów nie ma w planie. | `:99`, plan N/G4 | Dopisać do G4 (+W). |
| 21 | B/C | ważne | FAKT | Kalibracja n (G1-O5) na tablicach NB201 po 200 epokach obejmuje tylko pary krawędź–krawędź; wycinek ma 12 epok i pary z LR / batch. n zależy od q, a q wybiera się po zbudowaniu bazy — zależność kołowa. | `:98` | Kalibracja dla całej siatki q; zastrzeżenie: brak par HP w kalibracji. |
| 22 | A | drobne | FAKT | Plan mówi „żadnego liczenia przed G6”, a decyzje przewidują pomiary w G3 (kalibracja n, JAHS, L5, zgodność struktury NB201 po 200 epokach). | plan `:35` vs `:61, :98, :99` | Wyjątek „tanie pomiary CPU na danych nietestowych” wpisać do planu. |
| 23 | A | drobne | FAKT | Procedura 13 kroków (G1-6, „cała, bez okrajania”) nie ma rozpisanych kroków. Kappa z dwiema osobami nie ma przedmiotu kodowania (baza jest liczona, G1-9) i zależy od czasu promotora. Kitchenham §6.2.3/§6.4.3 dopuszcza dla doktoranta tańszy wariant (promotor na losowej próbce albo test–retest), ale **nie podaje rozmiaru próbki** (brak źródła). [rew.] Symulacja (4 000 powtórzeń, 3 kategorie, κ = 0,6, marginesy 0,2/0,1/0,7): 95 % przedział κ̂ dla n = 20: [0,15; 0,91]; 40: [0,32; 0,84]; 60: [0,37; 0,78]; 100: [0,42; 0,75] (marginesy 0,4/0,2/0,4: n = 60 → [0,42; 0,76]). Przy ~190 parach (moja suma par wszystkich przestrzeni) 20 % = 38 — za mało. | `:40, :46`; Kitchenham s. 20, 33; rachunek | Rozpisać albo ograniczyć. [rew.] Przy próbce: **≥ 60 par** (≈ 1/3 tabeli), warstwowanej z nadreprezentacją par ze źródłem (skośne marginesy poszerzają przedział). Rozmiar = nasz rachunek, brak źródła. Zmiana treści maila do promotora = decyzja autora. |
| 24 | C | drobne | OCENA (kod) | Raport G0 twierdzi, że przy b ≤ 100 graf zmienia „tylko linkage piramidy”. Zasiane krawędzie zmniejszają też liczbę RecursiveLL w wywołaniach weryfikowanych (przy szerszym kontekście wpis rzadziej pasuje i rzadziej zachodzi sprzeczność). | `elympus.py:89-97`, report `:12-15` | Poprawić opis oczekiwań dla KG. |
| 25 | B | drobne | OCENA | D_rank („którekolwiek z k(k−1)/2 porównań”) rośnie z liczbą wartości k, więc top q % faworyzuje LR (8) i batch (6) niezależnie od siły pary. | `nhb_dep.py:50-64` | Normalizacja (średnia po parach wartości g zamiast `any`). [rew.] N liczone z **tą samą** normalizacją (`n_rank` używa dziś `.any(-1)`, `fcnet_dep.py:78`, `nb201_dep.py:65`) — zob. #29. [rew.] L1–L3 **nie** trzeba przeliczać przed decyzjami: G1-O9 opiera się na regule odczytu, nie na liczbach L1–L3 (`v006-g1-decisions.md:107`), a G1-O11 na L5 (`:109`); przeliczenie i tak korzystałoby z tablic testowych (#13). Liczby powstaną z bazy w G3. |
| 26 | D | **ważne** [rew.; krytyczne, jeśli artykuł zachowa „ratuje” względem kanonicznego P3] | FAKT (rachunek) | „Gorszy w 33/36 komórek” (plan l.11, F-3) to sam znak różnicy. MWU bez korekty: p < 0,05 w **3/36** komórek, **0/18 przy b ≤ 100**; przy b ≤ 100 \|δ\| ≤ 0,21. | rachunek na `results/runs/c674c91e/analysis/per_run.csv`, `q7_elympus.csv` | Przepisać przesłankę v006: przy b ≤ 100 nie ma istotnej straty do odrobienia, „naprawianie eLyMPuS” nie jest wykazanym problemem. [rew.] Jeśli pytanie v006 to KG vs V0, strata z v005 nie jest potrzebna i wystarczy przepisać plan:9-11 („ratuje … gdzie był gorszy od kanonicznego P3”) — stąd waga „ważne”. |
| 27 | B/D | **krytyczne** | rachunek | Moc testu: 30 seedów na grupę, α = 0,05 dwustronnie, moc 0,8 → d ≈ 0,73, czyli δ ≈ 2Φ(0,73/√2) − 1 ≈ **0,39**; Holm w komórce podnosi próg. Różnica z v005 (≤ 0,21) jest ok. 2× mniejsza, a ramiona v006 różniące się tylko pomijaniem weryfikacji dadzą zapewne różnice tego rzędu. | rachunek | [rew.] Wilcoxon na medianach komórek **odrzucony**: 7 z 10 przestrzeni to dwie rodziny (JAHS ×3, FCNet ×4) — pseudoreplikacja. Na 5 rodzinach najmniejsze dokładne p Wilcoxona = 2/2⁵ = 0,0625 (moc 0 przy α = 0,05); model mieszany z losowym nachyleniem rodziny ma df ≈ 4 (t_kryt 2,776 / 3,495 przy α = 0,05 / 0,025) i moc 0,8 wymaga średniego efektu ≥ 1,7–2,05 × SD efektu między rodzinami. **Rekomendacja:** test warstwowy po komórkach na poziomie runów (np. suma statystyk MWU / δ ważona po komórkach), wniosek warunkowy na tych 10 instancjach; spójność między 5 rodzinami opisowo. Moc (SE δ przy H0 = √((n₁+n₂+1)/(3n₁n₂)), 10 komórek, α = 0,025): δ = 0,10 → 0,45 (30 seedów) / 0,77 (60); δ = 0,15 → 0,82 / 0,99. 60 seedów na ramiona v006. |
| 28 | B | ważne | FAKT (rachunek) | Cenzurowanie budżetu do celu: przy celu z prerejestracji v005 (90 % najlepszej mediany w komórce) cel osiąga tylko **33–38 % runów** obu wariantów P3 przy b = 50/100; przy 99 % — 15–18 %. Główna miara v006 jest w ~2/3 runów wartością cenzurowaną. | `analysis/cost_to_target.csv` | Wzmacnia #3: reguła cenzurowania i test jako decyzja G1. [rew.] Odsetek runów P3-eLyMPuS v005 **bez celu** dla celów niezależnych od ramion (`per_run.csv`, odczyt przez prefiksy #14; średnio po 9 przestrzeniach, horyzont 50 / 100 / 350): T1 = 95 % kanonicznego P3 @350 (reguła ilorazowa dla IGD+): 74 / 69 / 40 % — skrajnie nierówno (FCNet/NB201/NHB 87–100 % przy 100, JAHS 7–30 %, bo HV z granicami przestrzeni jest ściśnięte); **T2 = kanoniczne P3 @50: 55 / 31 / 0 %** (per przestrzeń przy 100: 20–43 %); T3 = kanoniczne @100: 78 / 60 / 7 %; T4 = random search @100: 69 / 48 / 8 %. Wybór T2 → #3. Szacunek dotyczy P3-eLyMPuS v005, nie V0 v006. |
| 29 | B | ważne | FAKT (kod) + OCENA | Szum N zawyżony względem tablicy, na której liczy się D. FCNet: D na średniej z 4 seedów (`substrates/fcnet.py:28`), N na połówkach po 2 seedy (`fcnet_dep.py:107-108`) — wariancja szumu w połówce 2× większa. NB201: D na średniej z zapisanych seedów, N z pojedynczych seedów (`nb201_dep.py:96-97`). Reguła „niezależna, gdy max D ≤ N” (G1-O9) uzna za niezależne więcej par, niż wynika z szumu tablicy — sprzyja oszczędności NKG-1/x kosztem błędów wiedzy. | kod skryptów i adapterów | [rew.] **Jeden poziom: pojedyncza replika** dla D (ranking q i reguła O9) i dla N — FCNet: D na połówce A (seedy 0,1), N = A vs B (2,3); NB201 cifar100/IN16: D na seedzie a, N = a vs b w kontekstach z 2 seedami; wycinek NHB (s = 2): seed 1 / seed 1 vs 2; JAHS deterministyczny, N = 0. Bootstrap na poziomie średniej odrzucony: na wycinku NHB z s = 2 niewykonalny. Znane obciążenie zapisać: D zawiera szum jednej repliki, podobny dla wszystkich par. Definicja obowiązuje dla bazy liczonej w G3; L1–L3 nie są przeliczane (zob. #25). Prognoza #15 (oparta na liczbach L1–L3) do sprawdzenia na bazie w G3. Koszt obliczeń D jest pomijalny: D_rank dla 72 par na tablicy 62 208 komórek = 0,1 s (dane syntetyczne). |
| 30 | B | drobne | FAKT | W L5 odniesienie „noise only” (seed 222 vs średnia z 3 seedów) nie jest niezależne — 222 wchodzi do średniej (`nb201_to_nhb.py:37-38, 76`). Pearson 0,993 zawyża zgodność, a kontrast „źródło 0,65–0,70 vs szum 0,993” jest przesadzony na niekorzyść transferu. | kod | Porównywać 555 z 888 (rozłączne seedy). |
| 31 | B/C | ważne | OCENA | Trafność odpowiedzi z list ma być mierzona „na weryfikowanych wywołaniach” (report §4.7:135). W NKG-zamkniętym weryfikacji nie ma, w NKG-1/x niezależne pary nie są weryfikowane — błędne odpowiedzi tam, gdzie mają znaczenie, nie zostaną zmierzone. Na tablicach odpowiedź można sprawdzić poza budżetem, bez wpływu na licznik i cache. | report §4.7 | Pomiar „cieniowy” każdej odpowiedzi bez weryfikacji, poza budżetem, z własnością W „nie zmienia trajektorii”. |
| 32 | C | drobne | FAKT | Lekcje z karty audytu v005 (F1–F10; wspólna przyczyna: niejednoznaczności rozstrzygał implementujący) plan przenosi jako Z-1…Z-4 (`v006-plan.md:23-26`) — pokrycie pełne. #1, #4–#10 to dokładnie ten typ ryzyka; Z-1 działa jednak dopiero przy kartach G2, a luki są już w G1. | `v005-audit-cards.md:44-48` | Luki zamknąć w G1, nie w G2. |
| 33 | B | drobne | FAKT | „Efekt dopiero przy b ≥ 200” przypisany Sadowskiemu i in. to nasze przełożenie z „small population sizes” — w tekście nie ma liczby budżetu. Tabela literatury podaje Baluję jako „abstrakty”, a §7 jako pełny tekst. | `v006-g0-literature.md:31, 160, 193`; PDF Sadowski s. 6–7 | Oznaczyć jako MÓJ WNIOSEK; ujednolicić opis Baluji. |

**Zależność od pytań a–d.** G1-O9 jest oznaczone jako zależne od c), G1-7 (3) też. **Nieoznaczone:**
- G1-1 i G1-T3 (oba NKG) zależą od a) i b);
- reguła porządku z G1-O3 i miara D_rank zależą od d);
- G0-A1 (problem „middle”) dotyczy zachowania leniwej dominacji.

## 3. Sprzeczności między dokumentami

1. Plan `:46` — 9 przestrzeni, 1 080 runów na ramię, „3–4 warianty ≤ 1 dzień”; G1-T4 `:81` — 10 przestrzeni, 1 200
   runów; G1-T3 `:80` — 9 ramion, 18–45 h.
2. G1-14 `:48` — ~0,6 h na ramię (2 034 s CPU na 1 080 runów; suma `wall_seconds` z rekordów to potwierdza); plan G7
   `:46` i T3 `:80` — 2–5 h na ramię.
3. G1-14 `:48` — siatka „8 × 9 przestrzeni”; G1-T4 ma 10 przestrzeni, O11/O13 mówią, że NHB i NHB-II-Plus nie mają
   własnej siatki, a selekcja odbywa się na zbiorach źródłowych.
4. G1-13 `:47` („nigdy graf pełny”) vs G1-14 i O1 `:94` (koniec siatki q = 100 %).
5. G1-O1 `:94` (q = 100 % = pełny graf) vs G1-7 `:41` (D > θ); przy D = 0 nie jest to graf pełny.
6. G1-O7 `:100` vs G1-O9 (i) `:107`: reguła dla NKG-zamkniętego.
7. G1-13 `:47` (zależności specyficzne odkrywa eLyMPuS w runie) vs NKG-zamknięty `:80` (bez weryfikacji, więc nie
   odkrywa).
8. Plan `:50-53` i report §5a (poziom 1 = wierny mechanizm) vs G1-T1 (b) `:78` (lazy dominance także w V0).
9. G1-15 `:49` (~6 200 treningów) vs O5 `:98` (417 na kontekst i seed) i O12 `:120` (n = 8 → 6 672).
10. Plan `:55-56` (ryzyko „jeśli zasianie wymaga zmiany kodu, puste przeliczyć”) vs G0-6 (ii) `:63` (V0 przeliczane
    zawsze) — zapis w planie nieaktualny.
11. Plan `:35` („żadnego liczenia przed G6”) vs pomiary w G3 (`:61, :98, :99`).
12. `v005-preregistration.md:32` i `limitations/main.tex:21-23` (seedy 62–91 nieużyte, FCNet poza pętlą projektu) vs
    projekt v006 oparty na tych rekordach i tablicach (report §3, §6, L1–L6).
13. `domain-knowledge.md:118-120` (R1-e: „porównanie między zbiorami, nie między zmiennymi”) vs G1-13 `:47` (to samo
    źródło jako reguła ogólna zależności).
14. `chapters/setup/main.tex:16` (uzasadnienie, czemu NHB-II, a nie II-Plus) vs G1-T4 (II-Plus wchodzi); carryover C.2 to
    przewiduje, zdanie czeka na zmianę.
15. Plan l.11 i options F-3 („gorszy w 33/36”) vs testy na tych samych rekordach (3/36 istotnych, 0/18 przy b ≤ 100;
    #26).
16. `v006-g0-literature.md:31` (Baluja: „abstrakty”) vs §7 (pełny tekst przeczytany).

## 4. Przeliczony koszt obliczeń

| Pozycja | Założenia | Wynik |
|---|---|---|
| Ramiona G (9 × 10 × 4 × 30 = 10 800 runów) | per ramię jak P3-eLyMPuS v005: 0,52–0,57 worker-h na 1 080 runów (`analysis/costs.csv` / suma `wall_seconds`); ×10/9 przestrzeni | **≈ 5–6 worker-h, < 1–2 h zegara przy 6 workerach** (+NHB-II-Plus: NIESPRAWDZONE). Z prefiksem b = 350 (#14): 2 700 runów, ~½ ewaluacji |
| [rew.] Rozbicie ramienia, b = 350, 9 przestrzeni × 30 seedów | `wall_seconds` **obejmuje** ładowanie surogatu i zapytania do mostu (np. `fashion`: wall 52,9 s ≥ benchmark 50,9 s ≥ surrogate_load 41,3 s) | JAHS-C10 0,081 h; JAHS-CRC 0,137 h (w tym ładowanie 0,047); JAHS-FMN 0,128 h (ładowanie 0,036); NB201 0,020 h; NHB 0,003 h; FCNet ×4 ≈ 0,006 h; **razem 0,371 h** (logi workerów: 0,398 h). 9 ramion: **3,3–3,6 worker-h** |
| [rew.] CPU mostu JAHS (poza `wall`, na innych rdzeniach) | mediana CPU mostu na run (rekordy P3-eLyMPuS, b = 350): C10 17,0 s, CRC 56,2 s, FMN 56,3 s; seedy 62–63 na C10 mają po ~7 070 s (najpewniej licznik skumulowany — wcześniejsze „~5,9 h na ramię” to ten artefakt) [rew.; wcześniej przyjęto 17 s także dla CRC/FMN] | 30 × (17 + 56,2 + 56,3) ≈ 3 885 s ≈ **1,08 h CPU** na ramię; most CRC/FMN zajmuje ok. 3,5 rdzenia przy wall ok. 16 s |
| [rew.] Ładowanie mostu (narzut powtarzalny) | ładowanie w 6/30 runów CRC/FMN = raz na worker i zbiór (6 workerów), 20–45 s; jeden trwały most na punkty run_grid (`run_experiment.py:363-367`) | ≤ 0,2 h na ramię, jeśli most ładowany od nowa dla każdego ramienia |
| [rew.] **Awarie mostu JAHS** | `logs/worker-*.log` w `c674c91e`: 9 000 linii FAIL, wszystkie JAHS („shared jahs-bench bridge closed the connection”); ramię P3-eLyMPuS: 360 FAIL (120 runów JAHS-C10 × 3 próby, ponownie 2026-11-11), mediana odstępu prób 32 s | ≈ **3,2 worker-h** straty w tym ramieniu (8× użyteczne obliczenia). Przy podobnej awarii w każdym ramieniu: ≈ 3,5 + 9 × 3,2 ≈ **32 worker-h** — rząd szacunku autora (20–50 h). Rekomendacja: przed etapem sprawdzić, czy most odpowiada; zatrzymać etap po pierwszej awarii mostu zamiast 3 prób na run |
| Selekcja θ (zagnieżdżona) | 20 konfiguracji instancji × 8 q × 30 seedów dev × 1 budżet (prefiks). [rew.] Czas runu przy b = 350: JAHS średnio (9,74 + 16,43 + 15,37) / 3 = 13,85 s; FCNet 0,17 s; NB201 2,4 s (czas zastępczy z cifar10-valid — adaptery cifar100/IN16 nie istnieją, NIESPRAWDZONE) | 4 800 runów: JAHS 1 440 × 13,85 s = 5,54 h + FCNet 2 880 × 0,17 s = 0,14 h + NB201 480 × 2,4 s = 0,32 h ≈ **6,0 worker-h** [rew.; wcześniej 1–3 h — pominięto koszt JAHS] |
| Krzywe P4 na celach | 8 q × 10 × 30 (b = 350) | 2 400 runów: 8 × 0,371 h (9 przestrzeni) ≈ **3,0 worker-h** + 10. przestrzeń (NIESPRAWDZONE) [rew.; wcześniej 1–2 h] |
| Q-3 (P3Net-gate) | 1,81 worker-h na 1 080 runów (`analysis/costs.csv`) | 1 200 runów ≈ **2 worker-h** |
| Pomiar bazy JAHS | 0,027 s na pojedyncze zapytanie przez bridge (benchmark_seconds − surrogate_load, rekordy P3-eLyMPuS b = 350, wszystkie 3 zbiory); przestrzeń 5⁶·8·6·3·2 = 4 500 000 na zbiór (`search_spaces/nas_genotype.py:29-43`) | pełna tablica ~34 h na zbiór, **~100 h na 3 zbiory** jednowątkowo bez wsadów; kontekst (713 zapytań) ~19 s. Szybkość wsadowa NIESPRAWDZONA; liczba kontekstów JAHS **niezdecydowana** |
| **GPU G1-15** | 417 × n × s; n = 8, s = 2 → 6 672 treningów; 73–169 s na trening na 4090 (wartość wynikająca z rachunku O12, NIESPRAWDZONA) | **135–313 GPU-h**; n = 16 → 270–630; s = 3 → ×1,5; cena NIESPRAWDZONA |
| N-5 (NHB-II-Plus) | wg planu | 1–3 dni; koszt MLP i GP NIESPRAWDZONY (brak danych w repo) |

Największy wpływ: **n** (liniowo), czas treningu na 4090, liczba seedów źródła, koszt zapytań NHB-II-Plus z ramionami
GP, liczenie 4 budżetów osobno. Ryzyko przekroczenia leży w GPU i N-5; [rew.] w ramionach G — nie w obliczeniach,
lecz w awariach mostu JAHS. Więcej seedów (#27) jest
tanie: ramiona G skalują się liniowo w worker-h z poziomu kilku godzin.

## 5. Pięć zarzutów recenzenta GECCO

1. **Asymetria strojenia i ukryty koszt bazy.** θ jest strojone (seedy dev, 8 q), baseline'y nie; do tego tysiące
   treningów (G1-15), żeby oszczędzić dziesiątki ewaluacji. Lindauer–Hutter (s. 10, przed BP13): strategia HPO metody
   „ought to count as part of its runtime”.
   - Odpowiedź częściowa: Limitations, BP13, argument amortyzacji z G1-10 (nieprzetestowany).
2. **„Wiedza” to artefakt rodziny benchmarku.** Na JAHS źródła są surogatami tego samego benchmarku, transfer zachodzi
   tylko w obrębie rodziny.
   - Odpowiedź częściowa: nowa opowieść G1-11.
3. **„To już nie eLyMPuS”.** Weryfikacja per zmienna, lazy dominance i V0 zmienione względem publikacji.
   - Odpowiedź częściowa: karty z odstępstwami; zgodność z duchem metody to pytanie b), bez odpowiedzi.
4. **Gwarancja per zmienna nie obowiązuje.** Tablice mają pełny G_NM (L6), więc każda „niezależność” jest fałszywa dla
   f_noised.
   - Odpowiedź zależy od c); dziś stanowisko robocze, oznaczone tylko w O9.
5. **Garden of forking paths i brak mocy.** 9 ramion × 10 × 4 × kilka miar, projekt oparty na seedach i tablicach
   testowych, a różnice przy b ≤ 100 poniżej progu wykrywalności (#26–#27).
   - Odpowiedź słaba, dopóki nie ma hipotezy głównej z regułą decyzji, świeżych seedów i planu mocy (#1, #3, #12, #13,
     #27).

## 6. Weryfikacja źródeł i czego nie sprawdzono

### 6.1 Cytaty sprawdzone

| Źródło (gdzie użyte) | Wynik | Dowód |
|---|---|---|
| przewozniczek2026noisedpx | zgodne | s. 3–4: „Full VIGs are useless for PX”, „even a very low noise volume…”, „if D(g,h)>θ then G(g,h)=1” |
| przewozniczek2025walsh | zgodne | s. 1, 5, 6: „only the strongest dependencies”, „every available context”, „all considered VIG types were full graphs” |
| tinos2023gawll | zgodne | s. 1–2: „weights indicate the strength of the interaction” |
| przewozniczek2022darkgray §1–2 | zgodne (parafraza) | definicja Dark Gray Optimization; DLED sprawdza pary (x, x_m) |
| LyMPuS GECCO'26 | zgodne | s. 2, 4: pełny znany G, gwarancja per zmienna |
| Goyal | zgodne | s. 2: Linear Scaling Rule |
| Hirose 2021 | zgodne | s. 9: „valid in our dataset on average”, „best-performed ratio differs depending on the architectures” |
| Hirose 2026 (NHB-II-Plus) | zgodne | s. 4–6 (zob. #19) |
| Hernández-García | zgodne | s. 1: „carefully tuned for the architecture and data set” |
| Pushak–Hoos | zgodne | s. 20: interakcje najsilniejsze „far from optimal” |
| Lindauer–Hutter BP4 przyp. 4, BP5, BP12, BP13 | zgodne | s. 5, 6, 9, 10 |
| HW-NAS-Bench | zgodne | koszty per zbiór dla CIFAR-100 / ImageNet16-120 |
| Kitchenham §5.4 | zgodne | s. 12–13: „A pre-defined protocol is necessary to reduce the possibility of researcher bias” |
| Kitchenham §6.2.3, §6.4.3 (G1-12) | zgodne, niepełne | §6.4.3: „performed independently by two or more researchers”; oba punkty dopuszczają wariant dla doktoranta: „supervisors could perform data extraction on a random sample… Alternatively, a test-retest process” (#23) |
| Kitchenham §6.5.6 | zgodne | analiza wrażliwości na podzbiorach badań |
| πBO | zgodne | s. 2 „inaccurate or even misleading”; s. 5 γ_n = β/n |
| PriorBand | zgodne | s. 4: cytaty o złym priorze i „50 % random sampling” dosłownie |
| Baluja | zgodne | s. 10 „severity of the penalty”; s. 14: „100 %” lepsze od „50 %” i od braku wiedzy przy p = 0,01, „50 %” nie zawsze lepsze od braku |
| Mühlenbein–Mahnig | zgodne | s. 29 „only those edges wich are also edges of the given the graph” (literówki w oryginale); s. 33 Tab. 6: 5064 → 984 → 56; „local search is essential” |
| Schwarz–Očenášek | zgodne | s. 4, 5, 8: trzy cytaty dosłownie |
| Thierens–Bosman GECCO'12 | zgodne | s. 1 „clearly not an optimal linkage model”; s. 7 „vital ingredient” |
| Sadowski i in. GECCO'13 | cytaty zgodne, wniosek bez źródła | s. 6–7; „b ≥ 200” to nasze przełożenie (#33) |
| Hauschild i in. ECJ 2012 | zgodne; „averaging over all available models” (s. 14) dotyczy statystyki odległości Q_d — słaba analogia | s. 9, 13 (p_min = 0,2), 16 (10-fold CV). p_min (odsetek modeli z krawędzią) to bliski precedens progu z wielu źródeł (G1-7, G1-O7) — warto cytować |
| FOGA'25 | cytaty zgodne | s. 1 „neither necessarily a subset nor a superset”; s. 9 „can not discover that two variables are independent”; słowo „dominance” nie występuje (0 trafień), więc ochrona przed „middle” to nasz wniosek (G0-A1 tak go oznacza) |
| **Klein–Hutter §4.3 / Tab. 4** | **niezgodne z użyciem w G1-13** | s. 5–6: niezmienność najlepszej wartości między zbiorami, nie reguła zależności (#18) |

**OCENA argumentu z G0-A1:** poprawny przy niezależności w sensie G_NM w każdym celu z osobna — porządek wartości g po
każdym celu nie zależy od kontekstu, więc relacja dominacji między wartościami g też nie. Nie obejmuje G_NL ani par
niezależnych tylko w przybliżeniu (D ≤ N).

### 6.2 Skrypty L1–L6 (`notes/plans/v006-g0-checks/`)

Sprawdzone: `fcnet_dep.py`, `nb201_dep.py`, `nhb_dep.py`, `nb201_to_nhb.py`, `nhb_full_graph.py` z wynikami `.out`.
Definicje D_argmin / D_rank, `has_path` (oba układy operacji: `none` = 0 w NB201, = 3 w NHB), klucze `cellinfo` i
addytywne dopasowanie f2 są poprawne. Znalezione problemy: #25, #29, #30. Wypełnienie tablic NB201 przy 12 epokach:
4096/4096 dla wszystkich trzech zbiorów, więc zastępowanie NaN wartością −1 w L5 nie ma wpływu.

### 6.3 Rekordy v005 i karta audytu

- Q7 przeliczone testem MWU na `per_run.csv` (#26), cenzurowanie z `cost_to_target.csv` (#28), koszty z `costs.csv`
  (§4).
- Karta audytu v005 przeczytana w całości (#32).

### 6.4 Nadal niesprawdzone

- **NHB-II-Plus (koszt zapytań, baseline'y N-5):** danych i API nie ma w repozytorium ani w `.venv` (jest tylko
  `nashpobench2api`) — pomiar niemożliwy przed pobraniem.
- **Czas treningu na 4090 i cena RunPod:** wymagają zewnętrznego źródła albo pomiaru.
- **Czy wycinek NHB przy lr = 0,1 / bs = 256 to te same treningi co NB201 przy 12 epokach:** Spearman 0,996
  (`nb201_to_nhb.out`), artykuł NHB-II tego nie mówi w znalezionych fragmentach. Jeśli tak, transfer NB201 → NHB
  (G1-O11) jest bliski użyciu danych docelowych.
- **Szybkość zapytań JAHS w trybie wsadowym.**
- **DynaBO:** nie czytany (cytowany w literaturze tylko jako abstrakt).
- [rew.] **Przyczyna awarii mostu JAHS:** `results/runs/c674c91e/jahs/jahs-server.log` kończy się 2026-11-09, awarie
  ramienia eLyMPuS były 2026-11-05/06. Nie wiem też, czy 32 s między próbami to praca workera, czy oczekiwanie.
- [rew.] Czy w v006 most jest ładowany raz na kampanię, czy raz na ramię (zależy od G4).
- [rew.] Mapowanie config → klasa dla ramion v005: czy wszystkie trafiają do `v005/baselines` (z `EvalCache`), a nie do
  `experiments/methods/external/*`.
- [rew.] Czas runu P3-eLyMPuS na NB201 cifar100 / ImageNet16-120 (do selekcji θ przyjęto 2,4 s z cifar10-valid).
- [rew.] Liczba par w tabeli G1-6 (190 to moja suma par wszystkich przestrzeni).
- [rew.] Wpływ remisów (cenzura na 101) na SE δ: rzeczywista wariancja jest mniejsza, moce w #27 są przybliżeniem.

Obliczenia uruchomione w ramach recenzji: tylko odczyt rekordów `c674c91e` i ekstrakcja tekstu PDF (sekundy CPU).
