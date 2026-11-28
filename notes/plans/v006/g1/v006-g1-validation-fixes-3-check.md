# Kontrola `v006-g1-validation-fixes-3.md` (2026-11-23)

Skróty: `f3:N` = `notes/plans/v006-g1-validation-fixes-3.md`, `rej:N` = `notes/plans/v006/g1/v006-g1-decisions.md`,
`plan:N` = `notes/plans/v006/v006-plan.md`, `f0:N` = `notes/plans/v006/g1/v006-g1-validation-fixes-0.md`. **P⁺** = pary z D > 0 dla danego
celu. **Sparowanie** = dwa ramiona biegną na tym samym seedzie. Niczego poza tym plikiem nie zmieniono. Wszystkie wymagane zmiany czekają na
decyzję autora.

**NIESPRAWDZONE:**
- Korelacja między ramionami i jej skutek dla mocy pochodzą z funkcji syntetycznych. Na benchmarkach nie były mierzone, a kodu v006 jeszcze nie ma.
- Kontrola błędu kierunku ma dowód tylko dla μ₁ ≤ 0. Dla μ₁ > 0 jest wynik numeryczny na siatce.
- Pełnego tekstu Noska nie udało się pobrać, więc treści cytatu nie sprawdziłem.
- Przyczyna zerowych czasów 32 z 90 runów JAHS przy b = 100 nie jest ustalona. Cache to tylko hipoteza, więc koszt podaję jako przedział.
- Koszt II-Plus i oracle na II-Plus pozostają nieznane.
- `m1` i `m4` nie były uruchamiane. Z rekordów v005 czytałem wyłącznie kolumny kosztu.

**Wynik.** Punkty 1–7 przyjmuję, punkt 8 przyjmuję dla Bartza i COCO, a podważam dla strony Noska. FWER jest kontrolowany. Plik ma jednak jeden błąd
blokujący (S1: test zakłada niezależne ramiona, choć ramiona dzielą seed), dwa błędy w algorytmie leniwej dominacji i dziewięć mniejszych sprzeczności lub luk (S2–S10).

## 1. Tabela kontroli

