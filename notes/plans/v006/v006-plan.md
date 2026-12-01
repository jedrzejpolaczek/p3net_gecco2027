# v006 — plan (wstępny, 2026-11-17)

~~Stan: szkic do akceptacji autora.~~ → Stan: G0 zamknięte 2026-11-21; G1 zamknięte 2026-11-23 (rejestr) [R2-P17]. Podstawa: `v006-carryover.md` (A–F), blok „Następna iteracja” w
`notes/archive/v005/plans/v005-plan.md`, audyt `notes/archive/v005/plans/v005-audit-cards.md`, `notes/literature.md`.
Lista zadań v006 powstanie jako `v006-todo.md` (jedyna lista, zasady jak w v005) po akceptacji tego planu.

## Cel

Artykuł GECCO'27 pozostaje **badaniem empirycznym P3 w wielokryterialnym łącznym NAS+HPO** (v005). v006 dokłada jedno
pytanie: **czy wiedza dziedzinowa o zależnościach (graf zasiany przed startem) ratuje P3-eLyMPuS przy małych budżetach
(b ≤ 100)**, gdzie w v005 P3-eLyMPuS z pustym grafem miał gorszy wynik od kanonicznego P3 w 33/36 komórek co do znaku δ (Q7, opisowe); różnica istotna (MWU, p < 0,05, bez korekty) w 3/36, przy b ≤ 100 w 0/18 (|δ| ≤ 0,21) [P14, 2026-11-22]. Baseline'y
bierzemy z rekordów v005 (`c674c91e`, seedy 62–91, budżety 50–350) bez przeliczania.

Trzy tory, rozdzielone:
- **Tor G — P3-eLyMPuS z wiedzą dziedzinową** (nowa nauka; etapy G0–G9). Obejmuje też blok N (II-Plus) i blok Q (bramka kwantylowa), przypisane do etapów G (2026-11-24).
- **Tor P — domknięcie artykułu** (carryover A, B, C; etap D na końcu). Zawiera też R-1 (E.3).
- **Tor I — infrastruktura i porządki** (carryover F).

---

## Tor G — eksperyment główny (P3-eLyMPuS z wiedzą dziedzinową, bloki N i Q)

**Pozycja carryover E.2** (przeniesiona ze spisu decyzji, 2026-11-24): P3-eLyMPuS z wiedzą dziedzinową — tak; tor G.

Kolejność: ~~G0 → G1 → G2 → (G3 ∥ G4) → G5 → G6 → G7 → G8 → G9~~ → G0 → G1 → G2 → (G3 ∥ G4) → G5 → G6 (hash G6a) → **G6.5** (obliczenia) → hash G6b → G7 → G8 → G9 (R13-K, 2026-12-01). Żadnego liczenia przed G6, z wyjątkiem tanich pomiarów CPU na danych nietestowych, potrzebnych do zamrożenia prerejestracji (G1-O5 / G1-V15 kalibracja n na NB201 cifar100 i ImageNet16-120, G1-O6 zgodność struktury NB201, ~~D7-2 / G1-V18 pomiar bazy JAHS~~ → A4: po G6a, ~~powtórka L5~~ → G1-L5R: po G7, eksploracyjnie; ~~pilotaż s — jeśli zapadnie decyzja, G1-V19~~ → EX4, tylko przy b_class = b-1; cele NB201 (A8-I), EX2, EX3, EX5, ~~A5~~ (→ G6.5, R13-K), zgodność f2 (R2-D18), N-4 (SP1), walidacja filtra B i leave-one-source-out na źródłach (G2-D2a, G2-D2b, 2026-11-24)); każdy z kosztem podanym przed startem. Treningi GPU (G1-15) — ~~po G6~~ → po G6a, ~~z wyjątkiem A5~~ razem z A5, w G6.5 (G1-O4, R2-D4, R13-K). [P3, 2026-11-22]

