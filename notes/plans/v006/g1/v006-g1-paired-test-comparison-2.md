# v006 G1: porównanie testów dla A1, część 2

Data: 2026-11-23. Status: **wszystko [otwarte]**, nic nie wdrożono. Uzupełnia `v006-g1-paired-test-comparison.md` i sprawę A1 z `v006-g1-validation-fixes-4.md:742-811`.

**WSZYSTKIE WYNIKI SĄ SYNTETYCZNE** (model kopuły normalnej, `mech.csv`, `mech_sim`). Nie czytano instancji docelowych ani rekordów v005.

## 0. Czego ten raport nie zawiera

**Rachunek zatrzymano na limicie ≈ 29 CPU-min, zgodnie z poleceniem.** Niepoliczone zostały:

| Element | Stan | Znaczenie |
|---|---|---|
| Siatka testów (A) i (B) | 501 z 525 komórek; brak 24 komórek ρ = 0,95 z remisami 90–95% | wynik reguły się nie zmieni (§2), mogą dojść nowe miejsca awarii |
| Rozmiar przy zamianach na `mech.csv` | **niepoliczony** | zlecony, brak |
| Warstwy o różnych ρ, σ i remisach | **niepoliczone** | zlecone, brak |
| Kontrola komórek z przekroczeniem | 9 z 10; brak komórki ρ = 0,95, σ = 1, remisy 0 | (B) miało tam 0,065 |
| TOST, 10 warstw | 68 ze 145 wierszy; **brak ρ = 0,85 i 0,95 oraz ρ = 0,7 przy remisach ≥ 50%** | **KG–V0 ma ρ ≈ 0,945, więc najważniejszy zakres nie jest policzony** |

**Dokończenie kosztuje ≈ 9 CPU-min [SZACUNEK z tempa tego przebiegu]:** TOST ≈ 290 s, reszta siatki ≈ 65 s, warstwy ≈ 80 s, `mech.csv` ≈ 50 s, kontrola ≈ 15 s. Wyniki nie wchodzą do artykułu. Nie uruchomiłem tego, bo przekroczyłoby limit 30 min.

**Inne NIESPRAWDZONE:**
- Wartości ρ, remisów i σ na benchmarkach v006.
- Treść wszystkich źródeł z §5. Dane bibliograficzne pochodzą z wyszukiwarki.
- Zgodność wzoru wariancji T-δ z A1 ze wzorem z literatury.

## 1. Wynik

1. **Reguła nie wybiera żadnej procedury (krok 4).** W kroku 1 odpadają obie: (A) przekracza próg rozmiaru 0,0638 w 3 ze 167 policzonych komórek, a (B) w 10 ze 167. Brakujące komórki nie mogą tego cofnąć.
2. **Odrzucenie (A) jest zgodne z szumem MC, odrzucenie (B) częściowo nie.** Procedura o dokładnym rozmiarze 0,05 przekracza ten próg średnio w 4,75 ze 167 komórek. Po przeliczeniu na niezależnym seedzie (R = 4 000) (A) nie przekracza progu w żadnej z 9 komórek, a (B) w 2, z maksimum 0,0635 przy ρ = 0,95, σ = 2 i 30% remisów.
3. **Algorytm A1 ma błąd w przypadku brzegowym.** Przy pełnym rozdzieleniu ramion T = 1 i SE = 0, więc A1 daje z = 0 i p = 1, czyli brak różnicy przy największym możliwym efekcie. W siatce SE = 0 nie wystąpiło ani razu.
4. **KG–V0 na syntetyku:** ρ = 0,945, identyczna miara w 43% par, identyczna historia ewaluacji w 0% seedów (mediana po 36 krajobrazach).
5. **Werdykt „equivalent” może powstać mechanicznie.** Gdy udział par z identyczną miarą wynosi s, zawsze |δ| ≤ 1 − s². Przy s ≥ 0,924 δ nie może osiągnąć m = 0,147. Na syntetyku KG nie zbliża się do tego progu.

## 2. Testy (A) i (B)