| Punkt | Werdykt | Dowód | Wymagana zmiana |
|---|---|---|---|
| **1.** Y i decyzje globalne tylko z NB201 cifar100 / ImageNet16-120 | **PRZYJMUJĘ** | Oba zbiory nigdy nie są celem (`rej:177-183`). JAHS i FCNet są źródłami i celami w różnych foldach (`rej:177-180`). Kalibracja n już stosuje tę regułę (`rej:145`). [SPR] | (a) `f3:323`: pilotaż s to **≈ 0,08 worker-h, nie ≈ 0,3**. Z tabeli `f0:702-703` część NB201 = 150 + 150 s. (b) Dopisać, że kontrola G1-V9 i tabela kappa czytają D z JAHS / FCNet, więc nie mogą zmienić żadnej decyzji projektu (S9). |
| **2.** Selekcja q\* między G6a i G6b, bez oglądania logu | **PRZYJMUJĘ** | Rozstrzyga `[otwarte]` z `rej:167`: projekt jest zamrożony, zanim powstanie jakikolwiek wynik selekcji. | Reguła „bez oglądania” nie ma własności W (`f3:305`). Dopisać W: przed G6b skrypt selekcji zapisuje log tylko do pliku objętego hashem, a na wyjście podaje q\*, q_r\* i liczbę awarii. Usunąć sprzeczności S5 i S6. |
| **3.** Cele na źródłach NB201 z seedów 62–91 | **PRZYJMUJĘ** | `run_experiment.py:373` tworzy `random.Random(seed)`, a `p3/engine.py:67` losuje z niego pierwszy genotyp. Konstruktor nie zużywa RNG dla `step_evaluator="real"` (`engine.py:52`). Test: pierwszy genotyp kanonicznego P3 i P3-eLyMPuS równy w **200/200** seedów [RACHUNEK]. | Seedy 62–91 na NB201 to **nowe** runy, więc nie obejmuje ich wyjątek „rekordy v005” z `CLAUDE.md`, a `rej:95` mówi „nigdy 62–121” o seedach dev. Zapisać jawny wyjątek: cele kanoniczne, nie ramiona. Ten sam fakt rodzi S1. |
| **4.** Na II-Plus 4 ramiona | **PRZYJMUJĘ** | NKG-zamknięty ma tam G = ∅ (`rej:143, 183`), czyli jest kontrolą q = 0. Rachunek 12 × 9 × 60 + 4 × 60 = 6 720 się zgadza. Plik redukuje z **12** ramion, nie z 11 (`f3:273`). | `rej:166` i G1-V9 wymagają krzywej P4 także dla NKG-zamkniętego. Na II-Plus krzywa P4 ma dotyczyć **tylko KG**. Dopisać krok 10 do listy zmian `f3:663`. Oracle KG na II-Plus: ustalić zbiór par (28 czy 66) i podać koszt. |
| **5.** Liczba krawędzi od P⁺ | **PRZYJMUJĘ** | `f0:266`: „ranking tylko par z D > 0, q = 100 % = wszystkie pary z D > 0”; `rej:136` (iv). | `rej:121` (G1-O13) mówi „liczone od 28 zmierzonych par”. Zastąpić: „od P⁺ wśród 28 par”. Bez tego przy D = 0 dla części par II-Plus ma inny mianownik niż reszta. |
| **6.** „H1 tak, H2 nie” = „wkładu treści grafu nie wykazano” | **PRZYJMUJĘ, plik tego nie stosuje** | Żaden test nie izoluje wyłączenia weryfikacji: NKG i V0 różnią się pakietem (graf, weryfikacja, leniwa dominacja, reguła „VIG pusty”). Teza przyczynowa zostaje w `f3:226` („zysk głównie z wyłączenia weryfikacji”) i `f3:227` („Zysk z wyłączenia weryfikacji”). Tabela 2 × 4 przenoszona do rejestru ma też `f0:611` („Oba rodzaje wiedzy oszczędzają, przez różne mechanizmy”, „Oszczędność daje wiedza o zależnościach (przez rzadszy RLL)”). | `f3:226`: „Treść grafu pomaga względem losowego, a brak grafu jest szybszy od grafu; przyczyn oszczędności pakietu nie rozdzielono”. `f3:227`: „Pakiet oszczędza; wkładu treści grafu nie wykazano; brak grafu jest szybszy od grafu; przyczyn nie rozdzielono”. W `f0:610-613` usunąć wszystkie zdania „oszczędność daje…”, także w kolumnie „H1 nieodrzucona”. |
| **7.** „≈ 35 %” pochodzi z m4 | **PRZYJMUJĘ** | Liczba stoi w review-1 (l. 232-234), a `m4` czyta surowe rekordy `c674c91e` (review-1, l. 383). W f3 nie występuje (0 trafień). | `f3:43` „zależność δ ↔ r od modelu cenzury jest realna” też opiera się na m4. Zastąpić dowodem bez danych: run bez żadnego celu ma miarę 101, którą model A skraca, a model B zostawia, więc przy cenzurze modele dają różne δ. |
| **8.** Bartz, COCO, Nosek = [SPR: PDF poza repozytorium] | **PRZYJMUJĘ: Bartz, COCO. PODWAŻAM: Nosek, s. 9** | **Bartz** (arXiv 2007.03488, s. 22): „It penalizes unsuccessful runs with a multiple of the maximum allowed budget”. **COCO** (arXiv 1605.03560, s. 7): „Runlength-based target values are a novel way to define the target values based on a reference data set”. **Nosek:** Crossref podaje PNAS 115(11), **s. 2600–2606**, czyli 7 stron, więc „s. 9” nie istnieje w wersji czasopisma. | Nosek: podać wersję PDF-u i dosłowny cytat, inaczej NIESPRAWDZONE. COCO: **rozstrzygam `f3:719`**: 1605.03560 to „COCO: Performance Assessment”, a `refs.bib:10-11` to inna praca („A Platform…”, 1603.08785). Potrzebny osobny wpis w `refs.bib` i PDF. Każdy status [SPR: PDF poza repozytorium] powinien mieć cytat dosłowny (`CLAUDE.md` §1). |
| **9.** FWER H1 → Holm(H2, H3) | **FWER: POTWIERDZONE. Kierunek: tylko numerycznie. Model mocy: BŁĘDNY (S1)** | **Domknięcie:** H2 jest odrzucana, gdy p₁ ≤ α, p₂ ≤ α i min(p₂, p₃) ≤ α/2, czyli dokładnie jak w procedurze. **Kierunek:** dla μ₁ = 0 błąd zawiera się w {H1 odrzucona}, więc ≤ α; dla μ₁ < 0 w {z₁ ≥ c}, więc ≤ α/2. Dla μ₁ > 0 maksimum na 3 072 układach μ × ρ ∈ {0,3; 0,5; 0,7} wynosi **0,0500** (Sobol 2²¹). Test w `f3:202` sprawdzał jeden punkt, odległy od najgorszego przypadku. | Zastąpić `f3:202` tym wynikiem i oznaczyć go jako numeryczny. Źródło dla wniosków kierunkowych przy Holmie: wymaga PDF-u. Tabele mocy `f3:204-213` przeliczyć po decyzji S1. |
| **10a.** Leniwa dominacja: f2 weryfikowane, f1 nie, f1 z wpisem | **BŁĄD ALGORYTMU** | Krok 1 (`f3:370`) czyta f1 z pamięci, choć `_compute` dla f2 właśnie ocenił te same genotypy. Przykład na kodzie v005: r1 = +1 (pamięć), r2 = +1, **ruch przyjęty**, a prawdziwe f1 pogarsza się z 0 na 1. Ruch nie jest dominacją, a poprawna wartość była już opłacona. W v005 ten stan nie istnieje, bo `verify` jest jedną flagą na oba cele (`elympus.py:176, 206`). | Decyzja autora (lista, A2). Rekomendacja: weryfikacja **per zmienna, wspólna dla obu celów**. Nie kosztuje dodatkowych ewaluacji porównania, bo oba `_compute` pytają o te same genotypy. Może kosztować dodatkowy RLL. |
| **10b.** f1 z wpisem tylko dla części kandydatów | **BŁĄD LICZNIKA i własności W(i)** | Pominięcie przy trafieniu f1 jest neutralne (`elympus.py:91-93`). Przy G1-O3 wpis może jednak nie mieć wartości jednego kandydata. Przykład: f1 trafia dla v = 1, nie trafia dla v = 2, r2 < 0 dla obu. Licznik (`f3:374`) dodaje **0**, a pominięcie oszczędza **2** ewaluacje. „Licznik = 0 ⇒ historia identyczna” (`f3:383`) jest więc fałszywe jako własność. Empirycznie: 0 różnic w 1 064 runach z licznikiem 0. | Liczyć **per kandydat**: zdarzenie = pominięcie f1 przy braku trafienia f1. W(i): „0 takich zdarzeń ⇒ historia identyczna”. To wynika z `elympus.py:91-93`, bo odczyt bez weryfikacji nie zmienia stanu. |
| **11.** Selekcja, ramiona, runy, koszt | **SELEKCJA I RUNY: ODTWORZONE. KOSZT: przedział** | 6/6 plików CSV **identycznych bajtowo**. k\* ≤ 3 w 33/48, k\* = 1 w 21/48, q = 0 lepsze w 41/48, opcja (b) 15/48. Runy: **6 720**. Koszt: tabela w §2. | `f3:680`: zamiast „≈ 13,8” podać **≈ 13,6–14,7 worker-h** (zegar ≈ 2,3–2,5 h przy 6 workerach; 1,9–2,1 % z 701,6 h). Wniosek o koszcie się nie zmienia. |
| **12.** Nowe sprzeczności | **10 znalezisk, S1 blokuje** | §3 | §3 |

