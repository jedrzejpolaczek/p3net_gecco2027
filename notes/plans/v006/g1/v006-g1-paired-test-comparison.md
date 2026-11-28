# v006 G1: porównanie testów dla sprawy A1 (S1)

Data: 2026-11-23. Status: **rekomendacja do decyzji autora, [otwarte]**. Zmienia zamkniętą G1-V1 i procedurę TOST z G1-V19, więc niczego nie wdrożono.

**WSZYSTKIE WYNIKI SĄ SYNTETYCZNE** (model kopuły normalnej oraz `mech.csv`). Nie czytano instancji docelowych ani rekordów v005. Z kodu v005 odczytano tylko regułę werdyktu TOST (`implementation/experiments/analysis_v005/tests.py:59-66`).

**NIESPRAWDZONE:**
- Wartości ρ, udziału remisów i różnicy rozrzutu na benchmarkach v006. Kodu v006 jeszcze nie ma.
- Wariant studentyzowany testu (d), bo nie należał do zlecenia. To on mógłby usunąć główne ryzyko z §3.
- Treść źródeł statystycznych. Żadna z procedur nie ma PDF-u w `notes/articles` (§6).

## 1. Wynik

1. **Reguła autora wybiera (d), test permutacyjny ze statystyką średniej δ Cliffa.** Żadna procedura nie przekracza progu rozmiaru, a (d) ma największą minimalną moc: 0,344 wobec 0,333 dla (b) i (c) oraz 0,017 dla (a).
2. **Wybór ma jedno istotne zastrzeżenie.** Zamiana etykiet testuje wymienność ramion w obrębie seeda, a nie samo δ = 0. Gdy ramiona różnią się rozrzutem, a δ = 0, rozmiar (d) rośnie do 0,064 przy stosunku odchyleń 1,3 i do 0,129 przy 2,0. Testy (b) i (c) wypadają tu gorzej. Tego scenariusza nie było w regule, więc nie zmienia on jej wyniku, ale zmienia to, co wolno napisać o odrzuceniu H0.
3. **Wspólny bootstrap zwęża 90% CI TOST** o 8% przy ρ = 0 i o 58% przy ρ = 0,85. P(equivalent) przy δ = 0,10 rośnie z 0,196 do 0,869 przy ρ = 0,85.

**Rekomendacja [MÓJ WNIOSEK]:** przyjąć (d) i wspólny bootstrap, ale przed zamrożeniem prerejestracji sprawdzić wariant studentyzowany na tej samej siatce. Do tego czasu H0 należy zapisywać jako „wymienność ramion w obrębie seeda”.

## 2. Procedury i założenia symulacji

Wszystkie testy są dwustronne, α = 0,05, K = 9 warstw, n = 60 seedów, seed 20261122. Znak dodatni oznacza, że oceniane ramię jest szybsze.