**Procedury.** Obie: dwustronnie, α = 0,05, K = 9, n = 60, seed 20261122.
- **(A) T-δ:** algorytm z A1 (`fixes-4:746-750`), rozkład normalny.
- **(B) permutacja studentyzowana:** to samo z = T/SE, 1 999 zamian ramion w obrębie seeda, niezależnie między seedami i warstwami, SE liczone od nowa w każdej permutacji. p = (1 + #{|z\*| ≥ |z|}) / 2 000.

**Reguła dla SE = 0 w (B) [propozycja, otwarte].**
- Dane: T = 0 daje z = 0 i p = 1. T ≠ 0 daje z = ±∞.
- Permutacja: T\* = 0 daje z\* = 0. T\* ≠ 0 daje z\* = ±∞, a takie z\* liczy się jako |z\*| ≥ |z|.
- Pełne rozdzielenie daje więc małe p, a nie p = 1. Sprawdzono na przypadku brzegowym.

**Dane.** Latentna para o korelacji ρ, oceniane ramię ma odchylenie σ, przesunięcie ±μ/2, miara 1–100, cenzura 101 (10,8%). Z prawdopodobieństwem τ para ma identyczną miarę. τ i μ dobrano tak, by łączny udział remisów i populacyjne δ były równe zadanym.

**Dokładność.** Implementacja zgadza się z rachunkiem bezpośrednim (błąd 3·10⁻⁸ na 200 zamianach). Wczesne przerwanie permutacji przy 100 przekroczeniach nie zmienia decyzji (40/40).

| δ | Zbiory na komórkę | Błąd MC |
|---|---|---|
| 0 | 1 000 | 0,0069 przy rozmiarze 0,05 |
| 0,04, ρ > 0 | 500 | ≤ 0,022 |
| 0,04, ρ = 0 oraz 0,10 | 100 | ≤ 0,05 |

**Komórki niemożliwe.**
- **δ nieosiągalne:** 20 policzonych komórek z δ = 0,10 i remisami 95%, bo granica 1 − 0,95² = 0,0975 < 0,10. Nie uruchamiano ich.
- **Remisy poniżej naturalnej podłogi:** 100 komórek. Miara dyskretna z cenzurą ma remisy także bez wymuszenia. Faktyczny udział przy σ = 1 i δ = 0: 1,9% (ρ = 0), 4,9% (0,5), 6,9% (0,7), 9,4% (0,85), 13,1% (0,95). Te komórki policzono z faktycznym udziałem.
- W pozostałych komórkach faktyczny udział różni się od zadanego o ≤ 0,007.

**Rozmiar przy δ = 0** (167 komórek, R = 1 000, próg reguły 0,05 + 2 · 0,0069 = 0,0638):

| | Min | Mediana | Maks. | Komórki powyżej progu |
|---|---|---|---|---|
| (A) | 0,019 | 0,045 | 0,066 | **3** |
| (B) | 0,036 | 0,051 | 0,072 | **10** |

Dla procedury o dokładnym rozmiarze P(≥ 3 przekroczeń) = 0,856, a P(≥ 10) = 0,022 [MÓJ RACHUNEK, rozkład dwumianowy]. Przy tylu komórkach próg 2 błędów MC odrzuca także procedurę poprawną z prawdopodobieństwem 0,992.

**Gdzie zawodzą** (pierwszy przebieg R = 1 000 → niezależna kontrola R = 4 000, próg kontroli 0,0569):

| ρ | Remisy | σ | (A) | (B) |
|---|---|---|---|---|
| 0 | 30% | 1,3 | **0,064** → 0,054 | **0,064** → 0,054 |
| 0,5 | 10% | 1,3 | 0,060 → 0,051 | **0,066** → 0,056 |
| 0,5 | 30% | 1 | 0,060 → 0,046 | **0,065** → 0,051 |
| 0,5 | 95% | 1 | 0,061 → 0,046 | **0,067** → 0,054 |
| 0,7 | 30% | 1,3 | **0,066** → 0,050 | **0,067** → 0,052 |
| 0,85 | 90% | 1,5 | 0,054 → 0,046 | **0,069** → 0,051 |
| 0,95 | 13% (cel 0) | 2 | 0,057 → 0,047 | **0,066** → 0,056 |
| 0,95 | 12% (cel 10) | 2 | **0,064** → 0,050 | **0,072** → **0,058** |
| 0,95 | 30% | 2 | 0,056 → 0,054 | **0,072** → **0,064** |
| 0,95 | 13% (cel 0) | 1 | 0,049, bez kontroli | **0,065**, bez kontroli |

Pogrubienie oznacza przekroczenie progu danego przebiegu. **Kontrola jest diagnostyką spoza reguły i jej wyniku nie zmienia.** [MÓJ WNIOSEK] Prawdziwa inflacja (B) jest prawdopodobna tylko przy ρ = 0,95 i σ = 2. Dla (A) nie ma jej śladu w kontroli.

**Moc przy δ = 0,04, ρ > 0** (132 komórki, R = 500; dane tylko informacyjne, bo reguła zatrzymała się na kroku 1 i 4):

| | Minimum | Komórka minimum | Średnia | Największa różnica \|A − B\| |
|---|---|---|---|---|
| (A) | 0,242 | ρ = 0,5, σ = 2, remisy 10% | 0,764 | 0,044 |
| (B) | 0,240 | ta sama | 0,772 | |

Mediana mocy (A) / (B): 0,522 / 0,530 przy ρ = 0,5, 0,696 / 0,704 przy 0,7, 0,900 / 0,910 przy 0,85 i 0,992 / 0,994 przy 0,95.

## 3. TOST KG vs V0

**Symulacja KG.** KG = P3-eLyMPuS z krawędziami grafu w VIG od startu i weryfikacją 1/x (G1-T3). V0 = pusty graf. b = 100, 36 krajobrazów × 30 seedów, te same krajobrazy i cele co `mech.csv`. V0 odtwarza `mech.csv` w 1 080 z 1 080 runów. KG dostaje prawdziwy graf f1. Wariant z połową krawędzi to dodatkowa kontrola. Symulacja nie ma leniwej dominacji, tak jak `mech_sim`.

| Wielkość (mediana po 36 krajobrazach, IQR) | KG pełny graf | KG połowa krawędzi |
|---|---|---|
| Spearman ρ miary KG–V0 | **0,945** (0,933–0,969) | 0,968 (0,952–0,977) |
| Udział par z identyczną miarą | **0,433** (0,333–0,500) | 0,500 (0,458–0,633) |
| Udział seedów z identyczną historią ewaluacji | **0,000** (0,000–0,000) | 0,033 (0,000–0,133) |
| δ Cliffa, dodatnie = KG szybszy | 0,137 (0,111–0,192) | 0,092 (0,057–0,136) |
| Surowa różnica miary, ewaluacje | 2,4 (0–5) | 0 (0–2) |

Identyczna miara nie oznacza tu identycznego przebiegu. 43% par ma tę samą miarę, choć historie niemal nigdy nie są takie same. Miara 1–101 ma mało wartości i cenzurę.

**TOST, 10 warstw, m = 0,147, wspólny bootstrap, 4 000 powtórzeń.** R = 150 na komórkę dla δ < m (błąd MC ≤ 0,041) i R = 500 dla δ = m (0,0097 przy 0,05). Pokazano tylko policzone komórki.

| ρ | Remisy | P(eq), δ = 0 | δ = 0,05 | δ = 0,10 | **Fałszywa równoważność, δ = 0,147** | Szerokość CI, δ = 0 |
|---|---|---|---|---|---|---|
| 0 | 0% | 0,993 | 0,887 | 0,333 | 0,048 | 0,110 |
| 0 | 30% | 1,000 | 0,947 | 0,487 | 0,042 | 0,093 |
| 0 | 50% | 1,000 | 0,980 | 0,700 | 0,058 | 0,079 |
| 0 | 70% | 1,000 | 1,000 | 0,840 | 0,038 | 0,061 |
| 0 | 90% | 1,000 | 1,000 | 0,940 | **0,070** | 0,036 |
| 0 | 95% | 1,000 | 1,000 | niemożliwe | niemożliwe | 0,025 |
| 0,5 | 0% | 1,000 | 0,953 | 0,613 | 0,050 | 0,081 |
| 0,5 | 30% | 1,000 | 1,000 | 0,733 | 0,044 | 0,070 |
| 0,5 | 50% | 1,000 | 1,000 | 0,860 | 0,044 | 0,059 |
| 0,5 | 70% | 1,000 | 1,000 | 0,907 | 0,064 | 0,046 |
| 0,5 | 90% | 1,000 | 1,000 | 0,973 | **0,082** | 0,026 |
| 0,5 | 95% | 1,000 | 1,000 | niemożliwe | niemożliwe | 0,018 |
| 0,7 | 0% | 1,000 | 1,000 | 0,767 | 0,030 | 0,065 |
| 0,7 | 30% | 1,000 | 1,000 | 0,800 | 0,038 | 0,057 |

Pogrubione wartości przekraczają 0,05 + 2 błędy MC = 0,0694. Przy 90% remisów fałszywa równoważność jest więc prawdopodobnie zawyżona. Dla 4 pozostałych poziomów remisów przy ρ = 0,7 oraz dla ρ ≥ 0,85 wyników nie ma.

**Czy werdykt może powstać mechanicznie: tak, przy bardzo dużym udziale identycznych par.**

*Własność [MÓJ RACHUNEK].* Niech s oznacza udział par z identyczną miarą w warstwie. Dla dwóch takich par i, j składniki δ znoszą się: sign(v_j − v_i) + sign(v_i − v_j) = 0. Te pary stanowią s² wszystkich porównań, więc **|δ̂_k| ≤ 1 − s²**. Sprawdzono na policzonych komórkach TOST: 0 naruszeń.

Konsekwencje dla m = 0,147:
- Przy s ≥ √(1 − 0,147) ≈ **0,924** w każdej warstwie δ < m z konstrukcji. Równoważności nie da się wtedy obalić żadnymi danymi, a „equivalent” mówi tylko, że ramiona rzadko się różnią.
- Dla średniej z warstw warunek brzmi: średnia z (1 − s_k²) < 0,147.
- Bootstrap losuje s na nowo, więc granica dla CI jest przybliżona. Przy 95% remisów P(eq) wyniosło 1,000 dla każdego policzonego δ, a szerokość CI 0,018–0,035.

Na syntetyku granica nie jest aktywna dla pełnego KG: 0 z 36 krajobrazów ma 1 − s² < 0,147, największe s to 0,667. Dla KG z połową krawędzi są takie 2 z 36. Na benchmarkach: NIESPRAWDZONE.

**Opcje raportowania takiego przypadku (bez rozstrzygania):**

| Opcja | Treść | Plus | Minus |
|---|---|---|---|
| R1 | Przy każdym TOST podać s, udział identycznych historii i granicę 1 − s̄² | nic nie zmienia w teście | czytelnik sam ocenia werdykt |
| R2 | Nowy werdykt „mechanically equivalent”, gdy średnia (1 − s_k²) < m | wprost blokuje pusty wniosek | dodatkowa reguła w prerejestracji |
| R3 | Próg ostrzejszy: osobna etykieta już przy średniej (1 − s_k²) < 2m | obejmuje też strefę z zawyżonym błędem przy 90% remisów | stała 2 nie ma źródła |
| R4 | Obok δ podać δ i CI tylko dla par z różną miarą | pokazuje wielkość różnicy, gdy się różnią | inna wielkość, warunkowanie na wyniku, tylko opisowo |
| R5 | Obok δ podać surową różnicę w ewaluacjach | zgodne z wymogiem raportowania efektu | nie usuwa problemu werdyktu |

## 4. Trzy najmocniejsze zarzuty recenzenta

1. *„Siatka jest za słaba, by rozstrzygać o rozmiarze.”* Zarzut trafny przy R = 1 000. Dlatego wynik to „reguła nie wybiera”, a nie „obie procedury są złe”. Kontrola R = 4 000 objęła tylko komórki z przekroczeniem.
2. *„T-δ i TOST oparto na syntetyku, który nie przypomina benchmarków.”* Tak. Syntetyk KG daje ρ ≈ 0,945, a tego zakresu TOST nie policzono.
3. *„Identyczna miara to artefakt definicji miary.”* Częściowo tak: 43% remisów przy 0% identycznych historii. Dlatego R1 rozdziela oba pojęcia.

## 5. Źródła

Żadna pozycja nie ma PDF-u w `notes/articles` ani wpisu w `refs.bib`. **Wszystkie: wymaga PDF-u, NIESPRAWDZONE, dane bibliograficzne ze źródła wtórnego (wyszukiwarka). Pełnych tekstów nie czytałem.**

| Do czego | Praca | Dane |
|---|---|---|
| **Studentyzowana permutacja dla par i efektu względnego**, najbliżej (B) | Konietschke, Pauly, *A studentized permutation test for the nonparametric Behrens-Fisher problem in paired data* | Electron. J. Statist. 6 (2012), 1358–1372, doi:10.1214/12-EJS714 |
| Paired Mann–Whitney / efekt względny, najbliżej (A) | Munzel, *Nonparametric methods for paired samples* | Statistica Neerlandica 53(3) (1999), 277–286 |
| Test rangowy dla par | Munzel, Brunner, *An Exact Paired Rank Test* | Biometrical Journal 44 (2002), 584–593 |
| Permutacja studentyzowana przy niewymiennych danych | Janssen, *Studentized permutation tests for non-i.i.d. hypotheses and the generalized Behrens-Fisher problem* | Stat. Probab. Lett. 36(1) (1997), 9–21, doi:10.1016/S0167-7152(97)00043-6 |
| Ogólna teoria | Chung, Romano, *Exact and asymptotically robust permutation tests* | Ann. Statist. 41(2) (2013), 484–507, doi:10.1214/13-AOS1090 |
| Wersja dla dwóch prób niezależnych | Neubert, Brunner, *A studentized permutation test for the non-parametric Behrens-Fisher problem* | Comput. Stat. Data Anal. 51 (2007), 5192–5204, doi:10.1016/j.csda.2006.05.024 |
| Paired t, bootstrap i permutacja | Konietschke, Pauly, *Bootstrapping and permuting paired t-test type statistics* | Stat. Comput. 24 (2014), 283–296, doi:10.1007/s11222-012-9370-4 |

Przed użyciem trzeba przeczytać Konietschke i Pauly (2012) oraz Munzel (1999) i sprawdzić, czy ich estymator wariancji jest tym z A1 (`fixes-4:748`). A1 podaje wzór jako własne wyprowadzenie.

## 6. Sprawy do rozstrzygnięcia przez autora

1. Czy dokończyć brakujące elementy z §0 (≈ 9 CPU-min). Bez nich TOST nie obejmuje zakresu ρ, który ma KG.
2. Jak traktować krok 1 reguły przy ponad 100 komórkach. Próg 2 błędów MC odrzuca poprawną procedurę z prawdopodobieństwem 0,992.
3. Jak poprawić przypadek SE = 0 w A1.
4. Którą opcję raportowania R1–R5 przyjąć dla werdyktu mechanicznego.

## 7. Odtworzenie

Koszt: siatka 1 230 s, kontrola 170 s, TOST 270 s, KG 42 s, testy i pilotaże ≈ 40 s, razem ≈ 29 CPU-min, BLAS na 1 wątku. Kolejność: `python pt2.py check`, `python pt2.py grid 1230`, `python pt2.py confirm 170`, `python pt2.py tost 270`, `python pt2_kg.py`, `python pt2_an.py`. Katalog roboczy poza repozytorium musi zawierać `mech.csv` i `mech_sim.py`.

**SHA-256 wyników częściowych (syntetyczne):**

- `mech.csv`: `bf956106d11a7e8915aa0a2ae0cc6d33a7a568589e182828afc48456ec2b4211`
- `pt2_grid.csv`: `d7e434d509d604de8c51bb64f91dfc0cd1f1646b8478e1e64e7ba986ccf8cd7d`
- `pt2_confirm.csv`: `0301f38c6f22112fa25a75ab37785d5860b7a956de5bd3aaf4c821559a85a3f3`
- `pt2_tost.csv`: `a7b1d30e3716ea10a50da2b449b88bb220a18849e1086982fa436c9e2ed14e48`
- `pt2_kg.csv`: `75a44ba59a877499e673f5be62c81ccec1a0aa0b0f5671db9357a2e804d9dc32`

<details><summary>pt2.py</summary>

```python
"""A1 follow-up. SYNTHETIC ONLY. (A) T-delta normal, (B) studentized within-seed permutation. Seed 20261122.
Usage: pt2.py check | pilot | grid <cap> | tost <cap> | confirm <cap>.  a = evaluated arm; positive = a smaller (faster)."""
import json
import os
import sys
import time

import numpy as np
import pandas as pd
from scipy.optimize import brentq
from scipy.stats import norm

sys.stdout.reconfigure(encoding='utf-8')
SEED, K, N, ALPHA, CENS = 20261122, 9, 60, .05, .108
ZC = norm.ppf(.975)
B_PERM = 1999
RHOS, TIES, SIGMAS, DELTAS = (0, .5, .7, .85, .95), (0, .1, .3, .5, .7, .9, .95), (1, 1.1, 1.3, 1.5, 2), (0, .04, .10)
RS = {0: 3000, .04: 1500, .10: 500}
CAP = 1e9
QC = norm.ppf(np.arange(1, 101) * (1 - CENS) / 100)


def guard():
    if time.process_time() > CAP:
        print(f'STOP: CPU {time.process_time():.0f} > cap {CAP:.0f}', flush=True)
        sys.exit(3)


def pmf(shift, sg):
    F = np.r_[norm.cdf((QC - shift) / sg), 1]
    return np.diff(np.r_[0, F])


def cd(px, py):  # P(X < Y) - P(X > Y)
    Fy = np.cumsum(py)
    return float((px * (1 - Fy)).sum() - (px * (Fy - py)).sum())


def pop(mu, sg, tau):
    A, Bp, H = pmf(-mu / 2, sg), pmf(mu / 2, 1), pmf(0, 1)
    return tau * (1 - tau) * (cd(H, Bp) + cd(A, H)) + (1 - tau) ** 2 * cd(A, Bp)


def solve(d, sg, tau):
    lo, hi = -12., 14.
    if pop(hi, sg, tau) < d or pop(lo, sg, tau) > d:
        return None
    return brentq(lambda u: pop(u, sg, tau) - d, lo, hi, xtol=1e-9)


def disc(L):
    x = np.ceil(norm.cdf(L) * 100 / (1 - CENS))
    return np.clip(x, 1, 101).astype(np.float32)


_cz = np.random.default_rng([SEED, 11]).standard_normal((3, 50000))


def calib(rho, sg, t, d):
    """Mixture weight tau of forced-identical pairs so that total P(a == b) = t, where attainable."""
    tau = t
    status = 'ok'
    mu = solve(d, sg, tau)
    if mu is None:
        tau_try = max(0, t - .02)
        mu = solve(d, sg, tau_try)
        if mu is None:
            return None, None, 'delta_impossible', np.nan
        tau = tau_try
    t0 = 0.
    for _ in range(4):
        z, e1, e2 = _cz
        a = disc(sg * (np.sqrt(rho) * z + np.sqrt(1 - rho) * e1) - mu / 2)
        b = disc(np.sqrt(rho) * z + np.sqrt(1 - rho) * e2 + mu / 2)
        t0 = float((a == b).mean())
        new = max(0., (t - t0) / (1 - t0))
        m2 = solve(d, sg, new)
        if m2 is None:
            return None, None, 'delta_impossible', t0
        tau, mu = new, m2
    if t < t0 - .005:
        status = 'ties_below_floor'
    return tau, mu, status, t0


def gen(g, r, rho, sg, tau, mu, k=K, n=N):
    """rho, sg, tau, mu scalars or arrays of shape (k, 1)."""
    sh = (r, k, n)
    z = g.standard_normal(sh, dtype=np.float32)
    e1 = g.standard_normal(sh, dtype=np.float32)
    e2 = g.standard_normal(sh, dtype=np.float32)
    sr, cr = np.sqrt(rho), np.sqrt(1 - np.asarray(rho))
    la = sg * (sr * z + cr * e1) - np.asarray(mu) / 2
    lh = sr * z + cr * e2
    a, b, h = disc(la), disc(lh + np.asarray(mu) / 2), disc(lh)
    u = g.random(sh) < tau
    return np.where(u, h, a), np.where(u, h, b)


def t_delta(a, b):
    """A1 algorithm. Returns T, SE, z (A1 rule: SE = 0 -> z = 0) and sign matrices for the permutation."""
    n = a.shape[2]
    Sab = np.sign(b[:, :, None, :] - a[:, :, :, None])  # rows a_i, columns b_j
    A, Bm = Sab.mean(3), Sab.mean(2)
    dk = A.mean(2)
    phi = A + Bm - 2 * dk[:, :, None]
    V = (phi.astype(np.float64) ** 2).sum(2) / (n * (n - 1))
    T = dk.astype(np.float64).mean(1)
    SE = np.sqrt(V.sum(1)) / a.shape[1]
    z = np.divide(T, SE, out=np.zeros_like(T), where=SE > 0)
    return T, SE, z, Sab


def perm_b(g, a, b, T, SE, Sab, B=B_PERM, block=250, early=True):
    """Studentized permutation. psi = n(A + B) = e*g + W e for sign vector e. SE* = 0 rule: z* = 0 if T* = 0, else +-inf.
    Stops a dataset once >= 100 exceedances are reached: the decision equals that of the full B."""
    r, k, n = a.shape
    Saa = np.sign(a[:, :, None, :] - a[:, :, :, None])
    Sbb = np.sign(b[:, :, None, :] - b[:, :, :, None])
    Sba = np.sign(a[:, :, None, :] - b[:, :, :, None])
    W = .5 * (Sab - Saa + Sbb - Sba)
    gv = .5 * ((Saa + Sab).sum(3) - (Sba + Sbb).sum(3))
    with np.errstate(divide='ignore', invalid='ignore'):
        zo = np.where(SE > 0, T / SE, np.where(T == 0, 0., np.sign(T) * np.inf))
    cnt = np.zeros(r, int)
    act = np.where(T != 0)[0] if (SE == 0).any() else np.arange(r)
    if (SE == 0).any():
        cnt[(SE == 0) & (T == 0)] = B
    done = 0
    while done < B and len(act):
        P = min(block, B - done)
        sT = np.zeros((len(act), P), np.float64)
        sV = np.zeros((len(act), P), np.float64)
        for s in range(k):
            E = (2 * g.integers(0, 2, (n, P), dtype=np.int8) - 1).astype(np.float32)
            psi = W[act, s] @ E + gv[act, s][:, :, None] * E
            dl = psi.sum(1).astype(np.float64) / (2 * n * n)
            s2 = np.einsum('ijk,ijk->ik', psi, psi).astype(np.float64)  # sum phi^2 = sum psi^2 / n^2 - 4 n delta^2
            sT += dl
            sV += np.maximum(s2 / (n * n) - 4 * n * dl * dl, 0) / (n * (n - 1))
        with np.errstate(divide='ignore', invalid='ignore'):
            zs = np.where(sV > 1e-12, sT / np.sqrt(sV), np.where(np.abs(sT) < 1e-9, 0., np.sign(sT) * np.inf))
        zabs = np.abs(zo[act])
        cnt[act] += (np.abs(zs) >= zabs[:, None] * (1 - 1e-7)).sum(1)
        done += P
        if early:
            act = act[cnt[act] < 100]
    return cnt


def run_cell(idx, rho, sg, tau, mu, R, k=K, n=N, batch=100):
    g = np.random.default_rng([SEED, 21, idx])
    ra = rb = da = db = 0
    tie = 0.
    se0 = 0
    for i in range(0, R, batch):
        m = min(batch, R - i)
        a, b = gen(g, m, rho, sg, tau, mu, k, n)
        T, SE, z, S = t_delta(a, b)
        c = perm_b(g, a, b, T, SE, S)
        rA, rB = np.abs(z) >= ZC, (1 + c) / (B_PERM + 1) <= ALPHA
        ra += rA.sum(); rb += rB.sum(); da += (rA & (T > 0)).sum(); db += (rB & (T > 0)).sum()
        tie += float((a == b).mean()) * m
        se0 += int((SE == 0).sum())
        guard()
    return dict(rej_A=ra / R, rej_B=rb / R, pow_A=da / R, pow_B=db / R, ties_real=tie / R, n_se0=se0, R=R)


def grid_cells():
    cells = []
    for r in RHOS:
        for t in TIES:
            for s in SIGMAS:
                for d in DELTAS:
                    cells.append(dict(kind='grid', rho=r, ties=t, sigma=s, delta=d))
    return cells


HET = {
    'H1 rho': dict(rho=[0, .5, .85] * 3, sigma=[1] * 9, ties=[0] * 9),
    'H2 sigma': dict(rho=[.7] * 9, sigma=[1, 1.3, 2] * 3, ties=[.1] * 9),
    'H3 ties': dict(rho=[.7] * 9, sigma=[1] * 9, ties=[0, .3, .9] * 3),
    'H4 all': dict(rho=[0, .5, .85, .5, .85, 0, .85, 0, .5], sigma=[1, 1.3, 2, 2, 1, 1.3, 1.3, 2, 1], ties=[0, .3, .9, .3, .9, 0, .9, 0, .3]),
}


def het_params(h, d, signs=None):
    p = HET[h]
    taus, mus, st = [], [], []
    for j in range(9):
        dj = d if signs is None else d * signs[j]
        tau, mu, s, _ = calib(p['rho'][j], p['sigma'][j], p['ties'][j], dj)
        if tau is None:
            return None
        taus.append(tau); mus.append(mu); st.append(s)
    f = lambda x: np.array(x, np.float32)[:, None]
    return f(p['rho']), f(p['sigma']), f(taus), f(mus), st


def mech_size(S=10000):
    d = pd.read_csv('mech.csv')
    P = d.pivot_table(index=['land', 'seed'], columns='arm', values='m')
    out = []
    for q, (nm, x, y) in enumerate((('NKG-V0', 'NKG_true', 'V0'), ('NKG-losowy', 'NKG_true', 'NKG_rand'), ('NKG-q0', 'NKG_true', 'NKG_q0'))):
        g = np.random.default_rng([SEED, 31, q])
        Am, Bm = P[x].unstack().values.astype(np.float32), P[y].unstack().values.astype(np.float32)
        ra = rb = 0
        for _ in range(S // 100):
            f = g.random((100, 36, 30)) < .5
            a, b = np.where(f, Bm[None], Am[None]), np.where(f, Am[None], Bm[None])
            T, SE, z, Sx = t_delta(a, b)
            c = perm_b(g, a, b, T, SE, Sx)
            ra += (np.abs(z) >= ZC).sum(); rb += ((1 + c) / (B_PERM + 1) <= ALPHA).sum()
            guard()
        out.append(dict(contrast=nm, S=S, size_A=ra / S, size_B=rb / S))
    return out


def boot_joint(g, a, b, m=.147, B=4000):
    r, k, n = a.shape
    I = g.integers(0, n, (B, k, n))
    off = (np.arange(B * k)[:, None] * n).reshape(B, k, 1)
    c = np.bincount((I + off).ravel(), minlength=B * k * n).reshape(B, k, n).astype(np.float32)
    out = np.zeros((r, 3))
    for i in range(r):
        dd = np.zeros((B, k))
        for s in range(k):
            M = np.sign(b[i, s][None, :] - a[i, s][:, None]).astype(np.float32)
            dd[:, s] = ((c[:, s] @ M) * c[:, s]).sum(1)
        lo, hi = np.quantile(dd.mean(1) / n ** 2, [.05, .95])
        out[i] = hi - lo, float(-m < lo and hi < m), float(lo > 0 or hi < 0)
    return out


def check():
    g = np.random.default_rng([SEED, 1])
    a, b = gen(g, 3, .7, 1.3, .3, .2)
    T, SE, z, S = t_delta(a, b)
    ai, bi = a[0, 0].astype(float), b[0, 0].astype(float)
    Ai = np.array([np.sign(bi - x).mean() for x in ai]); Bi = np.array([np.sign(x - ai).mean() for x in bi])
    d = Ai.mean(); ph = Ai + Bi - 2 * d
    print('stratum 0 delta brute %.8f | V brute %.10f' % (d, (ph ** 2).sum() / (60 * 59)))
    dv = S[0, 0].mean(); A2, B2 = S[0, 0].mean(1), S[0, 0].mean(0)
    print('            matrix %.8f | V %.10f' % (dv, ((A2 + B2 - 2 * dv) ** 2).sum() / (60 * 59)))
    Saa = np.sign(a[:, :, None, :] - a[:, :, :, None]); Sbb = np.sign(b[:, :, None, :] - b[:, :, :, None]); Sba = np.sign(a[:, :, None, :] - b[:, :, :, None])
    W = .5 * (S - Saa + Sbb - Sba); gv = .5 * ((Saa + S).sum(3) - (Sba + Sbb).sum(3))
    bad = 0.
    for tr in range(200):
        e = (2 * g.integers(0, 2, 60) - 1).astype(np.float32)
        x = np.where(e > 0, a[0, 0], b[0, 0]).astype(float); y = np.where(e > 0, b[0, 0], a[0, 0]).astype(float)
        Ax = np.array([np.sign(y - u).mean() for u in x]); Bx = np.array([np.sign(u - x).mean() for u in y])
        psi = W[0, 0] @ e + gv[0, 0] * e
        bad = max(bad, float(np.abs(psi / 60 - (Ax + Bx)).max()))
    print('max |matrix psi - brute A+B| over 200 random swaps: %.2e' % bad)
    a, b = gen(g, 40, .5, 1.3, .3, .1)
    T, SE, z, S = t_delta(a, b)
    c1 = perm_b(np.random.default_rng(3), a, b, T, SE, S, early=True)
    c2 = perm_b(np.random.default_rng(3), a, b, T, SE, S, early=False)
    print('early-stop decisions equal full-B decisions:', int(((c1 <= 99) == (c2 <= 99)).sum()), '/ 40')
    x = np.ones((1, 9, 60), np.float32); y = 2 * x
    T, SE, z, S = t_delta(x, y)
    print('complete separation: T', T[0], 'SE', SE[0], 'A1 z', z[0], '-> A1 p = 1; (B) count', perm_b(g, x, y, T, SE, S)[0])
    for (r, s, t, d) in ((.5, 1, .3, .04), (.85, 1.5, .9, .04), (.7, 2, .5, 0.), (.95, 1, .95, .04), (.95, 1, .95, .10), (.5, 1, .9, .10)):
        tau, mu, st, t0 = calib(r, s, t, d)
        if tau is None:
            print((r, s, t, d), st, 'bound 1-t^2 =', round(1 - t * t, 4)); continue
        a, b = gen(np.random.default_rng(8), 40, r, s, tau, mu, 20, 400)
        e = np.mean([np.sign(b[i, k][None] - a[i, k][:, None]).mean() for i in range(40) for k in range(20)])
        print((r, s, t, d), f'{st}: tau {tau:.3f} mu {mu:.3f} target delta {d}, empirical {e:.4f}, ties {(a == b).mean():.3f}')
    print('CPU', round(time.process_time(), 1))


if __name__ == '__main__':
    mode = sys.argv[1]
    CAP = float(sys.argv[2]) if len(sys.argv) > 2 else 1e9
    if mode == 'check':
        check()
    elif mode == 'pilot':
        cs = [(.7, 1.3, .3, 0, 200), (.85, 1, .1, .04, 100), (.5, 2, .5, .10, 50)]
        for i, (r, s, t, d, R) in enumerate(cs):
            t0 = time.process_time(); tau, mu, st, _ = calib(r, s, t, d); t1 = time.process_time()
            run_cell(9000 + i, r, s, tau, mu, R)
            t2 = time.process_time()
            print(f'delta {d}: calib {t1 - t0:.2f}s, {(t2 - t1) / R * 1000:.2f} CPU-ms per dataset', flush=True)
        g = np.random.default_rng(1); a, b = gen(g, 50, .7, 1, .3, .1, 10, 60); t0 = time.process_time(); boot_joint(g, a, b)
        print(f'TOST boot: {(time.process_time() - t0) / 50 * 1000:.2f} CPU-ms per dataset')
    elif mode == 'grid':
        RS = {0: 1000, .04: 500, .10: 100}
        rows = []
        for i, c in enumerate(grid_cells()):
            tau, mu, st, t0 = calib(c['rho'], c['sigma'], c['ties'], c['delta'])
            q = dict(idx=i, **c, status=st, tau=tau, mu=mu, nat_ties=t0)
            if tau is not None:
                R = 100 if (c['delta'] == .04 and c['rho'] == 0) else RS[c['delta']]
                q.update(run_cell(i, c['rho'], c['sigma'], tau, mu, R))
            rows.append(q)
            if i % 25 == 0:
                pd.DataFrame(rows).to_csv('pt2_grid.csv', index=False); print(i, 'CPU', round(time.process_time()), flush=True)
        pd.DataFrame(rows).to_csv('pt2_grid.csv', index=False)
        het = []
        for j, h in enumerate(HET):
            for d, R in ((0, 3000), (.04, 1000)):
                p = het_params(h, d)
                het.append(dict(design=h, delta=d, statuses=';'.join(sorted(set(p[4]))), **run_cell(20000 + 10 * j + (d > 0), p[0], p[1], p[2], p[3], R)))
        p = het_params('H4 all', .10, [1, -1, 0] * 3)
        het.append(dict(design='H5 opposite signs (H4, delta_k = +.1/-.1/0)', delta=0, statuses=';'.join(sorted(set(p[4]))), **run_cell(20100, p[0], p[1], p[2], p[3], 3000)))
        pd.DataFrame(het).to_csv('pt2_het.csv', index=False)
        pd.DataFrame(mech_size(3000)).to_csv('pt2_mech.csv', index=False)
        print('GRID DONE CPU', round(time.process_time()), flush=True)
    elif mode == 'confirm':
        d = pd.read_csv('pt2_grid.csv')
        h = d[(d.delta == 0) & d.R.notna()]
        thr = .05 + 2 * np.sqrt(.05 * .95 / 1000)
        f = h[(h.rej_A > thr) | (h.rej_B > thr)].sort_values(['rej_A'], ascending=False)
        print('flagged cells', len(f), flush=True)
        rows = []
        for _, c in f.iterrows():
            o = run_cell(100000 + int(c.idx), c.rho, c.sigma, c.tau, c.mu, 4000)
            rows.append(dict(idx=int(c.idx), rho=c.rho, ties=c.ties, sigma=c.sigma, first_A=c.rej_A, first_B=c.rej_B, conf_A=o['rej_A'], conf_B=o['rej_B'], ties_real=o['ties_real']))
            pd.DataFrame(rows).to_csv('pt2_confirm.csv', index=False)
        print('CONFIRM DONE CPU', round(time.process_time()), flush=True)
    elif mode == 'tost':
        rows = []
        cells = [(r, t, d) for r in RHOS for t in TIES for d in (0, .05, .10, .147)] + [(r, .95, .09) for r in RHOS]
        for i, (r, t, d) in enumerate(cells):
            tau, mu, st, t0 = calib(r, 1, t, d)
            q = dict(rho=r, ties=t, delta=d, status=st, bound=1 - t * t)
            if tau is not None:
                Rt = 500 if d == .147 else 150
                g = np.random.default_rng([SEED, 41, i])
                s = np.zeros(3); tie = 0.; viol = 0
                for _ in range(Rt // 50):
                    a, b = gen(g, 50, r, 1, tau, mu, 10, N)
                    s += boot_joint(g, a, b).sum(0)
                    tie += (a == b).mean() / (Rt // 50)
                    sh = (a == b).mean(2)
                    dk = np.sign(b[:, :, None, :] - a[:, :, :, None]).mean((2, 3))
                    viol += int((np.abs(dk) > 1 - sh ** 2 + 1e-6).sum())
                    guard()
                q.update(R=Rt, ties_real=tie, width=s[0] / Rt, p_eq=s[1] / Rt, p_diff=s[2] / Rt, bound_viol=viol)
            rows.append(q)
            pd.DataFrame(rows).to_csv('pt2_tost.csv', index=False)
        print('TOST DONE CPU', round(time.process_time()), flush=True)
```

</details>

<details><summary>pt2_kg.py</summary>

```python
"""KG vs V0 on the mech_sim landscapes, b = 100. SYNTHETIC. v005 code imported read-only. No lazy dominance (as mech_sim)."""
import random, sys, time
import numpy as np, pandas as pd
from scipy.stats import spearmanr
import mech_sim as M
from mech_sim import *
sys.stdout.reconfigure(encoding='utf-8')
def arm(L, seed, G, b=100):
    rng = random.Random(seed)
    m = P3ELyMPuS(SPACE, b, rng, observer=lambda k, p: None)
    m.elympus = (Cnt(m.domains, rng), Cnt(m.domains, rng)); m.pyramid.known = vig_known(m.elympus)
    for x, y in G:
        m.elympus[0].vig[x].add(y); m.elympus[0].vig[y].add(x)
    st = RunState(); H = []; X = []
    while True:
        p = m.propose(st)
        if not p: break
        o = [Observation(genotype=g, objectives=L(g)) for g in p]
        H += [x.objectives for x in o]; X += [g.values for g in p]; m.update(st, o)
    return H, X
rows = []
for li in range(36):
    dens = [.1, .3, .6][li % 3]; noise = [0, .3][(li // 3) % 2]; L = Land(20261122 + li, dens, noise)
    rr = random.Random(li); S = [L(Genotype(values=tuple(rr.randrange(k) for k in DOM))) for _ in range(4000)]
    lo = (min(x[0] for x in S), min(x[1] for x in S)); hi = (max(x[0] for x in S), max(x[1] for x in S))
    cur = []
    for s in range(1000, 1030):
        H, _, _ = M.run('CAN', L, s); cur.append([hv(H[:b], lo, hi) for b in (50, 75, 100)])
    T = np.median(cur, 0)
    half = random.Random(20261122 + li).sample(L.E, len(L.E) // 2)
    for name, G in (('V0', []), ('KG', L.E), ('KG_half', half)):
        for s in range(30):
            H, X = arm(L, 5000 + s, G)
            c = [hv(H[:i + 1], lo, hi) for i in range(min(100, len(H)))]
            bt = [next((i + 1 for i, v in enumerate(c) if v >= t), 101) for t in T]
            rows.append(dict(land=li, dens=dens, noise=noise, edges=len(G), arm=name, seed=s, m=float(np.mean(bt)), hist=hash(tuple(X[:100]))))
    print(li, round(time.process_time()), flush=True)
pd.DataFrame(rows).to_csv('pt2_kg.csv', index=False)
print('KG DONE CPU', round(time.process_time()))
```

</details>

<details><summary>pt2_an.py</summary>

```python
import os, sys
import numpy as np, pandas as pd
from scipy.stats import spearmanr
sys.stdout.reconfigure(encoding='utf-8')
pd.set_option('display.width', 250); pd.set_option('display.max_rows', 400); pd.set_option('display.max_columns', 40)
for f in ('pt2_grid.log', 'pt2_confirm.log', 'pt2_tost.log', 'pt2_kg.log'):
    print(f, open(f, encoding='utf-8', errors='replace').read().strip().split('\n')[-1])
d = pd.read_csv('pt2_grid.csv')
print('cells', len(d), d.status.value_counts().to_dict(), 'run', d.R.notna().sum(), 'n_se0 total', d.n_se0.sum())
print(d[d.status == 'delta_impossible'].groupby(['ties', 'delta']).size().to_dict())
r = d[d.R.notna()]
h = r[r.delta == 0]
thr = .05 + 2 * np.sqrt(.05 * .95 / 1000)
print('thr', round(thr, 5))
for p in 'AB':
    print(p, 'size min/median/max', h[f'rej_{p}'].min(), h[f'rej_{p}'].median(), h[f'rej_{p}'].max(), 'cells>thr', int((h[f'rej_{p}'] > thr).sum()), 'of', len(h))
print('flagged:'); print(h[(h.rej_A > thr) | (h.rej_B > thr)][['idx', 'rho', 'ties', 'sigma', 'status', 'ties_real', 'rej_A', 'rej_B']].to_string(index=False))
print('size max by ties'); print(h.groupby('ties')[['rej_A', 'rej_B']].agg(['min', 'max']).round(4).to_string())
print('size max by sigma'); print(h.groupby('sigma')[['rej_A', 'rej_B']].max().round(4).to_string())
print('size max by rho'); print(h.groupby('rho')[['rej_A', 'rej_B']].max().round(4).to_string())
if os.path.exists('pt2_confirm.csv'):
    c = pd.read_csv('pt2_confirm.csv'); print('confirm R=4000, thr', round(.05 + 2 * np.sqrt(.05 * .95 / 4000), 5)); print(c.round(4).to_string(index=False))
p = r[(r.delta == .04) & (r.rho > 0)]
print('power .04 rho>0 cells', len(p), 'R', p.R.unique())
for q in 'AB':
    i = p[f'pow_{q}'].idxmin(); print(q, 'min', p.loc[i, f'pow_{q}'], p.loc[i, ['rho', 'ties', 'sigma', 'ties_real']].to_dict())
print('mean pow A,B', p.pow_A.mean().round(4), p.pow_B.mean().round(4), 'max |A-B|', (p.pow_A - p.pow_B).abs().max())
print(r[r.delta == .04].groupby('rho')[['pow_A', 'pow_B']].agg(['min', 'median', 'max']).round(3).to_string())
print(r[r.delta == .04].groupby('ties')[['pow_A', 'pow_B']].agg(['min', 'median', 'max']).round(3).to_string())
print(r[r.delta == .10].groupby('rho')[['pow_A', 'pow_B']].agg(['min', 'median', 'max']).round(3).to_string())
print('floors: real ties at target 0 and .1, by rho (sigma=1,delta=0)')
print(h[(h.sigma == 1) & (h.ties <= .1)][['rho', 'ties', 'status', 'ties_real']].round(3).to_string(index=False))
print('below floor cells by rho/ties', d[d.status == 'ties_below_floor'].groupby(['rho', 'ties']).size().to_dict())
print('max |real-target| for ok cells', (r[r.status == 'ok'].ties_real - r[r.status == 'ok'].ties).abs().max())
from scipy.stats import binom
pf = binom.sf(int(np.floor(thr * 1000)), 1000, .05)
print('P(one exact cell exceeds thr, R=1000) %.4f; expected of 167: %.2f; P(>=1) %.3f; P(>=10) %.5f; P(>=3) %.3f' % (pf, 167 * pf, 1 - (1 - pf) ** 167, binom.sf(9, 167, pf), binom.sf(2, 167, pf)))
all_cells = pd.MultiIndex.from_product([(0, .5, .7, .85, .95), (0, .1, .3, .5, .7, .9, .95), (1, 1.1, 1.3, 1.5, 2), (0, .04, .10)])
done = pd.MultiIndex.from_frame(d[['rho', 'ties', 'sigma', 'delta']])
miss = all_cells.difference(done).to_frame(index=False); miss.columns = ['rho', 'ties', 'sigma', 'delta']
print('missing grid cells', len(miss), miss.groupby(['rho', 'ties']).size().to_dict(), 'last done', d.iloc[-1][['rho', 'ties', 'sigma', 'delta']].to_dict())
print('het exists', os.path.exists('pt2_het.csv'), 'mech exists', os.path.exists('pt2_mech.csv'))
t = pd.read_csv('pt2_tost.csv')
print('tost rows', len(t), 'of 145; run', t.R.notna().sum(), t.status.value_counts().to_dict(), 'viol', t.bound_viol.sum(), 'last', t.iloc[-1][['rho', 'ties', 'delta']].to_dict())
for de in (0, .05, .10, .147, .09):
    x = t[t.delta == de]
    if len(x):
        print('P(eq) delta', de); print(x.pivot(index='rho', columns='ties', values='p_eq').round(3).to_string())
print('width delta=0'); print(t[t.delta == 0].pivot(index='rho', columns='ties', values='width').round(3).to_string())
print('p_diff delta=.147'); print(t[t.delta == .147].pivot(index='rho', columns='ties', values='p_diff').round(3).to_string())
print(t[t.status == 'delta_impossible'][['rho', 'ties', 'delta', 'bound']].to_string(index=False))
k = pd.read_csv('pt2_kg.csv')
m0 = pd.read_csv('mech.csv'); v = k[k.arm == 'V0'].merge(m0[m0.arm == 'V0'], on=['land', 'seed'])
print('V0 equals mech.csv:', int(np.isclose(v.m_x, v.m_y).sum()), '/', len(v))
q = lambda x: f'{np.nanmedian(x):.3f} (IQR {np.nanquantile(x, .25):.3f}-{np.nanquantile(x, .75):.3f})'
for a in ('KG', 'KG_half'):
    R = []
    for l, g in k[k.arm.isin(['V0', a])].groupby('land'):
        P = g.pivot(index='seed', columns='arm', values='m'); Hh = g.pivot(index='seed', columns='arm', values='hist')
        x, y = P[a].values, P['V0'].values
        rho = spearmanr(x, y).statistic if x.std() > 0 and y.std() > 0 else np.nan
        S = np.sign(y[None] - x[:, None]); Ai, Bi = S.mean(1), S.mean(0); dl = S.mean()
        R.append(dict(land=l, dens=g.dens.iloc[0], noise=g.noise.iloc[0], rho=rho, tie=(x == y).mean(), hist=(Hh[a] == Hh['V0']).mean(), delta=dl, raw=np.median(y - x)))
    R = pd.DataFrame(R); R.to_csv(f'pt2_kg_{a}.csv', index=False)
    print(a, 'n=36 landscapes x 30 seeds; rho', q(R.rho), 'nan', int(R.rho.isna().sum()), '| identical m', q(R.tie), '| identical history', q(R['hist']), '| delta', q(R.delta), '| raw diff', q(R.raw))
    print(R.groupby('dens')[['rho', 'tie', 'hist', 'delta']].median().round(3).to_string())
    print(R.groupby('noise')[['rho', 'tie', 'hist', 'delta']].median().round(3).to_string())
```

</details>