## 2. Przeliczony koszt [RACHUNEK; tor G bez awarii i bez II-Plus]

Średni czas JAHS przy b = 100 (1,835 s) zawiera 32 runy z 90 o czasie < 0,01 s. Pozostałe 58 runów ma średnio 2,846 s. Selekcja może nie korzystać z tego samego
skrótu, więc dolna granica to wartość z pliku, a górna to 0,0305 s/ewaluację.

| Pozycja | f3 | Kontrola (dolna – górna) |
|---|---|---|
| 12 ramion, 9 przestrzeni, b = 350 | 8,89 | 8,89 |
| Selekcja q\* i q_r\* (7 200 runów) | 1,19 | **1,19–1,92** |
| Krzywe P4 (KG + NKG, 6 nowych q, 9 przestrzeni, 30 seedów, b = 100) | ≤ 0,8 | **0,59–0,96** |
| Pomiar cieniowy JAHS | 2,73 | 2,73 |
| Baza JAHS; cele NB201 i Y | 0,15 | 0,15 |
| Pilotaż s na NB201 (w f3 poza sumą) | — | 0,08 |
| **Razem** | **≈ 13,8** | **≈ 13,6–14,7** |

Gdy q_r\* = q\* we wszystkich foldach, ramię losowe liczy się raz i runów jest 6 180 zamiast 6 720.

## 3. Nowe sprzeczności między scalonymi rekomendacjami