| Etap | Co | Właściciel | Koszt | Zależy od |
|---|---|---|---|---|
| **G0** Zrozumienie — **zamknięte 2026-11-21** (decyzja autora; pytania a–d do M. Przewoźniczka na roboczych stanowiskach, korekta G1 po jego odpowiedzi; wyniki: `v006-g0-*.md`, `v006-g0-checks/`; sprawy przeniesione: `v006-g1-decisions.md`; do ustalenia: U-3, odpowiedzi M. Przewoźniczka; po rozmowie 2026-11-24: U-3a, U-4, U-5) | Karta eLyMPuS v005 (`v005-sources/elympus.md`), kod `p3net/v005/elympus.py` i linkage piramidy (E-4/Z-E7), w razie potrzeby artykuł promotora. Odpowiedź: czy da się zasiać VIG przed startem; co znaczy „pewna” vs „hipoteza” w mechanizmie (VIG, listy par, weryfikacja 1/x) | Claude | ~0.5 dnia | akceptacja planu |
| **G1** Decyzje projektowe — **zamknięte 2026-11-23** (decyzja autora; na roboczych stanowiskach a–d, korekta po odpowiedzi M. Przewoźniczka; wyniki i sprawy otwarte: `g1/v006-g1-decisions.md`; do ustalenia: U-3 (rejestr, sekcja „Pozycje do ustalenia dla G0 i G1”; odpowiedzi z 2026-11-24: U-3a; filtr szumu: U-4, decyzja B; nowe sprawy: U-5; wszystkie rozstrzygnięte 2026-11-24: b_class = b-1, ramię local search i walidacja B w v006, liczba runów i koszt toru G do przeliczenia w G2); U-1 i U-2 rozstrzygnięte 2026-11-24) | Bloki pytań po kolei (AskUserQuestion): źródło i format wiedzy (komórka, HPO, architektura↔HPO, f2), reprezentacja niezależności, jak graf trafia do VIG i do linkage piramidy, warianty, przestrzenie i budżety, ~~F1~~ (rozstrzygnięte w E.1, tor Q — 2026-11-22), ochrona przed wyciekiem z benchmarku testowego, miary | autor + Claude; **promotor** — konsultacja treści grafu i interpretacji „pewna/hipoteza” (mail) | 1–3 sesje + czas odpowiedzi promotora | G0 |
| **G2** Karty [N-1, N-6, Q-1] — **zamknięte 2026-11-26** (status i zakres: `g2/v006-g2-decisions.md`, nagłówek; przegląd literatury: `v006-sources/domain-graph-lit-report.md`) | `v006-sources/elympus-domain-graph.md` (decyzje D-…, własności W-…, odstępstwa od eLyMPuS) i `v006-sources/domain-graph-pairs.md` (każda para / niezależność: uzasadnienie + źródło spoza benchmarku testowego). Część strukturalną (komórka NB201) generuje skrypt z definicji przestrzeni — skrypt też ma W | Claude pisze, autor zatwierdza; decyzje: `g2/v006-g2-decisions.md` (G2-D1 ramię MO-LS, G2-D2a/b walidacje na źródłach, G2-D3 bramka kwantylowa, G2-D5 rozbieżności; 2026-11-24) | 1–2 dni pisania | G1 |
| **G3** Testy niezależne [testy N-3, Q-2] — **zamknięte 2026-11-26** (decyzja autora; warunek: brak markerów `needs_clarification`, każda własność W ma test wg `COVERAGE_1/2.md` — W-G 25/25, W-Q/W-N/W-P 35/35 — testy się zbierają: 282 + 165 przypadków, brak otwartych pytań po 4 rundach; testy nieuruchomione do G4) — interfejsy zatwierdzone 2026-11-26 (`g3/v006-interfaces.md` ~~w1~~ w2); prompty sesji 1 i 2: `g3/v006-test-author-prompt-1.md`, `-2.md`; odpowiedzi: `g3/v006-test-answers.md` | Interfejsy v006 + prompt rundy dla autora testów; testy W z kart (w tym logowanie miar, Z-4) | Claude (prompt), **autor testów** (testy) | sesja autora testów | G2 |
| **G4** Implementacja [N-3 adapter II-Plus, Q-2 ramię z bramką] — **zamknięte 2026-11-27** (decyzja autora; testy: `lib/tests/v006/level1` 550 / 550 z `P3NET_NB201_DATA`, `experiments/tests/v006` 63 / 63, w `implementation/experiments/.venv`; 0 markerów `needs_clarification`; `git diff` plików śledzonych pusty; sumy kontrolne SHA-256 testów: `g4/tests-v006-sha256-*.txt`; odpowiedzi: `g4/v006-g4-answers.md`; odroczone: I2-16 i `v006-selection.yaml` przed G6a, `v006-nhb2plus-baselines.yaml` i `p3net.v006.oracle` przed G6b / G7 (~~oracle przed G6b / G7~~ → moduł oracle przed EX5, R5-B 2026-11-28); `checks` czerwone do G5 (brak `v006-claims.md`), determinizm potoku po G6a (pliki sił par); kroki z danymi: tablice energii NB201, granice HV II-Plus (D-N8a)) — **G4a** (2026-11-26): dwie niezależne sesje implementujące, zakres = interfejsy §1–§10 (`g4/v006-implementer-prompt-1.md`, `-2.md`; sumy testów: `g4/tests-v006-sha256-before-g4.txt`); **G4b** (decyzja autora 2026-11-26): adaptery NB201 cifar100 / ImageNet16-120 z energią HW-NAS-Bench (G1-O6) i `configs/pipeline/v006.yaml` — najpierw §11 interfejsów z W, zatwierdzenie, runda autora testów (z testem AST R2-D17), potem implementacja; **G4c** (decyzja autora 2026-11-27, I2-14): v006 w potoku (`run_experiment`, substrat II-Plus, plik bazy) wyłącznie przez nowe pliki, bez edycji istniejących skryptów — §12 interfejsów, runda autora testów, implementacja; przed G6a | Nowy pakiet `p3net/v006/` (graf → VIG, warianty, logowanie: zaoszczędzone ewaluacje, trafność list par, zużycie budżetu na odkrywanie; adaptery NB201 cifar100 i ImageNet16-120 z tablicą energii HW-NAS-Bench per zbiór — G1-O6, potrzebne do selekcji θ, G1-14 P3 — + W [P6, 2026-11-22]); ramiona w nowym `configs/pipeline/v006.yaml`; pytania → `v006-implementer-questions.md` | Claude | 2–4 dni | G2 (testy z G3 muszą przejść) |
| **G4d** Poprawki po recenzji 3 i przygotowanie G6a (decyzja autora 2026-11-28; `review/v006-review-3-synthesis.md`) | Interfejs §13: strażniki etapów i manifesty A11a, plik sił per fold (S3), strażnik oracle (S2), R2-D20a (S1), D-G4c/d/e (σ, c), D-G15a/b, skrypty pomiaru D / N, list kontekstów i celów, kod analiz (test (B), TOST, Y, moc EX4, miara h = 100), plan N-5 przed N-4; runda 12 (§13.8, rejestr R5: osobne seedy EX2 / EX3 31–45 i EX4 46–60; po G4d osobna runda modułu oracle przed EX5) | Claude (§13), autorzy testów, implementujący | [SZACUNEK] 1–2 dni + runda testów | G4, recenzja 3 |
| **G5** Claimy [claimy ramienia Q i II-Plus] — ~~korekta w toku 2026-11-28~~ → **korekta D-G4b zakończona 2026-11-28** (seedy szumu FCNet, mój błąd; test T1 + kod I1; `g4/v006-g4-answers.md` „Runda 10–11”) — **zamknięte 2026-11-28** (decyzja autora; `v006-claims.md` ZATWIERDZONA 2026-11-27: 40 zdań v006 + 5 z v005, 116 testów przechodzi, bramka `cards_and_claims_v006` zielona; C-V09, C-V10 (G0-6, G1-V12 dla k > 2) bez testu niezależnego — ostrożne brzmienie, **do Limitations w G9**) | `v006-claims.md`: każde zdanie artykułu o P3-eLyMPuS z grafem ↔ test | Claude, autor zatwierdza | ~0.5 dnia | G3, G4 |
| **G6** Prerejestracja v006 [N-4 w G6a, cele II-Plus z N-5 między G6a i G6b, ramię Q i baseline'y] | `v006-preregistration.md` z kart **i** kodu (Z-2): pytania (Q8…), warianty, przestrzenie, budżety, seedy: ramiona toru G 122–181 (G1-V11), N-5 i Q-3 62–91 [2026-11-22], porównania z rekordami v005 (które ramiona, jak łączone run rooty), miary, decyzja F1, analizy → skrypty → pliki (skrypty sprawdzone na pilotażu, Z-4). Przed zamrożeniem: przegląd karta ↔ kod ↔ prerejestracja. **G6 = G6a i G6b wg R2-D4 (2026-11-23)** | Claude pisze, autor zatwierdza | ~1 dzień + pilotaż (minuty–godziny, podać przed startem) | G4, G5, wszystkie testy zielone |
| **G6.5** Obliczenia przygotowawcze (decyzja autora 2026-12-01, R13-K) | Etap zbiorczy dla wszystkiego, co trzeba policzyć, żeby eksperymenty G7 mogły działać; efektem są wyłącznie pliki z danymi. **Bez implementacji, testów i decyzji:** cały kod, testy, reguły i listy są gotowe i zamrożone w G6a; na maszynie docelowej tylko uruchomienie. Pozycje: (1) A5 → n_bud z reguły SP2 / R11-B; (2) treningi G1-15 → baza NHB (NHB-II i II-Plus); (3) bazy JAHS i FCNet; (4) składanie baz głównych i foldów, także NB201 (S5); (5) EX1 → q\*, q_r\*; (6) cele II-Plus z kanonicznego P3 (część N-5). Koniec etapu = hash G6b. Lokalnie, przed G6a: tylko poprawność implementacji (testy; dla treningów także krótki smoke test na GPU laptopa, wyniki kasowane). Poza G6.5: EX2–EX5, N-4, cele v005 i NB201 (wpływają na G6a); ~~EX6 [otwarte: potrzebny czy nie]~~ → **EX6 przed G6a** (R13-O); walidacje D-G15 / D-G16 i kappa (opisowe, po EX1, przed G6b); baza oracle na instancjach docelowych (po G6b, R5-B). **Zasada (R13-O):** kod każdej pozycji był uruchomiony przed G6a, choćby na sztucznych danych. | autor uruchamia | koszt każdej pozycji przed startem; treningi ≤ 168 GPU-h (R3-V), 42 h zegara na 4 kartach [RACHUNEK]; FCNet NIESPRAWDZONE | G6a |
| **G7** Przebieg [N-5, Q-3] | Run root nowego commita; bramka `checks` (z lokalizacją kart v006 — I-3) | autor uruchamia | **szacunek:** ~~jeden wariant = 1 080 runów (9 przestrzeni × 4 budżety × 30 seedów); w v005 to ramię zajęło ~0.7 h czasu workerów + ładowanie mostu JAHS (1 zbiór naraz, limit pamięci) → rząd 2–5 h serwera na wariant, 3–4 warianty ≤ 1 dzień (≈ 10 % głównego przebiegu v005).~~ **Po walidacji (P4, 2026-11-22; G1-V1, V3, V5, V19):** ~~9 ramion × 10 przestrzeni × 60 seedów~~ → 12 ramion (R2-D15), 6 720 runów głównych, tylko b = 350; na ramię (9 przestrzeni v005, 270 runów, rekordy `c674c91e`) wall ≈ 1 334 s, w tym JAHS 1 246 s (z oczekiwaniem na załadowanie mostu 301 s), NB201 74 s, NHB 11 s, FCNet 3 s; ~~tor G ≈ ramiona 6,7 + selekcja q\* przy b = 100 0,8 + krzywe P4 przy b = 100 0,8 ≈ **8 worker-h** (≈ 1,5 h zegara przy 6 workerach, bez awarii)~~ → tor G ≈ 14,0–16,7 worker-h, przy (b-1) ≈ 17,4–20,9 worker-h; CPU mostu JAHS poza wall ≤ 1,1 h na ramię (górna granica, most dzielony); **ryzyko awarii mostu** (v005: 360 linii FAIL w ramieniu P3-eLyMPuS ≈ 3,2 worker-h straty) → do ≈ 37 worker-h; ochrona: sprawdzenie mostu przed etapem i zatrzymanie etapu po pierwszej awarii. Zimny start mostu i NHB-II-Plus — NIESPRAWDZONE; pilotaż kosztu przed G7. Transfer wymaga najpierw runu odkrywającego graf (sekwencyjnie). Dokładny koszt — przed startem. G7 po G6b; EX6 ~~jako pilotaż kosztu przed G6b~~ → przed G6a (R13-O) | ~~G6~~ → ~~G6b~~ → G6.5 i G6b (R13-K) |
| **G8** Analizy [Q-4] | Kontrola po przebiegu (budżet, komplet, logi miar); analizy z prerejestracji; raport `notes/analysis-v006/reports/` | Claude | 1–2 dni | G7 |
| **G9** Tekst [wyniki Q w Results i Limitations] | Metoda (proposed_optimizer), Setup (zdanie o NHB-II vs II-Plus, `setup/main.tex:15-17`, do zmiany — II-Plus wchodzi w v006, G1-T4 [P13, 2026-11-22]), Results, Limitations (odstępstwa z kart v006; **podział zależności ogólne / specyficzne z G1-13 to nasza interpretacja, bez źródła wprost** — opisać jako założenie, chyba że C.3 znajdzie źródło), Related Work v006 — **przed Related Work: autor powtarza przeszukanie Scholar/DBLP** (`literature.md` „Dla v006”); miejsce wyniku (tekst główny / suplement) zależne od wyniku — decyzja autora | Claude szkice, autor przegląd | 2–3 dni | G8; tor P (A.1) |

**Dwa poziomy eksploracji (2026-11-17, `v006-g0-elympus-report.md` §5a):** (1) wierne P3-eLyMPuS + wiedza — czysty
test pomysłu promotora — **zakres v006**; (2) P3 dopasowane do eLyMPuS (eLyMPuS w mixing, weryfikacja pod mały budżet,
wiedza w linkage) — **v007** (decyzja autora 2026-11-17: osobna wersja, żeby nie dryfować i nie dokładać do v006).
Pomysły poziomu 2, które wyjdą w trakcie v006, zapisujemy w `v007-ideas.md`, nie wdrażamy.

Ryzyka toru G (do G1): (a) ~~jeśli zasianie grafu wymaga zmiany `v005/elympus.py`, puste eLyMPuS trzeba przeliczyć
(tanie, ~2–5 h) — wtedy~~ rozstrzygnięte w G0-6 (ii): V0 przeliczane zawsze na kodzie v006, porównanie pusty vs zasiany z tego samego kodu [P5, 2026-11-22]; (b) hipoteza dotyczy b ≤ 100 — przy 0–8 krokach
mixing na run (JAHS, v005) efekt może nie mieć gdzie się ujawnić; G1 powinno ustalić, czy graf działa już na etapie
FIHC (tam idzie budżet).

### Zasady procesu toru G (wnioski z audytu v005, carryover E.5)

**Pozycja carryover E.5** (przeniesiona ze spisu decyzji, 2026-11-24): Proces z audytu — tak.

| # | Zasada | Skąd |
|---|---|---|
| Z-1 | Każda decyzja D-, każdy wariant, każda analiza i każdy parametr z karty ma własność W i test poziomu 1 — także te opisane prozą | F1, F2, F7, F8, F10 |
| Z-2 | Prerejestracja pisana z kart **i** z kodu (przegląd zgodności karta ↔ kod ↔ prerejestracja przed zamrożeniem) | przyczyna wspólna audytu |
| Z-3 | Implementujący (Claude) przy niejasności karty zapisuje pytanie w `v006-implementer-questions.md` i czeka na autora | F1, F4, F6 |
| Z-4 | Miary obiecane w karcie są logowane od pierwszego runu; skrypty analiz sprawdzone na rekordach pilotażowych przed zamrożeniem | F8, K8, P8 |
| Z-5 | Stałe implementacji (limity, progi, liczby par) wpisane do karty jako decyzje, nie tylko do `implementation-status` | F4, F5 |
| Z-6 | Testy poziomu 1 pisze niezależny autor testów; Claude przygotowuje prompt rundy, karty i interfejsy | protokół v005 |
| Z-7 | Kod v005 (`implementation/lib/src/p3net/v005/`, `configs/`) nietknięty (zachowanie: AST bez docstringów = AST z `c674c91e` + commit, R2-D17) — warunek ważności baseline'ów z `c674c91e`; kod v006 w nowym pakiecie | ustalenie 2026-11-16 |

**Pozycje bloków N i Q w etapach G (przypisanie 2026-11-24).** G1: N-2 (U-1 i U-2 rozstrzygnięte 2026-11-24, zob. wiersz). G2: N-1, N-6, Q-1. G3: testy z N-3 i Q-2. G4: adapter II-Plus (N-3) i ramię z bramką (Q-2); wiersz G4 wymienia dziś tylko adaptery NB201. G5: claimy dla ramienia Q i dla II-Plus. G6: N-4 (G6a), cele II-Plus z N-5 (między G6a i G6b), ramię Q i baseline'y w prerejestracji. G7: N-5 i Q-3. G8: Q-4. G9: wyniki Q w Results i Limitations. Blok Q nie dotyczy eLyMPuS i korzysta z etapów G tylko jako procesu. ~~**[otwarte]** czy zmienić nazwę toru G.~~ → tytuł zmieniony, litera G bez zmian (G2-D10, 2026-11-24); ID pozycji N i Q wpisane w nawiasach w wierszach G2–G9, treść zostaje w blokach (G2-D9, 2026-11-24).

### Blok N — NAS-HPO-Bench-II-Plus (E.4), tor G

**Pozycja carryover E.4** (przeniesiona ze spisu decyzji, 2026-11-24): NAS-HPO-Bench-II-Plus jako przestrzeń v006 — **tak** (decyzja autora 2026-11-17: przeoczony wcześniej, może okazać się ważny; liczenie na serwerze Hetzner); baseline'y na tej jednej przestrzeni liczone od nowa (wyjątek od „baseline'y z rekordów v005”, opisany w prerejestracji v006).