| | Procedura | Statystyka | Rozkład odniesienia |
|---|---|---|---|
| (a) | van Elteren bez parowania | suma różnic rang z puli w warstwie | normalny, wariancja dla prób niezależnych z korektą remisów |
| (b) | warstwowe znakowane rangi, Wilcoxon | rangi \|D\|, zera odrzucone, waga warstwy 1/(n_k + 1) | normalny, warunkowy, n_k = pary niezerowe |
| (c) | warstwowe znakowane rangi, Pratt | rangi \|D\| z zerami, zera ze znakiem 0, waga 1/(n + 1) | normalny, warunkowy |
| (d) | permutacja w obrębie seeda | średnia δ Cliffa z warstw | 1 999 losowych zamian, p = (1 + #{\|T*\| ≥ \|T\|}) / 2 000 |

**(a) i (d) mają tę samą statystykę [SPR, rachunek].** Przy równych n δ w warstwie równa się (R_b − R_a)/n². Korelacja obu statystyk na 200 zbiorach wynosi 1,000000. Różni je tylko rozkład odniesienia, więc (d) to van Elteren z rozkładem uwzględniającym parowanie. Zamiana etykiet nie zmienia rang z puli, a jedynie znak różnicy rang w parze.

**Dane syntetyczne.** Latentna para normalna o korelacji ρ, przesunięcie μ, dyskretyzacja do 1–100, cenzura 101 z udziałem 10,8% (udział m = 101 w `mech.csv`, ramiona V0 i trzy NKG). μ dobrano dokładnie z rozkładu dyskretnego, tak by populacyjne δ Cliffa było równe zadanemu.

**Dokładność.** R = 10 000 zbiorów na komórkę, błąd MC rozmiaru przy 0,05 = 0,0022, próg reguły = 0,0544. Błąd MC progu p dla (d) przy B = 1 999 wynosi 0,0049 na pojedynczy zbiór, a jest uśredniany po R. Implementacje (a), (b), (c) i δ zgadzają się z SciPy i rachunkiem bezpośrednim do 8 miejsc.

**Odstępstwa od zlecenia, jawnie:**
- Udział remisów „0%” jest nieosiągalny przy dyskretnej mierze z cenzurą. Rzeczywisty udział to 2,0–9,5% zależnie od ρ. Dodałem kontrolę bez cenzury (1,0–4,2%), wynik reguły jest ten sam.
- Rozmiar na `mech.csv` liczono w jego strukturze 36 krajobrazów × 30 seedów, nie 9 × 60.
- Moc liczy tylko odrzucenia we właściwym kierunku.
- Przy rosnącym udziale remisów δ jest stałe, więc efekt skupia się w parach bez remisu.

## 3. Wyniki

**Rozmiar przy δ = 0** (min–max z 16 scenariuszy):

| | (a) | (b) | (c) | (d) |
|---|---|---|---|---|
| siatka autora | 0,000–0,051 | 0,047–0,052 | 0,047–0,052 | 0,046–0,052 |
| przekroczenia progu 0,0544 | 0 | 0 | 0 | 0 |
| `mech.csv`, NKG–V0 | 0,000 | 0,047 | 0,049 | 0,049 |
| `mech.csv`, NKG–losowy | 0,000 | 0,051 | 0,051 | 0,052 |
| `mech.csv`, NKG–q = 0 | 0,012 | 0,052 | 0,051 | 0,053 |

Dla `mech.csv` S = 20 000 zamian, błąd MC 0,0015, próg 0,0531. Żadna procedura go nie przekracza.

**Moc przy δ = 0,04** (zakres po udziałach remisów 0–30%):

| ρ | (a) | (b) | (c) | (d) |
|---|---|---|---|---|
| 0 | 0,168–0,204 | 0,195–0,260 | 0,196–0,245 | 0,204–0,270 |
| 0,5 | 0,099–0,132 | 0,333–0,438 | 0,334–0,417 | **0,344**–0,452 |
| 0,7 | 0,055–0,077 | 0,499–0,622 | 0,498–0,597 | 0,509–0,635 |
| 0,85 | 0,017–0,031 | 0,786–0,878 | 0,785–0,862 | 0,791–0,880 |

**Moc przy δ = 0,10:**

| ρ | (a) | (b) | (c) | (d) |
|---|---|---|---|---|
| 0 | 0,809–0,853 | 0,793–0,913 | 0,792–0,894 | 0,808–0,924 |
| 0,5 | 0,893–0,926 | 0,973–0,994 | 0,972–0,993 | 0,977–0,995 |
| 0,7 | 0,939–0,962 | 0,998–1,000 | 0,998–1,000 | 0,999–1,000 |
| 0,85 | 0,987–0,995 | 1,000 | 1,000 | 1,000 |

**Zastosowanie reguły:**
1. Rozmiar: odpadają 0 procedur.
2. Minimalna moc przy δ = 0,04 i ρ > 0: (a) 0,017, (b) 0,333, (c) 0,334, (d) **0,344**. Wygrywa (d).
3. Warunek 0,02 nie jest potrzebny. Gdyby (b) lub (c) było minimalnie lepsze, różnica ≤ 0,02 też dałaby (d), więc wybór nie zależy od szumu MC między nimi.

**Uwaga 1 autora (moc 0,821).** Dla ρ = 0,85 moc (b) wynosi 0,786–0,878, więc 0,821 z modelu bez remisów nie jest jednostronnie zawyżone. Przy najmniejszym udziale remisów jest niższa (0,787), a przy 30% wyższa, bo δ trzymamy stałe. Gdyby stałe było przesunięcie, a nie δ, remisy obniżałyby moc [MÓJ WNIOSEK, nie liczone].

**Uwaga 2 autora (zera i wielkość efektu).** (d) nie wymaga decyzji o zerach: remis daje różnicę rang 0 i wchodzi do δ naturalnie. (b) i (c) testują inną wielkość niż δ. Różnica mocy między nimi sięga 0,025 (ρ = 0,7, 30% remisów).

**Kontrprzykład spoza reguły: δ = 0, ramiona o różnym rozrzucie.** σ to stosunek latentnych odchyleń. Maksimum rozmiaru po ρ i remisach 0 / 20%, R = 10 000:

| σ | (a) | (b) | (c) | (d) |
|---|---|---|---|---|
| 1,1 | 0,049 | 0,054 | 0,059 | 0,054 |
| 1,3 | 0,052 | 0,077 | 0,090 | **0,064** |
| 1,5 | 0,052 | 0,114 | 0,133 | **0,086** |
| 2,0 | 0,063 | 0,177 | 0,200 | **0,129** |

W `mech.csv` stosunek odchyleń na normal scores (mediana po 36 krajobrazach, IQR) wynosi: NKG/V0 0,91 (0,85–0,98), NKG/losowy 0,99 (0,94–1,01), NKG/q = 0 1,29 (1,17–1,41). Te stosunki są zaszumione przy 30 seedach i pomieszane z przesunięciem, więc to tylko orientacja. Dla H1 (NKG–V0) istotny zakres to raczej σ ≈ 1,1, a dla H3 (NKG–q = 0) σ ≈ 1,3 [MÓJ WNIOSEK na syntetyku].

## 4. TOST: wpływ wspólnego bootstrapu

Procedura z G1-V19: δ zbiorcze jako średnia z warstw, 90% warstwowy bootstrap percentylowy, 4 000 powtórzeń, m = 0,147. „Niezależny” losuje seedy osobno dla każdego ramienia, „wspólny” te same seedy dla obu. Dla δ ∈ {0; 0,04; 0,10}: 500 zbiorów na komórkę, wartości uśrednione po 4 udziałach remisów (2 000 zbiorów na wiersz).

| ρ | Szerokość CI niezależny → wspólny | P(eq) δ = 0 | P(eq) δ = 0,04 | P(eq) δ = 0,10 |
|---|---|---|---|---|
| 0 | 0,116 → 0,107 (×0,92) | 0,992 → 0,993 | 0,938 → 0,949 | 0,356 → 0,404 |
| 0,5 | 0,116 → 0,080 (×0,69) | 1,000 → 1,000 | 0,982 → 0,998 | 0,314 → 0,582 |
| 0,7 | 0,116 → 0,065 (×0,56) | 1,000 → 1,000 | 0,994 → 1,000 | 0,274 → 0,728 |
| 0,85 | 0,116 → 0,049 (×0,42) | 1,000 → 1,000 | 1,000 → 1,000 | 0,196 → 0,869 |

**Błąd fałszywej równoważności na granicy δ = m = 0,147** (1 000 zbiorów na komórkę, 16 komórek, błąd MC 0,0069):
- Bootstrap niezależny: 0,000–0,050.
- Bootstrap wspólny: 0,012–**0,066**. Jedna komórka (ρ = 0, 30% remisów) przekracza 0,05 + 2 błędy MC = 0,064. Przy 16 komórkach może to być szum, nie rozstrzygam tego.

## 5. Decyzja A1 (format §5 CLAUDE.md)

**Kontekst.** Ramiona v006 biegną na tych samych seedach, więc pomiary są dodatnio skorelowane (syntetycznie Spearman 0,67–0,87). G1-V1 zakłada test bez parowania, zachowawczy przy takich danych.

| Opcja | Skutki dla rejestru | Koszt | Ryzyko |
|---|---|---|---|
| **(d) + wspólny bootstrap** [rekomendacja] | nowa decyzja zastępuje test w G1-V1 i bootstrap w G1-V19; H0 = wymienność; przeliczenie MDE (`f3:204-213` zakłada ρ = 0) | analiza: pomijalny; bez nowych runów | odrzucenie może wynikać z różnicy rozrzutu |
| (d) studentyzowane + wspólny bootstrap | jak wyżej, H0 bliższe δ = 0 | kilka CPU-min na sprawdzenie | NIESPRAWDZONE, wymaga źródła |
| (b) lub (c) | jak wyżej, ale inna wielkość niż δ i TOST | pomijalny | większa inflacja przy różnym rozrzucie |
| (a) bez zmian | brak zmian | 0 | moc przy δ = 0,04 spada do 0,017–0,031 przy ρ = 0,85 |

**Zależne liczby po przyjęciu:** MDE 0,099 i moce z `f3:204-213`, tabela S1 w `v006-g1-validation-fixes-3-check.md`. Porównania z rekordami v005 (seedy 62–91) nie mają par i zostają niesparowane (G1-V11).

**Luka do domknięcia przy każdej opcji sparowanej:** reguła dla pary, w której jeden run zawiódł. Dziś jej nie ma [otwarte].

**Zależność od pytań a–d do promotora:** to porównanie od nich nie zależy, ale ewentualne przeprojektowanie NKG przy (b-1) zmieniłoby ρ i rozrzut ramion.

**Trzy najmocniejsze zarzuty recenzenta:**
1. *„Test permutacyjny nie testuje δ = 0.”* Zarzut trafny (§3). Odpowiedź: H0 zapisana jako wymienność, δ z CI raportowane obok, wariant studentyzowany do sprawdzenia przed zamrożeniem.
2. *„Parametry symulacji dobrano pod wynik.”* Reguła i siatka pochodzą od autora i zostały ustalone przed rachunkiem. ρ na benchmarkach pozostaje nieznane, dlatego wybór opiera się na minimum po ρ > 0, a przy ρ = 0 (d) nie traci mocy względem (a).
3. *„Węższy CI to fałszywa równoważność.”* Na granicy m wspólny bootstrap daje maks. 0,066 przy 16 komórkach, a przy ρ ≥ 0,5 nie więcej niż 0,052. Niezależny jest przy ρ > 0 mocno zachowawczy (≤ 0,013), więc jego szersze CI nie jest bezpieczniejszą miarą, tylko mniej trafną.

## 6. Źródła procedur

Sprawdzono nazwy 115 PDF-ów w `notes/articles` i `refs.bib`. Opisy bibliograficzne poniżej są z pamięci, więc **NIESPRAWDZONE**.

| Procedura | Źródło do pozyskania | Status |
|---|---|---|
| (a) van Elteren | van Elteren (1960) | wymaga PDF-u (także wg G1-V1) |
| (b) Wilcoxon | Wilcoxon (1945) | wymaga PDF-u |
| (c) Pratt | Pratt (1959) | wymaga PDF-u |
| (d) test permutacyjny w parach | podręcznik testów permutacyjnych, do wskazania przez autora | wymaga PDF-u |
| (d) δ Cliffa | Cliff (1993) | wymaga PDF-u |
| próg m = 0,147 (konwencja) | Romano i in. (2006), wpis w `refs.bib` jest | wymaga PDF-u (G1-V19) |
| bootstrap percentylowy, wariant studentyzowany | do wskazania | wymaga PDF-u |

## 7. Sprawy do rozstrzygnięcia przez autora

1. Czy przyjąć (d) i wspólny bootstrap w miejsce testu z G1-V1 i bootstrapu z G1-V19.
2. Czy przed zamrożeniem sprawdzić wariant studentyzowany na tej samej siatce (kilka CPU-min). Rekomenduję tak, bo tylko to adresuje inflację przy różnym rozrzucie.
3. Jaka jest reguła dla pary z nieudanym runem.

## 8. Odtworzenie

Koszt całości ≈ 16 CPU-min (siatka 569 s, granica TOST i rozrzut 302 s, rozrzut 1,1 / 1,3: 45 s, testy i pilotaż poniżej 1 min). Pliki wyjściowe są w katalogu roboczym poza repozytorium: `ptest_grid.csv`, `ptest_mech.csv`, `ptest_boundary.csv`, `ptest_hetero.csv`, `ptest_hetero2.csv`. Kolejność: `python ptest.py main 1500`, `python ptest_an.py`, `python ptest_x.py`, `python ptest_x2.py`, z `mech.csv` w tym samym katalogu.

**SHA-256 wyników (syntetyczne):**

- `mech.csv`: `bf956106d11a7e8915aa0a2ae0cc6d33a7a568589e182828afc48456ec2b4211`
- `ptest_grid.csv`: `338c9e6d70bfd91de3c34e636b509bf72bc5aa060c8ea48301f5e7f6356e2502`
- `ptest_mech.csv`: `6d0e15ac27fec4f4e3bb3ab9a3cb2ed75e91370d4c09b80ec73aad1e6c8c1968`
- `ptest_boundary.csv`: `d1b9f52f7319545e225ea742773c36e5f5bd1fa78816d6283ffd3d8a7c265f39`
- `ptest_hetero.csv`: `4a47e2c7e1549daae1b6aef5d2af9786bf4ccd14921e905275bbd5ab8c713241`
- `ptest_hetero2.csv`: `88d565f966391bab07738c6680beb5e928cd2fadec6cb2d656d45b4577d2f6b0`

<details><summary>ptest.py</summary>

```python
"""A1/S1 comparison of four stratified tests. SYNTHETIC ONLY (Gaussian copula + mech.csv). Seed 20261122.
Modes: check | pilot | main. Stops when process CPU exceeds CAP seconds (threads included).
Sign: arm a = evaluated method; positive statistic / delta = a smaller (faster) than b."""
import json
import sys
import time

import numpy as np
import pandas as pd
from scipy.optimize import brentq
from scipy.stats import norm, rankdata, wilcoxon

sys.stdout.reconfigure(encoding='utf-8')
SEED, K, N, ALPHA = 20261122, 9, 60, .05
Z = norm.ppf(1 - ALPHA / 2)
R, BATCH, B = 10000, 500, 1999
R_T, BATCH_T, B_T = 500, 50, 4000
CENS = .108  # share of m = 101 in mech.csv, arms V0 + NKG_true + NKG_rand + NKG_q0
RHOS, TIES, DELTAS = (0, .5, .7, .85), (0, .1, .2, .3), (0, .04, .10)
CAP = float(sys.argv[2]) if len(sys.argv) > 2 else 1500.


def guard():
    if time.process_time() > CAP:
        print(f'STOP: CPU {time.process_time():.0f} s > cap {CAP:.0f} s', flush=True)
        sys.exit(3)


def cdf(c):
    return norm.ppf(np.arange(1, 101) * (1 - c) / 100)


def pop_delta(mu, c):
    q = cdf(c)
    Fa, Fb = np.r_[norm.cdf(q + mu), 1], np.r_[norm.cdf(q), 1]
    pa, pb = np.diff(np.r_[0, Fa]), np.diff(np.r_[0, Fb])
    return float((pa * (1 - Fb)).sum() - (pa * np.r_[0, Fb[:-1]]).sum())


def solve_mu(delta, tau, c):
    return 0. if delta == 0 else brentq(lambda u: (1 - tau) * pop_delta(u, c) - delta, 0, 3, xtol=1e-10)


def disc(L, c):
    x = np.ceil(norm.cdf(L) * 100 / (1 - c))
    return np.clip(x, 1, 101).astype(np.float32)


def tie_floor(rho, c):
    g = np.random.default_rng([SEED, 999, int(rho * 100), int(c * 1000)])
    z = g.standard_normal(4_000_000)
    a = disc(np.sqrt(rho) * z + np.sqrt(1 - rho) * g.standard_normal(z.size), c)
    b = disc(np.sqrt(rho) * z + np.sqrt(1 - rho) * g.standard_normal(z.size), c)
    return float((a == b).mean())


def gen(g, r, rho, tau, mu, c, k=K, n=N):
    z = g.standard_normal((r, k, n), dtype=np.float32)
    la = np.sqrt(rho) * z + np.sqrt(1 - rho) * g.standard_normal((r, k, n), dtype=np.float32) - mu
    lb = np.sqrt(rho) * z + np.sqrt(1 - rho) * g.standard_normal((r, k, n), dtype=np.float32)
    a, b = disc(la, c), disc(lb, c)
    return np.where(g.random((r, k, n)) < tau, b, a), b


def stats(a, b):
    """z of (a) van Elteren, (b) Wilcoxon, (c) Pratt; integer rank differences for (d)."""
    n = a.shape[2]
    M = 2 * n
    x = np.concatenate([a, b], 2)
    r = rankdata(x, axis=2)
    d2 = np.rint(2 * (r[:, :, n:] - r[:, :, :n])).astype(np.float32)
    va = n * n / (M * (M - 1)) * ((r - (M + 1) / 2) ** 2).sum(2)
    num = d2.sum(2) / 4  # (R_b - R_a) / 2
    za = num.sum(1) / np.sqrt(np.maximum(va.sum(1), 1e-12))
    D = b - a
    s = np.sign(D)
    Rp = rankdata(np.abs(D), axis=2)
    n0 = (D == 0).sum(2)
    Rw = Rp - n0[:, :, None]
    nz = s != 0
    wp = 1 / (n + 1)
    Wp = (s * Rp).sum(2)
    Vp = (Rp ** 2 * nz).sum(2)
    zc = wp * Wp.sum(1) / np.sqrt(np.maximum(wp ** 2 * Vp.sum(1), 1e-12))
    ww = 1 / (n - n0 + 1)
    Tw = (ww * (s * Rw).sum(2)).sum(1)
    Vw = (ww ** 2 * (Rw ** 2 * nz).sum(2)).sum(1)
    zb = Tw / np.sqrt(np.maximum(Vw, 1e-12))
    return za, zb, zc, d2


def perm(g, d2, b=B):
    """Within-seed label swaps: pooled ranks are invariant, so a swap flips the sign of d2."""
    r = d2.shape[0]
    D = d2.reshape(r, -1).T
    T = D.sum(0)
    S = (2 * g.integers(0, 2, (b, D.shape[0]), dtype=np.int8) - 1).astype(np.float32)
    Ts = S @ D
    p = (1 + (np.abs(Ts) >= np.abs(T) - .25).sum(0)) / (b + 1)
    return T, p


def boot(g, a, b, m=.147):
    """90 % stratified percentile CI of mean Cliff delta: independent vs joint seed resampling; shared draws."""
    r, k, n = a.shape
    I1 = g.integers(0, n, (B_T, k, n))
    I2 = g.integers(0, n, (B_T, k, n))
    off = (np.arange(B_T * k)[:, None] * n).reshape(B_T, k, 1)
    c1 = np.bincount((I1 + off).ravel(), minlength=B_T * k * n).reshape(B_T, k, n).astype(np.float32)
    c2 = np.bincount((I2 + off).ravel(), minlength=B_T * k * n).reshape(B_T, k, n).astype(np.float32)
    out = np.zeros((r, 4))
    for i in range(r):
        di, dj = np.zeros((B_T, k)), np.zeros((B_T, k))
        for s in range(k):
            Mx = np.sign(b[i, s][None, :] - a[i, s][:, None]).astype(np.float32)  # rows a, columns b
            L = c1[:, s] @ Mx
            dj[:, s] = (L * c1[:, s]).sum(1)
            di[:, s] = (L * c2[:, s]).sum(1)
        for t, dd in enumerate((di, dj)):
            lo, hi = np.quantile(dd.mean(1) / n ** 2, [.05, .95])
            out[i, 2 * t] = hi - lo
            out[i, 2 * t + 1] = float(-m < lo and hi < m)
    return out


def cell(idx, rho, t, delta, c, floors):
    t0 = floors[(rho, c)]
    tau = max(0., (t - t0) / (1 - t0))
    mu = solve_mu(delta, tau, c)
    g = np.random.default_rng([SEED, idx])
    rej = np.zeros(4)
    dirr = np.zeros(4)
    tie = 0.
    for _ in range(R // BATCH):
        a, b = gen(g, BATCH, rho, tau, mu, c)
        za, zb, zc, d2 = stats(a, b)
        T, p = perm(g, d2)
        tie += (a == b).mean() / (R // BATCH)
        for j, z in enumerate((za, zb, zc)):
            rej[j] += (np.abs(z) >= Z).sum()
            dirr[j] += (z >= Z).sum()
        rej[3] += (p <= ALPHA).sum()
        dirr[3] += ((p <= ALPHA) & (T > 0)).sum()
        guard()
    tr = np.zeros(4)
    if c > 0:
        for _ in range(R_T // BATCH_T):
            a, b = gen(g, BATCH_T, rho, tau, mu, c)
            tr += boot(g, a, b).sum(0)
            guard()
    q = dict(idx=idx, rho=rho, ties_target=t, delta=delta, cens=c, tau=tau, mu=mu, ties_real=tie)
    for j, nme in enumerate('abcd'):
        q[f'rej_{nme}'] = rej[j] / R
        q[f'pow_{nme}'] = dirr[j] / R
    q.update(w_ind=tr[0] / R_T, peq_ind=tr[1] / R_T, w_joint=tr[2] / R_T, peq_joint=tr[3] / R_T)
    return q


def mech_size(S=20000):
    d = pd.read_csv('mech.csv')
    P = d.pivot_table(index=['land', 'seed'], columns='arm', values='m')
    g = np.random.default_rng([SEED, 7777])
    rows = []
    for nm, x, y in (('NKG-V0', 'NKG_true', 'V0'), ('NKG-rand', 'NKG_true', 'NKG_rand'), ('NKG-q0', 'NKG_true', 'NKG_q0')):
        A, Bm = P[x].unstack().values.astype(np.float32), P[y].unstack().values.astype(np.float32)
        rj = np.zeros(4)
        for _ in range(S // 200):
            f = g.random((200, 36, 30)) < .5
            a, b = np.where(f, Bm[None], A[None]), np.where(f, A[None], Bm[None])
            za, zb, zc, d2 = stats(a, b)
            _, p = perm(g, d2)
            rj += [(np.abs(za) >= Z).sum(), (np.abs(zb) >= Z).sum(), (np.abs(zc) >= Z).sum(), (p <= ALPHA).sum()]
            guard()
        rows.append(dict(contrast=nm, S=S, **{f'size_{c}': rj[i] / S for i, c in enumerate('abcd')}))
    return rows


def check():
    g = np.random.default_rng([SEED, 1])
    a, b = gen(g, 1, .7, .2, .3, CENS, 1, 60)
    za, zb, zc, d2 = stats(a, b)
    x, y = a[0, 0], b[0, 0]
    pw = wilcoxon(y, x, zero_method='wilcox', correction=False, method='asymptotic').pvalue
    pp = wilcoxon(y, x, zero_method='pratt', correction=False, method='asymptotic').pvalue
    print('Wilcoxon p mine/scipy %.8f %.8f' % (2 * norm.sf(abs(zb[0])), pw))
    print('Pratt p mine/scipy    %.8f %.8f' % (2 * norm.sf(abs(zc[0])), pp))
    from scipy.stats import mannwhitneyu
    pu = mannwhitneyu(x, y, use_continuity=False, method='asymptotic').pvalue
    print('van Elteren K=1 p mine/MWU %.8f %.8f' % (2 * norm.sf(abs(za[0])), pu))
    br = np.sign(y[None] - x[:, None]).sum() / 3600
    print('Cliff brute/from ranks %.8f %.8f' % (br, d2.sum() / 2 / 3600))
    a, b = gen(g, 200, .5, .1, .2, CENS)
    za, _, _, d2 = stats(a, b)
    sd = np.array([np.sqrt((lambda r: 3600 / (120 * 119) * ((r - 60.5) ** 2).sum())(rankdata(np.r_[a[i, k], b[i, k]]))) for i in range(3) for k in range(9)])
    print('corr(z_a, delta-bar) over 200 datasets: %.6f' % np.corrcoef(za, d2.sum((1, 2)))[0, 1], '| sd sample', round(float(sd.mean()), 2))
    for c in (CENS, 0.):
        for de, ta in ((.04, 0), (.10, .3)):
            mu = solve_mu(de, ta, c)
            aa, bb = gen(np.random.default_rng(5), 40, .5, ta, mu, c, 50, 500)
            e = np.mean([(np.sign(bb[i, k][:, None] - aa[i, k][None])).mean() for i in range(40) for k in range(50)])
            print(f'calibration c={c} delta={de} tau={ta}: mu {mu:.4f}, empirical delta {e:.4f}')
    # independent-resampling branch reproduces v005 tests.py logic on one stratum
    a, b = gen(np.random.default_rng(9), 1, .5, .1, .2, CENS, 1, 60)
    o = boot(np.random.default_rng(10), a, b)
    print('boot width ind/joint', o[0, 0].round(4), o[0, 2].round(4))
    # (d) validity: exact small-case check of sign-flip count
    print('checks done; CPU', round(time.process_time(), 1))


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'check':
        check()
        sys.exit()
    floors = {(r, c): tie_floor(r, c) for r in RHOS for c in (CENS, 0.)}
    print('tie floors', {f'{k[0]}/{k[1]}': round(v, 4) for k, v in floors.items()}, flush=True)
    grid = [(r, t, d, CENS) for r in RHOS for t in TIES for d in DELTAS] + [(r, 0, d, 0.) for r in RHOS for d in DELTAS]
    if mode == 'pilot':
        R, R_T = 1000, 100
        t0 = time.process_time(); w0 = time.time()
        for i in (0, 37):
            cell(i, *grid[i], floors)
        cp = (time.process_time() - t0) / 2
        full = cp * (20 * 1000 / 1000 * .5 + 10 * .5)
        print(f'pilot: {cp:.1f} CPU-s per cell at 1/20 R and 1/10 R_T; wall {(time.time() - w0) / 2:.1f}')
        print(f'approx. full cell {full:.0f} CPU-s; {len(grid)} cells -> {full * len(grid) / 60:.1f} CPU-min (+ mech size)')
        sys.exit()
    out = []
    for i, x in enumerate(grid):
        out.append(cell(i, *x, floors))
        pd.DataFrame(out).to_csv('ptest_grid.csv', index=False)
        print(i + 1, '/', len(grid), 'CPU', round(time.process_time()), flush=True)
    m = mech_size()
    pd.DataFrame(m).to_csv('ptest_mech.csv', index=False)
    json.dump(dict(R=R, B=B, R_T=R_T, B_T=B_T, CENS=CENS, cpu=time.process_time(), floors={f'{k[0]}/{k[1]}': v for k, v in floors.items()}), open('ptest_meta.json', 'w'))
    print('DONE CPU', round(time.process_time()))
```

</details>

<details><summary>ptest_an.py</summary>

```python
import json
import sys

import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding='utf-8')
pd.set_option('display.width', 250)
g = pd.read_csv('ptest_grid.csv')
meta = json.load(open('ptest_meta.json'))
print({k: v for k, v in meta.items() if k != 'floors'}, 'cells', len(g))
R = meta['R']
se = np.sqrt(.05 * .95 / R)
thr = .05 + 2 * se
print('MC SE %.5f threshold %.5f' % (se, thr))
main = g[g.cens > 0]
sens = g[g.cens == 0]
for name, x in (('MAIN (cens .108)', main), ('SENS (no cens, ties floor)', sens)):
    print('==', name)
    h = x[x.delta == 0]
    print('size max:', {c: round(h[f'rej_{c}'].max(), 4) for c in 'abcd'}, 'min:', {c: round(h[f'rej_{c}'].min(), 4) for c in 'abcd'})
    print('n cells above thr:', {c: int((h[f'rej_{c}'] > thr).sum()) for c in 'abcd'})
    p = x[(x.delta == .04) & (x.rho > 0)]
    print('min power d=.04, rho>0:', {c: round(p[f'pow_{c}'].min(), 4) for c in 'abcd'})
    print('argmin:', {c: tuple(p.loc[p[f'pow_{c}'].idxmin(), ['rho', 'ties_target']]) for c in 'abcd'})
for de in (0, .04, .10):
    print('--- main, delta', de, '(rej if 0 else directional power) a/b/c/d; ties_real')
    x = main[main.delta == de]
    for _, r in x.iterrows():
        k = 'rej' if de == 0 else 'pow'
        print(r.rho, r.ties_target, 'real %.3f' % r.ties_real, ' '.join('%.3f' % r[f'{k}_{c}'] for c in 'abcd'))
print('--- sens power .04')
print(sens[sens.delta == .04][['rho', 'ties_real', 'pow_a', 'pow_b', 'pow_c', 'pow_d']].round(3).to_string(index=False))
print('--- TOST (main): width ind/joint, P(eq) ind/joint, by delta, rho (mean over ties) and range')
t = main.groupby(['delta', 'rho'])[['w_ind', 'w_joint', 'peq_ind', 'peq_joint']].mean().round(3)
t['ratio'] = (t.w_joint / t.w_ind).round(3)
print(t.to_string())
print('tie effect at rho=.85:')
print(main[main.rho == .85][['delta', 'ties_target', 'w_ind', 'w_joint', 'peq_ind', 'peq_joint']].round(3).to_string(index=False))
print('--- mech'); print(pd.read_csv('ptest_mech.csv').round(4).to_string(index=False))
```

</details>

<details><summary>ptest_x.py</summary>

```python
"""Extra counter-example checks, outside the author's selection rule. SYNTHETIC. Seed 20261122.
A: P(equivalent) at the margin, delta = m = .147. B: size at delta = 0 when arms differ in spread (non-exchangeable null)."""
import sys
import time

sys.argv = ['ptest_x', 'x', '600']
import numpy as np
import pandas as pd
from scipy.optimize import brentq
from scipy.stats import norm

import ptest as P

sys.stdout.reconfigure(encoding='utf-8')
c = P.CENS
floors = {r: P.tie_floor(r, c) for r in P.RHOS}
rows = []
for i, (r, t) in enumerate((r, t) for r in P.RHOS for t in P.TIES):
    tau = max(0., (t - floors[r]) / (1 - floors[r]))
    mu = P.solve_mu(.147, tau, c)
    g = np.random.default_rng([P.SEED, 4000 + i])
    s = np.zeros(4)
    for _ in range(20):
        a, b = P.gen(g, 50, r, tau, mu, c)
        s += P.boot(g, a, b).sum(0)
        P.guard()
    rows.append(dict(rho=r, ties=t, w_ind=s[0] / 1000, peq_ind=s[1] / 1000, w_joint=s[2] / 1000, peq_joint=s[3] / 1000))
A = pd.DataFrame(rows)
A.to_csv('ptest_boundary.csv', index=False)
print('A. delta = m = .147, 1000 datasets, 4000 bootstrap; MC SE at .05 = %.4f' % np.sqrt(.05 * .95 / 1000))
print(A.round(4).to_string(index=False), flush=True)


def pop(mu, sg):
    q = P.cdf(c)
    Fa, Fb = np.r_[norm.cdf((q + mu) / sg), 1], np.r_[norm.cdf(q), 1]
    pa = np.diff(np.r_[0, Fa])
    return float((pa * (1 - Fb)).sum() - (pa * np.r_[0, Fb[:-1]]).sum())


rows = []
for i, (sg, r, t) in enumerate((s, r, t) for s in (1.5, 2.) for r in P.RHOS for t in (0, .2)):
    tau = max(0., (t - floors[r]) / (1 - floors[r]))
    mu = brentq(lambda u: pop(u, sg), -2, 2, xtol=1e-10)
    g = np.random.default_rng([P.SEED, 6000 + i])
    rj = np.zeros(4)
    for _ in range(20):
        z = g.standard_normal((500, 9, 60), dtype=np.float32)
        la = sg * (np.sqrt(r) * z + np.sqrt(1 - r) * g.standard_normal(z.shape, dtype=np.float32)) - mu
        lb = np.sqrt(r) * z + np.sqrt(1 - r) * g.standard_normal(z.shape, dtype=np.float32)
        a, b = P.disc(la, c), P.disc(lb, c)
        a = np.where(g.random(z.shape) < tau, b, a)
        za, zb, zc, d2 = P.stats(a, b)
        _, p = P.perm(g, d2)
        rj += [(np.abs(za) >= P.Z).sum(), (np.abs(zb) >= P.Z).sum(), (np.abs(zc) >= P.Z).sum(), (p <= .05).sum()]
        P.guard()
    rows.append(dict(sigma=sg, rho=r, ties=t, mu=mu, pop_delta=(1 - tau) * pop(mu, sg), **{f'size_{x}': rj[j] / 10000 for j, x in enumerate('abcd')}))
Bx = pd.DataFrame(rows)
Bx.to_csv('ptest_hetero.csv', index=False)
print('B. delta = 0, a has latent SD sigma, 10000 datasets, B = 1999; MC SE at .05 = .0022')
print(Bx.round(4).to_string(index=False))
print('CPU', round(time.process_time()))
```

</details>

<details><summary>ptest_x2.py</summary>

```python
"""Size at delta = 0 for spread ratios seen in mech.csv (1.1, 1.3). SYNTHETIC. Seed 20261122."""
import sys
import time

sys.argv = ['ptest_x2', 'x', '300']
import numpy as np
import pandas as pd
from scipy.optimize import brentq
from scipy.stats import norm

import ptest as P

sys.stdout.reconfigure(encoding='utf-8')
c = P.CENS
floors = {r: P.tie_floor(r, c) for r in P.RHOS}


def pop(mu, sg):
    q = P.cdf(c)
    Fa, Fb = np.r_[norm.cdf((q + mu) / sg), 1], np.r_[norm.cdf(q), 1]
    pa = np.diff(np.r_[0, Fa])
    return float((pa * (1 - Fb)).sum() - (pa * np.r_[0, Fb[:-1]]).sum())


rows = []
for i, (sg, r, t) in enumerate((s, r, t) for s in (1.1, 1.3) for r in P.RHOS for t in (0, .2)):
    tau = max(0., (t - floors[r]) / (1 - floors[r]))
    mu = brentq(lambda u: pop(u, sg), -2, 2, xtol=1e-10)
    g = np.random.default_rng([P.SEED, 7000 + i])
    rj = np.zeros(4)
    for _ in range(20):
        z = g.standard_normal((500, 9, 60), dtype=np.float32)
        la = sg * (np.sqrt(r) * z + np.sqrt(1 - r) * g.standard_normal(z.shape, dtype=np.float32)) - mu
        lb = np.sqrt(r) * z + np.sqrt(1 - r) * g.standard_normal(z.shape, dtype=np.float32)
        a, b = P.disc(la, c), P.disc(lb, c)
        a = np.where(g.random(z.shape) < tau, b, a)
        za, zb, zc, d2 = P.stats(a, b)
        _, p = P.perm(g, d2)
        rj += [(np.abs(za) >= P.Z).sum(), (np.abs(zb) >= P.Z).sum(), (np.abs(zc) >= P.Z).sum(), (p <= .05).sum()]
        P.guard()
    rows.append(dict(sigma=sg, rho=r, ties=t, **{f'size_{x}': rj[j] / 10000 for j, x in enumerate('abcd')}))
x = pd.DataFrame(rows)
x.to_csv('ptest_hetero2.csv', index=False)
print(x.round(4).to_string(index=False))
print('CPU', round(time.process_time()))
```

</details>