| Punkt | Werdykt | Dowód | Wymagana zmiana |
|---|---|---|---|
| **S1.** Test zakłada niezależne ramiona, a ramiona dzielą seed (G1-V1, V11, R2-D1, D9, D10) | **BLOKUJE** | Wszystkie ramiona biegną na seedach 122–181 z tym samym `Random(seed)`. Syntetyk (36 krajobrazów × 30 seedów): korelacja Spearmana miary V0–NKG **0,87**, NKG–losowy **0,84**, NKG–q = 0 **0,67**. Odchylenie z van Elterena przy H0 to **0,48 / 0,45 / 0,77** wartości nominalnej. Model normalny, K = 9, n = 60: tabela niżej. MDE 0,099 i moce z `f3:204-213` zakładają ρ = 0, więc przy ρ > 0 test jest zachowawczy, a moc dla małych efektów niższa. | Decyzja autora (A1). Rekomendacja: **warstwowy test znakowanych rang na parach seedów** oraz bootstrap TOST losujący **seedy wspólnie dla obu ramion**. Porównania z rekordami v005 zostają niesparowane (G1-V11). Źródło testu: wymaga PDF-u. |
| **S2.** Próg k ≥ 3 + remis → mniejsze q + transfer q na NHB | **SPRZECZNOŚĆ** | Przy \|P⁺\| = 15 (NB201) q = 5, 10, 20 dają to samo k = 3, więc remis wybiera q = 5 (`f3:257, 627`). Na NHB (28 par) q = 5 daje k = 3, a q = 20 dałoby k = 6. O liczbie krawędzi na NHB decyduje więc reguła remisu, nie dane. Próg zmniejsza liczbę różnych punktów siatki NB201 z 6 do 4. | Decyzja autora (A3). Rekomendacja: przy równym k przenosić na NHB i II-Plus **największe q z tego plateau**. |
| **S3.** Wzór k przy q = 0 | **BŁĄD ZAPISU** | k = max(⌈q·\|P⁺\|/100⌉, min(3, \|P⁺\|)) (`f3:627`) daje **k = 3 dla q = 0**, a q = 0 ma być kontrolą bez grafu. W z `f3:632` obejmuje tylko q > 0. | Dopisać: „dla q = 0: k = 0; próg tylko dla q > 0”. |
| **S4.** q_r\* „nie czyta bazy” | **SPRZECZNOŚĆ** | `f3:599` zakazuje czytania bazy, a liczba krawędzi k wymaga \|P⁺\| z bazy (`f3:477`). | W: „selekcja q_r\* czyta z bazy wyłącznie \|P⁺\| per cel, bez tożsamości i siły par”. |
| **S5.** Pomiar bazy JAHS przed czy po G6a | **SPRZECZNOŚĆ** | P7 (`f3:154`) przenosi `rej:61` na „po G4, przed G6a”, a `plan:35` i `rej:159` też mają pomiar przed G6. R2-D4 liczy bazy CPU **po** G6a (`f3:296`). | Rekomendacja: wszystkie bazy na instancjach będących celem **po G6a**. Zmienić P7, `plan:35`, `rej:159`. Przed G6a tylko NB201 cifar100 / ImageNet16-120 (kalibracja n, R2-D18). |
| **S6.** Pilotaż treningów przed G6a | **SPRZECZNOŚĆ** | `f3:294` umieszcza go przed G6a, `f3:289` czyta G1-O4 jako „po G6 = po G6a”, a `plan:35` mówi „Treningi GPU — po G6”. | Decyzja autora (A5): jawny wyjątek (kilka treningów, tylko czas) albo pilotaż po G6a. |
| **S7.** Y w hashu G6a, jego cele w G6b | **SPRZECZNOŚĆ** | Y zależy od celów NB201 (`f3:343, 429`), a hash celów jest dopiero w G6b. Zamrożona stała opiera się na niezamrożonych danych. | Hash celów NB201 przenieść do G6a. W G6b zostają cele II-Plus. |
| **S8.** „q osobno dla f1 i f2” | **NIEJEDNOZNACZNE** | P14 (`f3:161`) można czytać jako dwa q, a R2-D2 ma jedno q\* per fold (`f3:257`). Dwa q to 36 kombinacji zamiast 6, czyli **6 × koszt selekcji**. | Zapis: „jedno q\* na fold, stosowane osobno do rankingu f1 i f2”. |
| **S9.** G1-V9 bez reguły wyniku | **LUKA** | Kontrola „NKG-1/x ≈ KG” przechodzi między G6a i G6b (`f3:299`) i czyta D z JAHS / FCNet, a plik nie mówi, co się dzieje przy niezgodności. `CLAUDE.md` §3 wymaga interpretacji każdego wyniku przed danymi. | Dopisać: niezgodność jest raportowana, nie zmienia bazy, q\*, ramion ani hipotez. |
| **S10.** Dowód W(i) nie obejmuje weryfikacji | **LUKA TESTU** | `r3_lazy.py` ustawia `verify = False` na stałe (`f3:1107`), więc 1 080/1 080 nie sprawdza przypadku z punktu 10a. | Do W dopisać przypadki: f1 / f2 weryfikowane osobno i razem, wpis pełny, wpis częściowy. |

**S1, model normalny** (K = 9, n = 60, 2 000 powtórzeń, seed 20261122). Każda para liczb: van Elteren / znakowane rangi.

| ρ między ramionami | Rozmiar testu przy α = 0,05 | Moc, δ = 0,04 | Moc, δ = 0,10 |
|---|---|---|---|
| 0 | 0,048 / 0,047 | 0,197 / 0,197 | 0,808 / 0,811 |
| 0,5 | 0,010 / 0,054 | 0,132 / 0,346 | 0,906 / 0,980 |
| 0,7 | 0,001 / 0,051 | 0,083 / 0,556 | 0,949 / 1,000 |
| 0,85 | 0,000 / 0,048 | 0,026 / 0,821 | 0,991 / 1,000 |