| # | Co | Właściciel | Koszt | Zależy od |
|---|---|---|---|---|
| N-1 | **[G2 Karty; wymagania z U-1 i U-2: siatka z Tabeli 3, granice f2 z opublikowanych danych treningowych surogatu, brak danych = stop do decyzji autora]** Karta benchmarku `v006-sources/nashpobench2plus.md` z PDF-u (`hirose2026nashpobenchiiplus`): przestrzeń warunkowa, 6 typów HP, cele (f1, f2 — które urządzenie), surogat MLP, dostępność kodu/wag, licencja | Claude, autor zatwierdza | ~0.5–1 dzień | — |
| N-2 | ~~**[G1 Decyzje; poza zamkniętym G1: częściowo zapadło f1 po 12 epokach (G1-O15) i momentum (R2-D14); [otwarte] dyskretyzacja zmiennych ciągłych, metryka HV i urządzenie f2 — nie znalazłem ich w rejestrze G1, 2026-11-24]**~~ → **[G1 Decyzje; zapadło: f1 po 12 epokach (G1-O15), f2 = czas treningu (G1-V13; urządzenie f2 nie dotyczy), momentum (R2-D14); dyskretyzacja (U-1 a: siatka z Tabeli 3) i metryka (U-2 a: HV jak na JAHS), 2026-11-24]** Decyzje: dyskretyzacja zmiennych ciągłych dla P3 (jak na JAHS), obsługa warunkowości (zmienne nieaktywne), metryka (HV z granic przestrzeni jak JAHS, R5 b1 — brak dokładnego frontu), wybór urządzenia dla f2. **Wymagania toru G (`v006-g1-decisions.md`, 2026-11-22):** f1 po 12 epokach (G1-O15); ~~momentum przy Adamie kanonizowane do stałej wartości (G1-O14)~~ → momentum jako zwykła zmienna genotypu; przy Adamie adapter podaje surogatowi stan „inactive” wg kodu benchmarku, a ruch kosztuje ewaluację (G1-V14 (c), R2-D14) | autor + Claude | 1 sesja | N-1 |
| N-3 | **[G3 testy W, G4 adapter]** Adapter benchmarku + testy W (autor testów); asercje: determinizm, ~~zakresy celów~~ → zakresy celów, wynik tylko pass/fail (R3-N3); test równości obu celów dla trzech wartości momentum przy Adamie, wynik tylko pass/fail (R2-D14) | Claude, autor testów | 1–2 dni | N-2 |
| N-4 | **[G6a]** Pilotaż kosztu na serwerze: kilka runów każdej metody przy b = 350 (GP b = 100), ~~żeby podać prognozę siatki przed prerejestracją~~ → SP1: przed G6a jako jawny wyjątek, seedy 31–33; sprawdza, czy ustalona siatka N-5 mieści się w limicie czasu z manifestu (5 dni, 6 workerów, R3-V); raport 6 pól; przekroczenie = stop do decyzji autora | autor uruchamia | **< 1 h** (podać przed startem) | N-3 |
| N-5 | **[G6 cele II-Plus między G6a i G6b; G7 reszta siatki]** Siatka baseline'ów: te same ramiona, budżety (GP b = 50/100, Vizier osobno), seedy 62–91, ~~**kod `c674c91e` bez zmian** (adapter benchmarku jako jedyny nowy kod)~~ → kod metod v005 równy `c674c91e` co do AST (R2-D17); adapter w nowym commicie (~~`plan:118`~~ → `plan:79`) [R2-P18] — ~~~3 000+ runów~~ → 2 400 runów (v005 main + gp + elympus; bez toru mf, W-H5) + osobny plan Q-3 na II-Plus (R7-B, 2026-11-28); wstępny szacunek **1–3 dni serwera** (zależy od kosztu ewaluacji surogatu MLP i ramion GP), ~~dokładny z N-4~~ → wykonalność sprawdzona w N-4; kanoniczne P3 z N-5 na II-Plus po G6a i przed G6b (R2-D6) | autor uruchamia | 1–3 dni | N-4, G6 |
| N-6 | **[G2 Karty]** Graf wiedzy dla NHB-II-Plus (inne HP niż NHB-II) — w kartach G2; źródło: `v006-g1-decisions.md` G1-O12 (A, 2026-11-22); para momentum–optymalizator = krawędź z definicji, poza P⁺ i k (R3-N6) | Claude, autor | w G2 | G1, N-1 |

