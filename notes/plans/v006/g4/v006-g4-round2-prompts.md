# G4 — prompty rundy 2 (2026-11-26)

Każdy blok wklejasz do **tej samej** zakładki, w której sesja działała w rundzie 1 (T1 / T2 = autorzy testów z G3).
Kolejność: T1, T2 i T3 mogą działać równolegle z I1 i I2. Implementujący uruchamiają testy dopiero po rundzie autorów testów.

---

## I1 — implementujący, sesja 1

```
Runda 2 implementacji, sesja 1. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md (odpowiedzi na I1-…) oraz
w notes/plans/v006/g3/v006-interfaces.md §11.4 „Runda G4-1”, a w karcie
notes/plans/v006/v006-sources/elympus-domain-graph.md wpis D-G4b na końcu §14.

Zadania:
1. Wdroż odpowiedzi I1-01–I1-10 i usuń znaczniki # OPEN, które zostały rozstrzygnięte (I1-01: zostaje ValueError).
2. Dopisz według §11.4: źródło "init" (I-L1), run_record(..., functional_key=None) (I-L2), calibration_plan per fold
   (I-L3, D-G4b), save_base_graph / load_base_graph w p3net.v006.graph (I-B4).
3. Zakazy jak w rundzie 1 (testy, v005, configs/, dane instancji docelowych). Nowe niejasności → I1-11 i dalej.
4. Uruchom testy sesji 1 dopiero, gdy autor testów T1 skończy poprawki (zapytaj autora projektu, jeśli nie wiesz).

Na koniec: wynik pytest dla plików sesji 1, nowe pytania, pozostałe # OPEN.
```

---

## I2 — implementujący, sesja 2 (+ G4b)

```
Runda 2 implementacji, sesja 2. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md (odpowiedzi na I2-… i Q3-…),
w notes/plans/v006/g3/v006-interfaces.md §11 w całości (z §11.4), w karcie
notes/plans/v006/v006-sources/nashpobench2plus.md wpis D-N8a na końcu.

Zadania:
1. Wdroż odpowiedzi I2-01–I2-09 i usuń rozstrzygnięte znaczniki # OPEN. Dopisz nhb2plus.functional_key (I-L2).
2. G4b (nowy zakres): p3net.v006.benchmarks.nb201_source (§11.1 + I-B1–I-B3), most
   implementation/experiments/methods/v006_adapter.py (I-C1), nowe pliki configs/methods/v006_*.yaml,
   configs/search_spaces/*_v006.yaml (z polem instance, I-C2) i configs/pipeline/v006.yaml (§11.3).
   W configs/ wolno wyłącznie DODAWAĆ nowe pliki v006; istniejących nie zmieniaj.
   Testy: implementation/lib/tests/v006/level1/test_nb201_source.py, test_v005_ast_frozen.py,
   implementation/experiments/tests/v006/test_v006_pipeline.py — czytaj, uruchamiaj, nie zmieniaj.
3. Bez danych: tablic energii nie buduj (wymaga prawdziwego pickla — osobny krok autora); testy z markerem
   nb201_data mogą być pominięte.
4. Zakazy jak w rundzie 1. Nowe niejasności → I2-10 i dalej.

Na koniec: wynik pytest dla plików sesji 2 i sesji 3 (osobno), nowe pytania, pozostałe # OPEN.
```

---

## T1 — autor testów, sesja 1 (runda 5)

```
Runda 5 testów poziomu 1, sesja 1 (po pierwszej rundzie implementacji). Przeczytaj w
notes/plans/v006/g4/v006-g4-answers.md wiersze oznaczone „→ T1” oraz §11.4 w notes/plans/v006/g3/v006-interfaces.md
(I-L1, I-L2, I-L3, I-B4) i wpis D-G4b na końcu §14 karty grafu.

Zadania:
1. I1-01: testy, które budują ramiona eLyMPuS przez build_method przy shadow ≠ "off", podają shadow_objective
   (13 testów wymienionych w odpowiedzi). Zostaw test, że brak shadow_objective daje ValueError.
2. Dopisz testy: źródło "init" (I-L1), functional_key w run_record (I-L2), calibration_plan per fold z FCNet
   na seedach (2, 3) i c_from dla NHB-II / II-Plus (I-L3, D-G4b), save_base_graph / load_base_graph (I-B4).
3. Nie czytaj kodu implementacji. Niejasności → QUESTIONS_1.md, runda 5.

Na koniec: zmienione i nowe testy, pytania.
```

---

## T2 — autor testów, sesja 2 (runda 5)

```
Runda 5 testów poziomu 1, sesja 2 (po pierwszej rundzie implementacji). Przeczytaj w
notes/plans/v006/g4/v006-g4-answers.md wiersze oznaczone „→ T2” oraz §11.4 (I-L2) w
notes/plans/v006/g3/v006-interfaces.md.

Zadania:
1. I2-02: zwiększ budżet lub przestrzeń w testach W-Q4, W-Q5, W-Q6, W-Q7 tak, żeby strażnik „test byłby pusty”
   nie zadziałał; zachowaj rozróżniającą siłę asercji. Czas pliku < ~1 min.
2. I2-03: dla W-Q11 zbuduj układ, w którym mieszanie tworzy komórkę niepoprawną.
3. I2-08: test_W_N1_space_matches_domains — SearchSpace.n jest property (space.n, nie space.n()).
4. Dopisz test nhb2plus.functional_key (I-L2).
5. Nie czytaj kodu implementacji. Niejasności → QUESTIONS_2.md, runda 5.

Na koniec: zmienione i nowe testy, pytania.
```

---

## T3 — autor testów, sesja 3 (runda 2)

```
Runda 2 testów poziomu 1, sesja 3. Przeczytaj notes/plans/v006/g4/v006-g4-answers.md (sekcja „Autor testów sesji 3”)
i §11.4 w notes/plans/v006/g3/v006-interfaces.md.

Zadania:
1. Dostosuj testy z markerami Q3-01–Q3-11 do odpowiedzi i zdejmij markery. Q3-06: input_resolution = None.
   Q3-05: nats_index obowiązkowy, pole "index_mismatches_vs_nats". Q3-08: most dostaje seed, nie rng.
2. Dodaj implementation/experiments/tests/v006/conftest.py z rejestracją markera needs_clarification.
3. Nie czytaj kodu implementacji (powstaje równolegle). Niejasności → QUESTIONS_3.md, runda 2.

Na koniec: zmienione testy, pytania, potwierdzenie: brak markerów needs_clarification.
```