[WNIOSEK] Test sparowany nie traci mocy przy ρ = 0, a przy ρ > 0 zyskuje przy małych efektach, więc jego wybór nie zależy od wyniku pomiaru ρ. To może
zmienić ocenę H2, której moc f3 podaje jako ≈ 0,19. Wielkość zysku na benchmarkach jest NIESPRAWDZONA.

**Trzy najmocniejsze zarzuty recenzenta do tej kontroli.**
1. *„Korelacja 0,87 to artefakt syntetyku.”* Możliwe. Rekomendacja S1 od niej nie zależy, bo przy ρ = 0 oba testy mają tę samą moc.
2. *„Zmiana testu po obejrzeniu mocy to dopasowanie analizy.”* Nie widziano żadnych danych ramion v006, a zmiana zapada przed G6a. Jest jednak zmianą zamkniętej decyzji G1-V1 i wymaga nowego wpisu.
3. *„Przykład 10a to sztuczny stan.”* Stan jest sztuczny tylko jako dane, ale osiągalny przy weryfikacji per (zmienna, cel). Częstości na benchmarkach nie znamy, a błąd logiki nie zależy od częstości.

## 4. Odtworzenie

Skrypty leżą poza repozytorium: `C:\Users\jedrz\AppData\Local\Temp\claude\301b028574f597c5\780a3267-3935-4259-b2a5-5a8fc7e0c520\scratchpad\c3`. Wymagają `mech_sim.py`, `qsel_lib.py`, `r3_lazy.py`, `r3_opt.py`, `r3_opt_an.py` (treść: `f3` §8 i Załącznik A review-2) oraz `mech.csv`. Środowisko: `PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1`, seed 20261122. Łączny czas: kilka minut CPU.

```
for P in 45 28 15; do for R in A B; do python r3_opt.py $P $R r3o_${P}_$R.csv; done; done; python r3_opt_an.py   # punkt 11
python dirfwer.py      # punkt 9
python paired.py       # S1
python lazy_check.py   # punkt 10
python cost.py         # punkt 3 (pierwszy genotyp), punkt 11 (koszt)
```

<details><summary>dirfwer.py</summary>

```python
"""Directional FWER of gate H1 -> Holm{H2,H3}. z ~ N(mu,R). Error = rejected claim with wrong sign, or any claim when mu_i=0.
Sobol QMC, seed 20261122. rho = corr(z_i,z_j)."""
import numpy as np, itertools, sys
from scipy.stats import norm, qmc
c1=norm.isf(.025); c2=norm.isf(.0125)
def base(m,seed=20261122):
    return norm.ppf(np.clip(qmc.Sobol(3,scramble=True,seed=seed).random_base2(m),1e-12,1-1e-12))
def err(mu,U,L):
    z=U@L.T+np.asarray(mu)
    a=np.abs(z); s=np.sign(z)
    def wrong(i): return (s[:,i]!=np.sign(mu[i])) if mu[i]!=0 else np.ones(len(z),bool)
    r1=a[:,0]>=c1; gate=z[:,0]>=c1
    lo=a[:,1:].max(1); hi=a[:,1:].min(1)
    first=lo>=c2; both=first&(hi>=c1)
    r2=gate&(((a[:,1]>=a[:,2])&first)|both); r3=gate&(((a[:,2]>=a[:,1])&first)|both)
    return (r1&wrong(0))|(r2&wrong(1))|(r3&wrong(2))
for rho in (.5,.3,.7):
    R=np.full((3,3),rho); np.fill_diagonal(R,1); L=np.linalg.cholesky(R)
    U=base(16)
    g1=[-2,-1,0,.5,1,1.5,2,2.5,3,4,6,10]; g=[-10,-4,-3,-2,-1,-.5,0,.5,1,1.5,2,2.5,3,4,6,10]
    res=[]
    for m in itertools.product(g1,g,g):
        res.append((err(m,U,L).mean(),m))
    res.sort(key=lambda x:-x[0])
    U2=base(21,seed=7)
    top=[(err(m,U2,L).mean(),m) for _,m in res[:12]]
    top.sort(key=lambda x:-x[0])
    print('rho',rho,'grid',len(res),'max(2^21 QMC):',[(round(a,5),m) for a,m in top[:4]])
    # only-nonzero mu (pure directional errors)
    nz=[(a,m) for a,m in res if all(x!=0 for x in m)][:8]
    t=sorted(((err(m,U2,L).mean(),m) for _,m in nz),key=lambda x:-x[0])
    print('   no exact nulls, max:',[(round(a,5),m) for a,m in t[:2]])
    # local refine around boundary: mu1 large, mu2=0, mu3 varied
    r=[(err((10,0,x),U2,L).mean(),x) for x in (0,.25,.5,1,1.5,2,2.5,3,4,6,10)]
    print('   H1 sure, d2=0, mu3 path:',[(x,round(a,5)) for a,x in r])
    r=[(err((x,0,10),U2,L).mean(),x) for x in (.5,1,1.5,2,2.5,3,3.5,4,5,6,10)]
    print('   H3 sure, d2=0, mu1 path:',[(x,round(a,5)) for a,x in r])
```