Uwaga: adapter NHB-II-Plus to nowy kod w commicie v006, więc baseline'y na tej przestrzeni pochodzą z nowego run rootu,
nie z `c674c91e`; prerejestracja v006 musi to opisać (zasada Z-7 dotyczy kodu metod, nie benchmarków).

### Blok Q — P3Net-gate z bramką kwantylową (E.1), tor G jako proces

**Pozycja carryover E.1** (przeniesiona ze spisu decyzji, 2026-11-24): F1: przeliczyć P3Net-gate z bramką kwantylową? — **tak — domykamy obietnicę prerejestracji v005** (decyzja autora 2026-11-17); w prerejestracji v006 jako ramię „wariant opisany w prerejestracji v005 (Q2 b), nie uruchomiony”.

| # | Co | Właściciel | Koszt | Zależy od |
|---|---|---|---|---|
| Q-1 | **[G2 Karty]** Karta `v006-sources/p3net-gate-quantile.md`: definicja bramki kwantylowej ze źródeł v005 (`p3net.md` D-3 a, `p3net-surrogate.md` §5, prerejestracja v005 Q2 b) — który kwantyl, czego (predykcja vs rozkład jakości populacji/poziomu), relaksacja, przeuczanie (F2: po każdej prawdziwej ewaluacji?); niejasności → pytania do autora, nie rozstrzygane przez Claude'a (Z-3) | Claude, autor zatwierdza | ~0.5 dnia | — |
| Q-2 | **[G3 testy W, G4 kod]** Testy W (autor testów) + implementacja jako nowe ramię w `p3net/v006/` (kod v005 nietknięty, Z-7) | Claude, autor testów | ~1 dzień | Q-1 |
| Q-3 | **[G6 ramię w prerejestracji; G7 siatka]** Siatka: 9 przestrzeni v005 (+ NHB-II-Plus, jeśli N-5) × b 50–350 × seedy 62–91 ≈ 1 080 (+120) runów; **rząd kilku h serwera** ~~(dokładnie z pilotażu N-4)~~ → (koszt ramienia z bramką: po Q-2, źródła NB201, seedy 31–33, tylko czas i awarie, R3-Q3) | autor uruchamia | kilka h | Q-2, G6 |
| Q-4 | **[G8 Analizy; wyniki do G9]** Analiza jak Q2 v005: vs P3Net, P3Net-gate (kod), kanoniczne P3 (rekordy `c674c91e`), Holm w komórce, TOST; tekst: Results/Limitations — zdanie o domknięciu §8.5 | Claude | ~0.5 dnia | Q-3 |

