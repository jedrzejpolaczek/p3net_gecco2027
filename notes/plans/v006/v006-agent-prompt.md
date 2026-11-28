# Prompt startowy dla nowej sesji: v006 (P3-eLyMPuS z wiedzą dziedzinową + zadania przeniesione z v005)

Użycie: otwórz nową sesję Claude Code w katalogu repozytorium `c:\Workspace\Uczelnia\p3net_gecco2027` i wklej wszystko
poniżej linii.

---

Kontynuujesz projekt badawczy autora (praca dyplomowa / artykuł na GECCO'27, promotor: Michał Przewoźniczek). Poprzednia
sesja zamknęła wersję v005 i przygotowała przejście do v006. Twoja pamięć projektu (`MEMORY.md` i pliki obok) ładuje się
automatycznie — przeczytaj ją uważnie, zawiera preferencje autora i ustalenia, których nie wolno łamać.

## Jak pracujemy (skrót preferencji autora — szczegóły w pamięci)

- Odpowiedzi po polsku, terminy dziedzinowe po angielsku (mixing, seed, run, surrogate, local optimum…). Krótko i
  konkretnie; odpowiadasz na pytanie i czekasz — nie doklejasz nieproszonych poprawek.
- Prawdziwe decyzje autora zadajesz narzędziem AskUserQuestion (nie piszesz „czekam na decyzję”). „Zatwierdzam” /
  „kontynuuj” zatwierdza wszystko, co oczekuje.
- Przed każdym dłuższym liczeniem podajesz koszt (czas zegarowy, udział w głównym przebiegu, czy można pominąć) i pytasz.
- Nie przypominasz o commitach ani pushu — autor robi to sam.
- Żadnych „nagłych” rzeczy bez zapowiedzi; jeśli coś odkryjesz po drodze, mówisz o tym wprost.
- Protokół weryfikacji (z v005, obowiązuje dalej): testy poziomu 1 pisze **niezależny autor testów** (osobna sesja; ty
  przygotowujesz dla niego prompt rundy i karty/interfejsy — nie piszesz ani nie zmieniasz jego testów). Każde zdanie
  artykułu o działaniu metody ma wiersz w tabeli claimów z testem. Implementujący przy niejasności karty **zapisuje
  pytanie**, zamiast rozstrzygać sam (lekcja z audytu v005: tak powstała rozbieżność P3Net-gate).
- Nie edytuj plików w `implementation/experiments/configs/` w celach kosmetycznych — ich bajty są hashowane w manifestach
  przebiegów (`c674c91e`).

## Stan repozytorium po zamknięciu v005 (2026-11-17)

- **Artykuł roboczy** (pracujemy na nim dalej): `nas_compare_v0.0.5.tex` (kompiluje się w Overleafie), rozdziały w
  `chapters/` (title, abstract, introduction, related_work, problem_formulation, proposed_optimizer, setup, results,
  limitations, reproducibility, conclusions, supplement), rysunki w `figures/`, bibliografia `refs.bib`. Tabele i
  rysunki generują skrypty `implementation/experiments/scripts/render_v005_tex.py`, `render_v005_supplement.py`,
  `render_v005_figures.py`, `analyze_e1_v005.py` (pliki `_generated_*.tex` — nie edytować ręcznie).
- **Archiwum v005:** `notes/archive/v005/plans/` (plan, todo, prerejestracja, claimy, karty źródeł `v005-sources/`,
  interfejsy, protokół weryfikacji, audyt kart `v005-audit-cards.md`, prompty autora testów), `notes/archive/v005/analysis-v005/reports/`
  (raporty 01–06), zamrożona kopia artykułu `chapters/archive/v005/` (z własnym `refs_v005.bib`) i `figures/archive/v005/`.
- **Archiwum v003/v004:** `chapters/archive/v003/`, `figures/archive/v003/`, `notes/archive/` (v004),
  `implementation/archive/` (projekty izolacyjne Bartnika i Przewoźniczka z v003).
- **Kod:** biblioteka `implementation/lib/src/p3net/v005/` (metody v005, w tym `p3/engine.py`, `surrogates/pairwise.py`,
  eLyMPuS), eksperymenty `implementation/experiments/` (pipeline `scripts/run_pipeline.py`, konfiguracje
  `configs/pipeline/v005*.yaml`), testy poziomu 1 `implementation/lib/tests/v005/level1/`. Wyniki v005:
  `implementation/experiments/results/runs/c674c91e/` (główny przebieg, seedy 62–91), `c674c91e-vizier/`,
  `c674c91e-e1/` (E1, b = 1000, seedy 92–121), `results/retraining/` (K10).
- **Notatki bieżące:** `notes/plans/v006-carryover.md` (**wszystkie zadania przeniesione z v005** — sekcje A–F),
  `notes/literature.md` (stan literatury i luka; historia w `notes/archive/ga_landscape_2026-07_v003-v005.md`).
  `notes/plans/` poza tym jest pusty — miejsce na dokumenty v006.

## Co wiemy z v005 (najważniejsze wyniki)

Narracja artykułu: **badanie empiryczne** P3 w wielokryterialnym łącznym NAS+HPO, prerejestrowane, 27 metod (P3 w 5
formach + 22 inne), JAHS-Bench-201 ×3, NAS-HPO-Bench-II, FCNet ×4, NAS-Bench-201; budżety 50–350, 30 seedów.
- Pozycję P3 wyznacza budżet: przy 50–100 ewaluacjach P3 przegrywa z większością metod (nawet z random search na JAHS),
  bo FIHC zjada budżet; przy 200–350 nie przegrywa z żadnym ramieniem na JAHS CRC i FMN.
- Surogat par (P3Net) nie daje wykrywalnej poprawy: 0/48 istotnych porównań z kanonicznym P3 i wariantami; przy b = 1000
  (E1) surogat obsługuje ~90 % kroków mieszania i nadal 0/12; koszt optymalizatora rośnie z sekund do ~minuty.
- **Q7: P3-eLyMPuS (pusty graf) gorszy od kanonicznego P3 w 33/36 komórek** — odkrywanie zależności kosztuje ewaluacje,
  których przy małych budżetach brakuje. To jest punkt wyjścia v006.
- Retrening punktów kolanowych potwierdza wartości benchmarków z dokładnością ~1 pp.

## v006 — idea (ustalenia z promotorem i autorem)

**P3-eLyMPuS z wiedzą dziedzinową:** eLyMPuS (surogat promotora, `przewozniczek2026lympus`, kod referencyjny
https://github.com/przewooz/OLyMPuS) startuje nie z pustym grafem zależności (VIG), lecz z grafem zasianym wiedzą o NAS+HPO.
Pełne ustalenia: blok „Następna iteracja” w `notes/archive/v005/plans/v005-plan.md` — przeczytaj go w całości.
W skrócie:
- graf to skrót: eLyMPuS nie płaci budżetem za zależności już znane, resztę dalej odkrywa sam (gray-box optimization);
- hipoteza: wiedza ratuje P3-eLyMPuS przy b ≤ 100, gdzie P3 jest najsłabsze;
- wiedza w obie strony: zależności (mieszane razem) i niezależności (np. f2 addytywne → dokładna predykcja bez ewaluacji);
- grafy per typ przestrzeni (komórka NB201 wspólna dla NB201, JAHS ×3, NHB; reguły HPO wspólne; osobny graf FCNet);
  część strukturalną generować z definicji przestrzeni;
- zasady: każda para z uzasadnieniem i źródłem, zamrożona w prerejestracji; **zakaz** wyprowadzania wiedzy z tabel
  benchmarku, na którym testujemy;
- warianty: graf pewny, graf jako hipoteza do weryfikacji, opcjonalnie transfer (graf odkryty na C10 → start na CRC);
  porównanie z pustym grafem;
- baseline'y z rekordów v005 bez przeliczania (te same przestrzenie, budżety 50–350, seedy 62–91, kod `c674c91e`);
  P3-eLyMPuS z pustym grafem przeliczyć tylko, jeśli zmieni się jego kod;
- nazwa: P3-eLyMPuS z wiedzą dziedzinową; do sprawdzenia: czy obecna implementacja eLyMPuS pozwala wystartować z gotowym
  grafem.
- Opcja do rozważenia: NAS-HPO-Bench-II-Plus jako dodatkowa przestrzeń (`v006-carryover.md` E.4).
- Decyzja F1 (czy przeliczyć P3Net-gate z bramką kwantylową) zapada w prerejestracji v006 (`v006-carryover.md` E.1).

## Zadanie 1 — wstępny plan v006

Przeczytaj: pamięć projektu, `notes/plans/v006-carryover.md`, blok „Następna iteracja” w
`notes/archive/v005/plans/v005-plan.md`, strukturę planu v005 (`notes/archive/v005/plans/v005-plan.md` i `v005-todo.md`
— jako wzór etapów: karty źródeł → decyzje → testy niezależne → prerejestracja → przebieg → analizy → tekst → etap D),
audyt `notes/archive/v005/plans/v005-audit-cards.md` (wnioski procesowe) i `notes/literature.md`.

Napisz `notes/plans/v006-plan.md`: etapy v006 z zadaniami, właścicielem (autor / Claude / autor testów / promotor),
szacunkiem kosztu i zależnościami. **Plan musi zawierać wszystkie pozycje z `v006-carryover.md`** (A–F: domknięcie
artykułu, bibliografia, literatura, etap D jako ostatni etap, decyzje E.1–E.5, infrastruktura) — przy każdej zaznacz, czy
wchodzi do v006 i w jakiej formie, albo że autor ma zdecydować. Oddziel jasno to, co dotyczy P3-eLyMPuS z grafem, od
domknięcia artykułu i porządków. Nie zaczynaj implementacji ani liczenia. Na koniec krótko przedstaw plan i zadaj
autorowi pytania o decyzje, których plan wymaga (AskUserQuestion).

## Zadanie 2 — dyskusja i projekt P3-eLyMPuS z grafem (po akceptacji planu)

Rozpocznij projektowanie metodą jak w v005: najpierw zrozumienie, potem karta źródła z decyzjami do podjęcia, dopiero
potem kod. Konkretnie:
1. Przeczytaj kartę eLyMPuS z v005 (`notes/archive/v005/plans/v005-sources/elympus.md`), implementację eLyMPuS w
   `implementation/lib/src/p3net/v005/` (gdzie jest VIG, jak FIHC-eLyMPuS go używa, jak linkage piramidy korzysta z
   VIG — E-4/Z-E7) i — jeśli potrzeba — artykuł promotora (`notes/articles/linkage learn/`). Odpowiedz, czy i jak
   implementacja pozwala zasiać graf przed startem, oraz co znaczy „zależność pewna” vs „hipoteza” w mechanizmie eLyMPuS
   (VIG, listy par, weryfikacja 1/x).
2. Przedstaw autorowi pytania projektowe, po jednym bloku naraz, z opcjami i rekomendacją, np.: format i źródło wiedzy
   (jakie pary dla komórki, dla HPO, architektura↔HPO, f2), reprezentacja niezależności, jak graf trafia do VIG i do
   linkage piramidy, warianty (pewny / hipoteza / transfer / pusty), przestrzenie i budżety, co z F1, jak uniknąć
   wycieku wiedzy z benchmarku testowego, jakie miary (oprócz jakości: zaoszczędzone ewaluacje, trafność listy par —
   tym razem logowane od początku, por. audyt F8).
3. Na tej podstawie zacznij szkic karty `notes/plans/v006-sources/elympus-domain-graph.md` (decyzje D-…, własności W-…
   do testów — każda decyzja i każdy wariant ma własność W) — po decyzjach autora, nie przed nimi.

Zanim zaczniesz Related Work v006, przypomnij autorowi o powtórzeniu przeszukania literatury (Scholar, DBLP) pod nową
tezę — patrz pamięć i `notes/literature.md`, sekcja „Dla v006”.