</details>

<details><summary>paired.py</summary>

```python
"""Arms share the seed. (1) actual null SD of unpaired van Elteren z under within-seed label swaps (mech.csv, synthetic);
(2) Gaussian model: size/power, unpaired van Elteren vs stratified signed-rank, K=9, n=60. Seed 20261122."""
import numpy as np
import pandas as pd
from scipy.stats import norm, rankdata

rng = np.random.default_rng(20261122)
d = pd.read_csv('mech.csv')
P = d.pivot_table(index=['land', 'seed'], columns='arm', values='m')


def zu(a, b):  # a, b: (S, K, n); positive = a smaller (better)
    x = np.concatenate([a, b], 2)
    r = rankdata(x, axis=2)
    n = a.shape[2]
    N = 2 * n
    T = n * (N + 1) / 2 - r[:, :, :n].sum(2)
    v = n * n / (N * (N - 1)) * (r.var(2, ddof=0) * N)
    return T.sum(1) / np.sqrt(v.sum(1))


def zp(a, b):
    D = b - a
    s = np.sign(D)
    R = np.zeros(D.shape)
    for i in range(D.shape[0]):
        for k in range(D.shape[1]):
            nz = D[i, k] != 0
            R[i, k, nz] = rankdata(np.abs(D[i, k, nz]))
    W = (s * R).sum(2)
    V = (R ** 2).sum(2)
    return W.sum(1) / np.sqrt(V.sum(1))


print('A. synthetic, 36 landscapes x 30 seeds; SD of nominal z under within-seed swaps (independent arms = 1)')
for name, a, b in (('H1 NKG_true vs V0', 'NKG_true', 'V0'), ('H2 NKG_true vs random', 'NKG_true', 'NKG_rand'),
                   ('H3 NKG_true vs q=0', 'NKG_true', 'NKG_q0')):
    A = P[a].unstack().values
    B = P[b].unstack().values
    S = 3000
    fl = rng.random((S, 36, 30)) < .5
    x = np.where(fl, B[None], A[None])
    y = np.where(fl, A[None], B[None])
    z = zu(x, y)
    print(f'{name}: SD ratio {z.std():.3f}; P(|z|>=1.96 | H0 by swap) {np.mean(np.abs(z) >= 1.96):.5f}; '
          f'observed z unpaired {zu(A[None], B[None])[0]:+.2f}, paired {zp(A[None], B[None])[0]:+.2f}; share equal {np.mean(A == B):.3f}')

print('B. Gaussian model K=9, n=60, 2000 reps: rho | size unp/paired | power d=.04 unp/paired | d=.10 unp/paired')
mu = lambda e: np.sqrt(2) * norm.ppf((e + 1) / 2)
for rho in (0, .5, .7, .85):
    res = []
    for e in (0, .04, .10):
        Z = rng.normal(size=(2000, 9, 60))
        a = np.sqrt(rho) * Z + np.sqrt(1 - rho) * rng.normal(size=Z.shape)
        b = np.sqrt(rho) * Z + np.sqrt(1 - rho) * rng.normal(size=Z.shape) + mu(e)
        u, p = zu(a, b), zp(a, b)
        res += [np.mean(np.abs(u) >= 1.96) if e == 0 else np.mean(u >= 1.96),
                np.mean(np.abs(p) >= 1.96) if e == 0 else np.mean(p >= 1.96)]
    print(rho, ' | '.join(f'{res[i]:.3f}/{res[i + 1]:.3f}' for i in (0, 2, 4)))
```

</details>

<details><summary>lazy_check.py</summary>