---

## Tor P — domknięcie artykułu (carryover A, B, C, D)

| # | Pozycja carryover | W v006? | Forma | Właściciel | Koszt | Zależy od |
|---|---|---|---|---|---|---|
| A.1 | Podział tekst główny / suplement, limit 8 stron | tak | w etapie D, po G9 | autor decyduje, Claude składa | ~1 dzień | G9 |
| A.2 | Ostateczny tytuł | tak | po G8 (tytuł zależy od tego, czy wynik v006 wchodzi do tekstu głównego) | autor | minuty | G8 |
| A.3 | Miejsce 4 rysunków (`rank__p3net__by_budget`, `quality_vs_cost__colorectal`, `fronts__colorectal__budget350`, `anytime__primary__budget350`) | tak | razem z A.1 | autor | minuty | A.1 |
| A.4 | Zgodność tekstu z claimami po zmianach v006 | tak | `v005-claims.md` (zdania v005) + `v006-claims.md` (nowe); przegląd po G9 | Claude, autor zatwierdza | ~0.5 dnia | G5, G9 |
| A.5 | Komentarze robocze w LaTeX-u, przedrostek `_generated_` | **autor decyduje** (opcjonalne) | w etapie D; zmiana przedrostka wymaga zmian w skryptach render | Claude | ~1 h | D |
| — | Otwarte szkice v005 czekające na przegląd autora (`v005-todo.md` etap C: Limitations, analizy §5 / suplement, Reproducibility, plik główny — kompilacja w Overleafie, Results, sekcje przepisane z v003) | tak | przegląd autora teraz (niezależny od toru G); poprawki Claude | autor, Claude | 1–2 dni autora | — |
| B | Bibliografia: 38 wpisów + 6 spraw do rozstrzygnięcia (SMAC3 tom/rok, ParEGO rok, plik 14, Williams 1992, brakujące strony, ~~Romano~~ → Romano: PDF w `notes/articles/methodology`, 2026-11-23, R3-ROM) | tak | dowolnie wcześnie (niezależne); nowe wpisy v006 (gray-box, wiedza dziedzinowa) dochodzą w G9; ~~brak PDF: Whitley, Chicano, Goldman ECJ 2016~~ zastąpione przez `whitley2015mk` 2026-11-21 (G0-A2) | autor (strony wydawców / Scholar), Claude nanosi | 2–4 h autora | — |
| C.1 | HPNAS-RL | zamknięte (bez cytowania, decyzja 2026-11-17) | sprawdzić ponownie tylko przy przeszukaniu v006 | — | — | — |
| C.2 | NAS-HPO-Bench-II-Plus w Setup | zrobione 2026-11-17 | ewentualna zmiana zdania, jeśli E.4 = tak | Claude | minuty | E.4 |
| C.3 (nowe) | Przeszukanie literatury pod tezę v006 (eLyMPuS / surogat z wiedzą dziedzinową, „domain knowledge” + linkage learning, „prior dependency graph”, gray-box); **osobno: czy ktoś formułuje podział zależności na ogólne dla rodziny problemów i specyficzne dla instancji** (podstawa G1-13 — dziś nasza interpretacja z kilku prac, `v006-g1-decisions.md`) | tak | **przed G9 Related Work**; wynik do `literature.md` | autor (Scholar, DBLP), Claude (WebSearch wstępny) | 2–4 h | — |
| D.1 | Anonimizacja (`authordraft`, autorzy, afiliacje, samocytowania w 3. osobie — Bartnik, eLyMPuS) | tak | etap D, ostatni | Claude, autor sprawdza | ~2 h | wszystko |
| D.2 | Anonimowe repozytorium, `\anonrepo` | tak | etap D | autor (konto/serwis), Claude (przygotowanie kopii) | ~2 h | I-1, I-4 |
| D.3 | `printacmref`, daty, prawa wg GECCO'27 | tak | etap D, po sprawdzeniu wymagań CFP | autor | ~1 h | CFP |
| D.4 | Regeneracja wszystkich tabel i rysunków z run rootów (v005 + v006); zgodność liczb w tekście | tak | etap D; skrypty render obejmą run root v006 | Claude | ~0.5 dnia | G8 |
| D.5 | Bibliografia | = B | — | — | — | B |

### R-1 — przyczyna −0.9 pp po retreningu na NAS-HPO-Bench-II (E.3), tor P

**Pozycja carryover E.3** (przeniesiona ze spisu decyzji, 2026-11-24): Przyczyna −0.9 pp po retreningu na NHB (xautodl vs moduł autorów) — **tak — sprawdzić przyczynę** (decyzja autora 2026-11-17).

Porównanie sieci z xautodl z modułem autorów NHB-II (architektura, inicjalizacja, augmentacja, harmonogram LR, liczba
epok) — bez liczenia, ~0.5 dnia (Claude). Jeśli różnica znaleziona: retrening 27 punktów kolanowych na laptopie GPU
(RTX 3050 Ti), rząd kilku GPU-h — koszt podany przed startem; wynik do raportu K10 i zdania w Results/Limitations.
Niezależne od toru G.

---

## Tor I — infrastruktura i porządki (carryover F)

| # | Pozycja | W v006? | Forma | Właściciel | Koszt | Zależy od |
|---|---|---|---|---|---|---|
| I-1 (F.1) | Serwer Hetzner: snapshot albo usunięcie | **serwer zostaje** na obliczenia v006 (decyzja autora 2026-11-17) | vServer, 16 rdzeni AMD EPYC-Genoa, 30.6 GB RAM, bez GPU (`sessions.jsonl` `c674c91e`); ograniczenia z v005: 1 zbiór JAHS naraz (most 12–15 GB), GP b = 350 nie mieści się | autor | — | — |
| — (F.2) | Przeniesienie projektów Bartnika / Przewoźniczka | zrobione 2026-11-17 | — | — | — | — |
| I-3 (F.3) | `run_pipeline.py`: lokalizacja kart i claimów jako parametr zamiast stałej `NOTES_PLANS` (`run_pipeline.py:816`) | tak | parametr w planie siatki / CLI, domyślnie v005 (żeby powtórzenie v005 działało bez zmian); test W | Claude, autor testów | ~2 h | przed G7 (bramka `checks`) |
| I-4 (F.4) | `results/tables/` (v0.0.3) do archiwum; `scripts/check_paper_numbers.py` (liczby v0.0.3) | tak | rekomendacja: zarchiwizować skrypt; zgodność liczb w etapie D robi D.4 | Claude | ~1 h | — |
| I-5 | **Opcja (dopisana 2026-11-22, decyzja autora o wykonaniu: [otwarte]).** Mutation testing zestawu testów poziomu 1 dla kodu `p3net/v006/` (np. mutmut): mierzy, czy testy autora testów odróżniają wersje z wstrzykniętym błędem (DeMillo, Lipton, Sayward 1978 — źródło wtórne, PDF brak) | [otwarte] | tylko moduły v006, tylko po G3/G4; wynik = lista mutantów, które przeżyły → pytania do autora testów (nie poprawki testów przez Claude) | Claude (uruchomienie), autor testów (interpretacja) | [SZACUNEK] liczba mutantów × czas testów modułu; przed decyzją pomiar na jednym module (minuty) | G3, G4 |
| I-6 | **Opcja (dopisana 2026-11-22, decyzja autora o wykonaniu: [otwarte]).** Skrypt zgodności karta ↔ claimy ↔ prerejestracja (wzór: `check_docs.py` w corvus_corone): każde ID D-/W- z prerejestracji istnieje w karcie, każdy claim ma test, każda własność W ma test; uruchamiany w bramce `checks` (lekcja F1: kopia specyfikacji rozjechała się z kodem) | [otwarte] | skrypt + test W; wyniki jako błąd bramki | Claude, autor testów | [SZACUNEK] 0.5–1 dnia | przed G6 (zamrożenie prerejestracji) |