```python
"""R2-D7 rule: cases with verification and with partial f1 entries. v005 ELyMPuS read-only, G1-O3 semantics."""
import random
import sys

sys.path.insert(0, 'c:/Workspace/Uczelnia/p3net_gecco2027/implementation/lib/src')
src = open('r3_lazy.py', encoding='utf-8').read().split('for scen in')[0]
src = src.replace("skipped += 1", "skipped += 1; st['S'] += 1")
src = src.replace("if lazy and skipped and not asked and no_f1:",
                  "if lazy and skipped and not asked: st['SA'] += 1\n        if lazy and skipped and not asked and no_f1:")
src = src.replace("st = dict(A=0, B=0,", "st = dict(S=0, SA=0, A=0, B=0,")
src = src.replace("return H, st['A'], st['B']", "return H, st['A'], st['B'], st['S'], st['SA']")
src = src.replace("len(cache) < 100", "len(cache) < BUD")
BUD = 100
exec(src)
import numpy as np


def f2_noties(li):
    r = np.random.default_rng(li)
    c = [r.uniform(size=k) for k in DOM]
    return lambda v: float(sum(c[i][o] for i, o in enumerate(v)))


print('1. how often the rule fired in the runs behind W(i), b=100')
for scen in ('JAHS', 'NOTIES'):
    for gname in ('G empty', 'G true'):
        n = a0 = eq = S = SA = 0
        for li in range(36):
            L = Land(20261122 + li, [.1, .3, .6][li % 3], [0, .3][(li // 3) % 2])
            f2 = (lambda v: float(sum(W[o] for o in v[:6]))) if scen == 'JAHS' else f2_noties(li)
            G = [] if gname == 'G empty' else L.E
            for s in range(10):
                H1, a, b, x, y = run(L, f2, 5000 + s, True, G)
                H0, *_ = run(L, f2, 5000 + s, False, G)
                n += 1
                S += x > 0
                SA += y > 0
                if a == 0:
                    a0 += 1
                    eq += H1 == H0
        print(f'{scen} {gname}: runs {n}; >=1 skip {S}; >=1 whole-variable skip {SA}; counter=0 {a0}; identical among them {eq}')

print('2. f2 verified, f1 not, f1 has a stale entry')
F1 = {(0, 0): 1., (1, 0): 0., (0, 1): 0., (1, 1): 1.}
F2 = {(0, 0): 1., (1, 0): 0., (0, 1): 1., (1, 1): 0.}
rg = random.Random(0)
e1, e2 = ELyMPuS([2, 2], rg), ELyMPuS([2, 2], rg)
log = []


def drive(g, F):
    try:
        y = next(g)
        while True:
            log.append(tuple(y.values))
            y = g.send(F[tuple(y.values)])
    except StopIteration as s:
        return s.value


x0 = Genotype(values=(0, 0))
drive(e1._pc_gen(x0, 0, 1, False), F1)
drive(e2._pc_gen(x0, 0, 1, False), F2)
log.clear()
x = Genotype(values=(0, 1))
r1 = drive(e1._pc_gen(x, 0, 1, False), F1)
r2 = drive(e2._pc_gen(x, 0, 1, True), F2)
print('r1 from memory', r1, '| r2 verified', r2, '| move accepted', r1 >= 0 and r2 >= 0 and (r1 > 0 or r2 > 0),
      '| evaluated in this step', log, '| true f1: x', F1[(0, 1)], 'candidate', F1[(1, 1)],
      '| candidate truly dominates:', F1[(1, 1)] <= F1[(0, 1)] and F2[(1, 1)] <= F2[(0, 1)])

print('3. f1 entry hits only one candidate (G1-O3)')
dom = [3, 2, 2]
ok3 = lambda t: not (t[0] == 2 and t[1] == 0)
f1v = lambda t: float(t[0] + .1 * t[2])
f2v = lambda t: float(t[0])
ef1 = _Entry((0, 0, 0), [f1v((v, 0, 0)) if ok3((v, 0, 0)) else None for v in range(3)])
ef2 = _Entry((0, 1, 0), [f2v((v, 1, 0)) for v in range(3)])
xv = (0, 1, 1)
cache = {(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0), (2, 1, 0), xv}
hit = {v: ef1.f[xv[0]] is not None and ef1.f[v] is not None for v in (1, 2)}
r2s = {v: _sign(ef2.f[xv[0]] - ef2.f[v]) for v in (1, 2)}
need = [(v, 1, 1) for v in range(3) if (v, 1, 1) not in cache]
print('f1 hit per candidate', hit, '| r2 per candidate', r2s, '| counter in r3_lazy.py adds', 0 if any(hit.values()) else len(need),
      '| evaluations avoided by skipping f1 for v=2:', len(need), need)

print('4. W(i) search: G true, f2 without ties, b in 15/25/40')
tot = hits = 0
ex = None
for BUD in (15, 25, 40):
    for li in range(36):
        L = Land(20261122 + li, [.1, .3, .6][li % 3], 0)
        f2 = f2_noties(li)
        for s in range(10):
            H1, a_, b_, x_, y_ = run(L, f2, 5000 + s, True, L.E)
            H0, *_ = run(L, f2, 5000 + s, False, L.E)
            if a_ == 0:
                tot += 1
                if H1 != H0:
                    hits += 1
                    ex = ex or (BUD, li, s, x_, y_)
print('runs with counter 0:', tot, '| history differs from no-lazy:', hits, '| first (b, landscape, seed, skips, whole-var skips):', ex)
```

</details>

<details><summary>cost.py</summary>

```python
"""Cost recount from cost columns only (method, space, budget, seed, wall_seconds); first genotype per seed."""
import random
import sys

import pandas as pd

sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, 'c:/Workspace/Uczelnia/p3net_gecco2027/implementation/lib/src')
from mech_sim import SPACE, P3Engine, P3ELyMPuS, RunState

u = ['method', 'space', 'budget', 'seed', 'wall_seconds']
d = pd.read_csv('c:/Workspace/Uczelnia/p3net_gecco2027/implementation/experiments/results/runs/c674c91e/analysis/per_run.csv', usecols=u)
m = d[d.method == 'v005_p3_elympus']
j = m[m.space.str.startswith('jahs')]
print('near-zero wall (<0.01 s) by JAHS space and budget:')
print(j.assign(z=j.wall_seconds < .01).groupby(['space', 'budget']).z.sum().unstack().to_string())
e = j[j.budget == 100]
nz = e[e.wall_seconds >= .01].wall_seconds
print('JAHS b=100: mean all %.3f; n nonzero %d, mean nonzero %.3f, median %.3f, IQR %.3f-%.3f' % (e.wall_seconds.mean(), len(nz), nz.mean(), nz.median(), nz.quantile(.25), nz.quantile(.75)))
nb = m[(m.space == 'nas_bench_201_v005') & (m.budget == 100)].wall_seconds.mean()
fc = m[m.space.str.startswith('fcnet') & (m.budget == 100)].wall_seconds.mean()
nh = m[(m.space == 'nas_hpo_bench_ii_v005') & (m.budget == 100)].wall_seconds.mean()
print('b=100 mean s/run: NB201 %.3f FCNet %.3f NHB %.3f' % (nb, fc, nh))
for name, js in (('file (mean incl. near-zero)', e.wall_seconds.mean()), ('nonzero mean', nz.mean()), ('0.0305 s/eval', 3.05)):
    per_q = 180 * js + 60 * nb + 360 * fc
    sel1 = 6 * per_q / 3600
    p4 = (2 * 6 * 3 * 30 * js + 2 * 6 * 30 * nb + 2 * 6 * 4 * 30 * fc + 2 * 6 * 30 * nh) / 3600
    tot = 8.89 + 2 * sel1 + p4 + 2.73 + .13 + .02
    print(f'{name}: JAHS s/run {js:.3f}; one selection {sel1:.3f}; two {2 * sel1:.3f}; P4 (KG+NKG, 6 new q, 9 spaces, 30 seeds, b=100) {p4:.3f}; total {tot:.2f}; clock@6 {tot / 6:.2f}; share of 701.6 h {100 * tot / 701.6:.2f}%')
print('arms x runs:', 12 * 9 * 60 + 4 * 60, '| if q_r*=q* in all folds:', 11 * 9 * 60 + 4 * 60)

same = 0
for s in range(1, 201):
    a = P3Engine(SPACE, 100, random.Random(s), step_evaluator='real').propose(RunState())[0].values
    b = P3ELyMPuS(SPACE, 100, random.Random(s)).propose(RunState())[0].values
    same += a == b
print('first genotype equal, canonical P3 vs P3-eLyMPuS, seeds 1-200:', same, '/ 200')
```

</details>

## 5. Sprawy do rozstrzygnięcia przez autora

1. **A1 (blokuje, S1).** Test przy wspólnych seedach: (a) warstwowe znakowane rangi na parach seedów i wspólny bootstrap TOST [rekomendacja]; (b) osobne seedy dla każdego ramienia, van Elteren bez zmian, moc jak dziś; (c) bez zmian, z ujawnieniem zachowawczości. Dotyczy zamkniętej G1-V1.
2. **A2 (punkt 10a).** Zakres weryfikacji w NKG-1/x: (a) per zmienna, wspólnie dla obu celów [rekomendacja]; (b) per (zmienna, cel), ale cel bez weryfikacji czyta świeże wartości, gdy `_compute` już je policzył; (c) per (zmienna, cel) bez zmian, z przyjęciem ruchów niedominujących.
3. **A3 (S2).** Transfer q przy progu k ≥ 3: (a) największe q z plateau [rekomendacja]; (b) przenosić udział k\*/\|P⁺\|; (c) bez progu (R2-D21 (a)).
4. **A4 (S5).** Bazy JAHS i FCNet liczone po G6a [rekomendacja] czy przed G6a jako wyjątek z `plan:35`.
5. **A5 (S6).** Pilotaż kilku treningów GPU: jawny wyjątek przed G6a czy po G6a.
6. **A6 (punkt 8).** Nosek: która wersja PDF-u i jaki dosłowny cytat stoi za „s. 9”. COCO: dodać 1605.03560 do `refs.bib` i ustalić, którą pracę cytuje G1-V2.
7. **A7 (punkt 4).** Oracle KG na II-Plus: 28 czy 66 par.
8. **Bez wyboru, do zatwierdzenia jednym ruchem:** poprawki z punktów 1–7, 9, 10b, 11 oraz S3, S4, S7, S8, S9, S10.