---

## Kamienie i kolejność całości

1. Teraz, równolegle: G0–G2 (projekt), ~~N-1–N-3 (NHB-II-Plus), Q-1–Q-2 (gate kwantylowy)~~ → N-1, N-2, N-6 i Q-1 (w G1–G2), R-1, tor P bez zależności (przegląd szkiców v005, B,
   C.3), I-3, I-4.
2. ~~G3–G6 + N-4 (przed G6a)~~ → G3–G6 (w tym testy i kod z N-3 i Q-2; N-4 w G6a) → zamrożenie prerejestracji v006 (obejmuje N-5 i warianty G na 10 przestrzeniach).
3. ~~Część N-5 z celami II-Plus (przed G6b), potem~~ → **G6.5** (w tym część N-5 z celami II-Plus) → hash G6b, potem ~~G7 + N-5 + Q-3 (serwer, ~~ → G7 (w tym N-5 i Q-3; serwer, łącznie wstępnie ~2–4 dni) → G8 → G9.
4. A.2, A.4 → etap D (A.1, A.3, A.5, D.1–D.4) — **ostatni**.

## Archiwizacja

Po zamknięciu v006: `notes/plans/` → `notes/archive/v006/plans/`; zamrożona kopia artykułu → `chapters/archive/v006/`.
