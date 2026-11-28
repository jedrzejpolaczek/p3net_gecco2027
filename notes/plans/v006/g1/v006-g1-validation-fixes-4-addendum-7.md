# v006 G1: siódmy aneks do `v006-g1-validation-fixes-4.md` (próba przejścia z T na T′)

Data: 2026-11-23. **Wynik: kontrola (b) nie przeszła, więc przejścia na T′ nie przygotowano.** Decyzja należy do autora. Rejestr, plan, `CLAUDE.md`, `refs.bib`, rozdziały i pozostałe pliki są bez zmian. Plik `v006-g1-registry-entries-tprime-proposed.md` **nie powstał**, bo punkt 6 polecenia dopuszcza wpisy tylko po przejściu (a) i (b).

**Do decyzji autora obowiązuje wpis T/T′ z rejestru: werdykty na T, T′ obok.** To stan zapisany, a nie nowy wybór ani cichy powrót.

Wszystkie wyniki są **syntetyczne**. Nie czytano instancji docelowych ani rekordów v005, nie uruchomiono runów ani pilotaży. Skróty: `rej:N` = `v006-g1-decisions.md`. **(B)** = studentyzowany test permutacyjny. **(A)** = ta sama statystyka z rozkładem normalnym. **T** = średnie δ ze wszystkich n² porównań. **T′ = d_b** = średnie δ bez porównań i = j (Cliff 1993, s. 502, wzór 11).

**NIESPRAWDZONE, bo rachunek zatrzymano po (b):** (c) TOST na T′, (d) MDE i moc, (e) reguła EX4 na T′, porównanie SE z wariancją Cliffa (wzór 16), obciążenie bootstrapu przy ρ = 0,95. Kod tych etapów jest w załączniku, ale nie został wykonany.

## 1. Wynik każdej reguły

| Reguła | Wynik dla T′ | T na tych samych zbiorach |
|---|---|---|
| **(a) Rozmiar (B)**, 175 komórek, R = 1 000, ponownie R = 10 000 | **PRZESZŁA:** 8 komórek > 0,0638, po ponownym rachunku maks. **0,0577** ≤ 0,060 | 5 komórek > 0,0638 w pierwszym przebiegu; w 8 komórkach T′ maks. 0,0560 |
| **(b) FWER i błąd kierunku**, 62 układy, R = 2 000, ponownie R = 20 000 | **NIE PRZESZŁA:** 6 układów > 0,0597; 5 w tolerancji, **1 z wynikiem 0,0631 > 0,060** | w tym układzie **0,05985** |
| (c) TOST | nie policzono | nie policzono |
| (d) MDE i moc | nie policzono | bez zmian: A1 |
| (e) EX4 | nie policzono | bez zmian: EX4 |

### 1.1 Układy powtórzone w (b), R = 20 000, seed `[20261122, 1340, id]`

| Układ | σ | ρ | Prawdziwe H0 | T | **T′** | (A) na T′ | Werdykt T′ |
|---|---|---|---|---|---|---|---|
| 0 | 1 | 0 | H1, H2, H3 | 0,0480 | 0,0482 | 0,0474 | w tolerancji O1 |
| 18 | 1 | 0,85 | H3 | 0,0480 | 0,0475 | 0,0362 | w tolerancji O1 |
| **40** | **2** | **0,95** | **H1, H2, H3** | **0,0599** | **0,0631** | 0,0460 | **stop do decyzji autora** |
| 43 | 2 | 0,95 | H3 | 0,0532 | 0,0570 | 0,0410 | w tolerancji O1 |
| 44 | 2 | 0,95 | H1 | 0,0559 | 0,0589 | 0,0428 | w tolerancji O1 |
| 46 | 1 | 0,95 | H2, H3 | 0,0504 | 0,0506 | 0,0263 | w tolerancji O1 |

**Układ 40.** T′ = 0,0631, 95 % CI [0,0597; 0,0665]. T = 0,0599 (dokładnie 0,05985), 95 % CI [0,0565; 0,0631]. Przedziały są normalne i liczone osobno, więc nie są testem różnicy T′ − T.

**Błąd kierunku.** Największa liczba odrzuceń ze złym znakiem przy δ = 0,04 to 1 na 2 000 zbiorów (układy 50 i 52, ρ = 0,5), tak samo dla T i T′.

**Nowa informacja o obecnym teście na T [WNIOSEK].** A1 podaje dla tego układu 0,0580 (R = 20 000, inny seed). Tu T ma 0,05985, czyli nadal ≤ 0,060, ale blisko progu. Dwa niezależne przebiegi łącznie dają ≈ 0,0589, 95 % CI [0,0566; 0,0612]. Zdanie „do 0,0580” w A1 pokazuje więc jedną z dwóch estymat.

## 2. Co ustalono niezależnie od wyniku

**Estymator [RACHUNEK].** δ′_k = Σ_{i≠j} sign(b_j − a_i) / (n_k(n_k − 1)) = (n_k δ_k − D_k)/(n_k − 1). Macierzowa postać T′ i V po zamianach zgadza się z rachunkiem bezpośrednim (różnica ≤ 3,2·10⁻⁸ na 100 zamianach).

**SE = 0 dla (B) na T′.**

| Przypadek | z′ | p |
|---|---|---|
| SE = 0, T′ = 0 | 0 | 1, bez permutacji |
| SE = 0, T′ ≠ 0 | sign(T′)·∞ | z 1 999 zamian; z\* = ±∞ przy SE\* = 0 i T′\* ≠ 0, z\* = 0 przy SE\* = 0 i T′\* = 0 |
| SE > 0, T′ = 0 | 0 | 1, bo każde \|z\*\| ≥ 0 |
| SE > 0, T′ ≠ 0 | T′/SE | z 1 999 zamian |

Przegląd wszystkich tablic n = 2, 3, 4 o wartościach 1–3 (7 371 przypadków): SE = 0 z T′ ≠ 0 w 122, SE = 0 z T′ = 0 w 117, a T′ = 0 przy T ≠ 0 w 96. Dla pełnego rozdzielenia 9 warstw p = 0,0005. Dla n = 2 z przesunięciem o 1 p = 0,5015.

**Test na T′ jest naszą modyfikacją.** Konietschke i Pauly 2012 definiują statystykę przez p̂ zawierające i = j (PDF s. 4, wzór 2.1), więc ich twierdzenia nie obejmują T′.

**Granica B′ [dowód].** Niech I to c par identycznych. Dla i ≠ j z I: sign(v_j − v_i) + sign(v_i − v_j) = 0, więc c(c − 1) uporządkowanych porównań sumuje się do zera. Pozostałych jest n(n − 1) − c(c − 1), każde ma moduł ≤ 1. Stąd **|δ′_k| ≤ B′_k = (n_k − c_k)(n_k + c_k − 1)/(n_k(n_k − 1))**. Test: 34 352 tablice w ułamkach dokładnych, 0 naruszeń, a 446 tablic z przeglądu pełnego osiąga granicę.

**Próg 33/118 ma znaczenie „s ≥ 0,85” tylko przy n = 60.** Najmniejsze s dające „low information” przy równych warstwach: n = 60: 0,85; 59: 0,864; 55: 0,855; 50: 0,86; 40: 0,875; 30: 0,867; 20: 0,90. Gdyby T′ było przyjęte, trzeba to ujawnić.

**Bootstrap z pominięciem kopii.** Definicja: δ′\*_k = [Σ_ij c_i c_j S_ij − Σ_i c_i² S_ii] / (n² − Σ_i c_i²). Mianownik 0 oznacza, że wylosowano jeden seed. Taką replikację proponuję odrzucić, a przy < 95 % ważnych replikacji nie podawać werdyktu TOST. Prawdopodobieństwo braku porównań w warstwie to n^(1−n). **Kodu nie wykonano na siatce (c).**

## 3. Warianty do decyzji autora

| Wariant | Treść | Reguły | Dodatkowy koszt | Ryzyko |
|---|---|---|---|---|
| **W1 (rekomendacja)** | **Werdykty zostają na T, T′ obok, opisowo** (obecny wpis) | T ma w układzie 40 wartość ≤ 0,060 w obu przebiegach | 0 | T jest obciążone przy wysokim ρ o ≈ 0,005 (Cliff 1993, s. 502); trzeba to ujawnić |
| W2 | T′ z (B) i zmianą tolerancji O1 | wymaga podniesienia progu po wyniku | (c), (d), (e), diagnostyki ≈ 15 CPU-min [SZACUNEK] | druga zmiana progu po obejrzeniu danych |
| W3 | T′ z testem normalnym (A) jako testem głównym | na policzonych danych (A) ma po ponownym rachunku ≤ 0,0519 w (a) i ≤ 0,0474 w (b), ale regułę dla (A) przyłożono tu po wyniku | ≈ 15 CPU-min plus pełna kontrola (A) | wybór testu po wyniku; moc i zachowawczość nieznane |
| W4 | T′ z (B) i wariancją Cliffa (wzór 16) | nowa procedura, pełna kontrola (a) i (b) | ≥ 92 CPU-min [SZACUNEK z tego przebiegu], plus droższe SE w każdej zamianie | źródło dotyczy d_b, ale nie permutacji ani K warstw; nie wiadomo, czy usunie inflację |

**Rekomendacja: W1.** Tylko ten wariant nie wymaga zmiany progu ani testu po obejrzeniu wyniku. Ceną jest znane małe obciążenie T, które raportujemy razem z T′.

**Trzy zarzuty recenzenta.**
1. *„Używacie obciążonego estymatora, choć znacie lepszy.”* Tak, jawnie. T′ jest raportowane obok, a T′ w teście (B) przekroczyło ustaloną tolerancję.
2. *„0,0631 od 0,060 dzieli mniej niż dwa błędy MC.”* Tak, ale reguła porównuje wartość punktową i została ustalona przed danymi, więc jej nie zmieniam.
3. *„T też jest blisko progu.”* Tak: 0,0599 i 0,0580 w dwóch przebiegach. A1 powinno to pokazać (§4).

## 4. Propozycje poprawek niezależne od T′, niewprowadzone

#### R1 · `v006-g1-source-extracts.md:44`
**Przed:**
> **Czego źródło nie obejmuje:** K warstw, reguły SE = 0 (u nich σ² > 0 jest założeniem) ani T′.

**Po:**
> **Czego źródło nie obejmuje:** K warstw ani T′. Twierdzenia zakładają σ² > 0, a Remark 2 (PDF s. 6, nadruk 1363) zaleca zastąpić σ̂ lub σ̂τ równe 0 przez 1/n. Nasza reguła SE = 0 jest inna.

#### R2 · `rej:233`
**Przed:**
> Przy σ = 2 i ρ = 0,95 ma realną inflację do **0,0580** (95 % CI [0,0548; 0,0612], R = 20 000).

**Po:**
> Przy σ = 2 i ρ = 0,95 ma realną inflację: **0,0580** i **0,05985** w dwóch niezależnych przebiegach R = 20 000, łącznie ≈ 0,0589 (95 % CI [0,0566; 0,0612]).

Zdania do prerejestracji i Limitations w A1 (`rej:235`, `rej:237`) wymagają tej samej zmiany, jeśli autor przyjmie R2.

## 5. Miejsca zależne od T, gdyby autor wybrał T′

Przed/po przygotuję dopiero po wyborze wariantu, bo ich treść zależy od testu i progu.

| Miejsce | `rej` | Co by się zmieniło |
|---|---|---|
| A1 | 210–240 | statystyka, kroki 3–8, W, MDE, zakres FWER, zdania do prerejestracji i Limitations |
| TOST | 373–386 | bootstrap, B̄ → B̄′, próg 33/118, raport, W |
| T/T′ | 388–395 | role T i T′ |
| M1 | 397–406 | N_B według B′ |
| R2-D1, R2-D9 | 426–433, 508–515 | test i MDE |
| Plan (b-1) | 665–684 | H1′, H2′ |
| EX4 | 686–699 | T_q → T′_q |
| A10 | 330–345 | zakresy MDE w strefach |
| R3-SRC | 828–833 | sprawa otwarta T / T′ |

## 6. Podsumowanie

**Liczby zmienione względem T:** na razie żadna w rejestrze. Nowe pomiary: rozmiar (B) na T′ maks. 0,0577, FWER T′ maks. 0,0631, drugi pomiar T w układzie 40: 0,05985.

**Koszt:** ≤ 7 943 CPU-s ≈ **132,4 CPU-min z limitu 160**. W tym do 39 CPU-min to górna granica przerwanego pierwszego podejścia do (b), którego wyników nie zapisano. Limit podniósł autor z 90 do 160.

**Czego nie policzono:** (c), (d), (e), porównanie SE z wzorem 16, obciążenie bootstrapu, pełna reguła dla (A) na T′, test różnicy T′ − T w układzie 40.

**Ryzyka:** wynik dotyczy jednego skrajnego układu syntetycznego (σ = 2, ρ = 0,95). Jego przyczyny nie zbadano. Rozmiar przy tym układzie jest blisko progu dla obu statystyk, więc o werdykcie rozstrzyga różnica rzędu 2 błędów MC.

**Co autor ma zatwierdzić:**
1. Wariant W1, W2, W3 albo W4.
2. Czy wprowadzić poprawkę R1 do wyciągu ze źródeł.
3. Czy wprowadzić poprawkę R2 i odpowiadające zdania w A1.
4. Przy W2–W4: nowy limit CPU na brakujące etapy.

## Załącznik: rachunki

Seed główny 20261122. Środowisko: Python 3.13.5, NumPy 2.3.4, SciPy 1.16.2, pandas 2.3.3, `PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 OMP_NUM_THREADS=1`, `R12_PROCS=4` od etapu (b). Katalog roboczy poza repozytorium zawiera `pt2.py`, `pt3.py`, `r4_power.py`, `r6_mde_b.csv`, `r5_mde_cells.csv` oraz CSV siatki z porównania-3.

```
python r12.py check
python r12.py pilot && python r12.py pilot_c
python r12.py a && python r12.py a2
python r12.py b && python r12.py b2     # b2 kończy się kodem 5: układ 40 > 0,060
# nie wykonano: python r12.py c; d; e; diag
```

SHA-256: `r12.py` `3bf72b5e80f8c67a5836b54248ea9b513d40dcd323f0bca79587e8bba1ceec21`; `r12_a.csv` `a0fb45878f8f9433e837dc0f152f06f126a78ba16ecda8263d9ebe8eb44aaec8`; `r12_a2.csv` `f04ad3d86a91046a2e1f45a841a3c771436d0ca06087b7e767fccb3b4f89b489`; `r12_b.csv` `4b1403678075204507e5afab83c372b661918fd1ec8265a31dac1bd86e588be9`; `r12_b2.csv` `830a736ba13055730fa9cfac7bee54601ad08cea0c830bb1594bfdcd0591c8b9`; `r12_ledger.json` `bb49f72de934fd9a287930b85e5bcee40587c6294e515cc240edbe53fcfc6ee5`.

<details><summary>r12.py</summary>

```python
"""Addendum 7: verdicts on T' = d_b (Cliff 1993, eq. 11). SYNTHETIC ONLY: no target instance, no v005 record, no run, no pilot.
T and T' are always evaluated on the same datasets and the same swaps / bootstrap indices. Master seed 20261122. CPU ledger r12_ledger.json, limit 9600 s (160 CPU-min, raised by the author after the first attempt at stage b).
Usage: r12.py check | pilot | a | a2 | b | b2 | c | d | e | diag"""
import itertools
import json
import os
import sys
import time
from fractions import Fraction as F
from multiprocessing import Pool

import numpy as np
import pandas as pd
from scipy.stats import norm, rankdata

import pt2 as P
import pt3
import r4_power as Q

SEED, LIMIT, LEDGER, N = 20261122, 9600., 'r12_ledger.json', 60
ZC = norm.ppf(.975)
THR_A, TOL, THR_B = .05 + 2 * np.sqrt(.05 * .95 / 1000), .060, .0597
LOW = F(33, 118)
MID = F(147, 1000)
CFG = [('H1,H2,H3', (1, 2, 3)), ('H2,H3', (2, 3)), ('H2', (2,)), ('H3', (3,)), ('H1', (1,))]
FW_CELLS = [('ad3', 1., r, n, u, .20) for r in (0, .5, .7, .85) for n, u in CFG] + [('ad4', 2., r, n, u, .20) for r in (0, .5, .7, .85, .95) for n, u in CFG] + \
           [('ad4', 1., .95, n, u, .20) for n, u in CFG] + [('dir', 1., r, n, u, .04) for r in (.5, .85, .95) for n, u in CFG[1:]]
FW_CELLS = [(i, *c) for i, c in enumerate(FW_CELLS)]


def spent():
    return sum(json.load(open(LEDGER)).values()) if os.path.exists(LEDGER) else 0.


def book(stage, cpu):
    s = json.load(open(LEDGER)) if os.path.exists(LEDGER) else {}
    s[f'{stage}_{int(time.time())}'] = cpu
    json.dump(s, open(LEDGER, 'w'))
    print(f'[{stage}] CPU {cpu:.1f} s; total {spent():.1f} of {LIMIT:.0f} s', flush=True)


def need(stage, fc):
    print(f'[{stage}] forecast {fc:.0f} s; spent {spent():.0f} s', flush=True)
    if spent() + fc > LIMIT:
        sys.exit(f'STOP before {stage}: {spent():.0f} + {fc:.0f} s > {LIMIT:.0f} s')


def pmap(f, jobs, procs=None):
    procs = int(os.environ.get('R12_PROCS', 8)) if procs is None else min(procs, int(os.environ.get('R12_PROCS', 8)))
    with Pool(procs) as p:
        out = p.map(f, jobs, chunksize=1)
    cpu = {}
    for r in out:
        cpu[r['_pid']] = max(cpu.get(r['_pid'], 0), r['_cpu'])
    return [{k: v for k, v in r.items() if not k.startswith('_')} for r in out], sum(cpu.values()) + time.process_time(), [r['_dt'] for r in out]


def tag(d, t0):
    d.update(_pid=os.getpid(), _cpu=time.process_time(), _dt=time.process_time() - t0)
    return d


def stats(a, b):
    W, gv, sT, sV = pt3.core(a, b)
    dd = np.sign(b - a).astype(np.float32)
    n, K = a.shape[2], a.shape[1]
    sTp = (n * sT - dd.astype(np.float64).mean(2).sum(1)) / (n - 1)
    return W, gv, dd, sT, sV, sTp


def zval(s, v):
    with np.errstate(divide='ignore', invalid='ignore'):
        return np.where(v > 1e-12, s / np.sqrt(np.maximum(v, 1e-300)), np.where(np.abs(s) < 1e-9, 0., np.sign(s) * np.inf))


def perm_both(g, W, gv, dd, sT, sV, sTp, B=1999, block=125, early=True):
    """Studentized within-seed permutation of T and T' on the same swaps; SE* is recomputed. Returns exceedance counts."""
    r, k, n = W.shape[:3]
    zo, zp = zval(sT, sV), zval(sTp, sV)
    zero = sV <= 1e-12
    c, cp = np.zeros(r, int), np.zeros(r, int)
    fix, fixp = zero & (np.abs(sT) < 1e-9), zero & (np.abs(sTp) < 1e-9)
    c[fix], cp[fixp] = B, B
    act = np.where(~(fix & fixp))[0]
    done = 0
    while done < B and len(act):
        q = min(block, B - done)
        aT, aV, aP = np.zeros((len(act), q)), np.zeros((len(act), q)), np.zeros((len(act), q))
        for s in range(k):
            E = (2 * g.integers(0, 2, (n, q), dtype=np.int8) - 1).astype(np.float32)
            psi = W[act, s] @ E + gv[act, s][:, :, None] * E
            dl = psi.sum(1).astype(np.float64) / (2 * n * n)
            s2 = np.einsum('ijk,ijk->ik', psi, psi).astype(np.float64)
            D = (dd[act, s] @ E).astype(np.float64) / n
            aT += dl
            aP += (n * dl - D) / (n - 1)
            aV += np.maximum(s2 / (n * n) - 4 * n * dl * dl, 0) / (n * (n - 1))
        z1, z2 = zval(aT, aV), zval(aP, aV)
        c[act] += ((np.abs(z1) >= np.abs(zo[act])[:, None] * (1 - 1e-9)).sum(1) * (~fix[act]))
        cp[act] += ((np.abs(z2) >= np.abs(zp[act])[:, None] * (1 - 1e-9)).sum(1) * (~fixp[act]))
        done += q
        if early:
            act = act[(c[act] < 100) | (cp[act] < 100)]
    return c, cp


def perm_stat(g, a, b, prime, B=1999):
    """(A) when SE = 0 and the statistic is not 0: within-seed swaps of the statistic alone. a, b: (K, n)."""
    def st(x, y):
        v = []
        for u, w in zip(x, y):
            S = np.sign(w[None] - u[:, None])
            v.append((S.sum() - np.trace(S)) / (len(u) * (len(u) - 1)) if prime else S.mean())
        return float(np.mean(v))
    t, cnt = st(a, b), 0
    for _ in range(B):
        e = [g.random(len(x)) < .5 for x in a]
        cnt += abs(st([np.where(f, w, u) for f, u, w in zip(e, a, b)], [np.where(f, u, w) for f, u, w in zip(e, a, b)])) >= abs(t) - 1e-12
    return (1 + cnt) / (B + 1)


def rej_a(g, a, b, s, v, prime):
    z = zval(s, v)
    r = np.abs(z) >= ZC
    r[np.isinf(z)] = False
    for i in np.where(np.isinf(z))[0]:
        r[i] = perm_stat(g, a[i], b[i], prime) <= .05
    return r


def cell_size(x):
    t0 = time.process_time()
    key, rho, sg, tau, mu, R, extra = x
    g = np.random.default_rng([SEED, *key])
    e = np.zeros(7)
    for i in range(0, R, 100):
        m = min(100, R - i)
        a, b = P.gen(g, m, rho, sg, tau, mu)
        W, gv, dd, sT, sV, sTp = stats(a, b)
        c, cp = perm_both(g, W, gv, dd, sT, sV, sTp)
        rB, rP = c <= 99, cp <= 99
        rA, rQ = rej_a(g, a, b, sT, sV, False), rej_a(g, a, b, sTp, sV, True)
        e += [rB.sum(), rP.sum(), rA.sum(), rQ.sum(), (rB != rP).sum(), (sV <= 1e-12).sum(), float((a == b).mean()) * m]
    return tag(dict(**extra, R=R, B_T=e[0] / R, B_Tp=e[1] / R, A_T=e[2] / R, A_Tp=e[3] / R, discord=e[4] / R, n_se0=int(e[5]), ties_real=e[6] / R), t0)


def cell_power(x):
    t0 = time.process_time()
    key, rho, sg, tau, mu, R, extra = x
    g = np.random.default_rng([SEED, *key])
    e = np.zeros(5)
    for i in range(0, R, 50):
        m = min(50, R - i)
        a, b = P.gen(g, m, rho, sg, tau, mu)
        W, gv, dd, sT, sV, sTp = stats(a, b)
        c, cp = perm_both(g, W, gv, dd, sT, sV, sTp)
        rB, rP = (c <= 99) & (sT > 0), (cp <= 99) & (sTp > 0)
        e += [rB.sum(), rP.sum(), (rB & ~rP).sum(), (rP & ~rB).sum(), (sTp / a.shape[1]).sum()]
    return tag(dict(**extra, R=R, p_T=e[0] / R, p_Tp=e[1] / R, diff=(e[1] - e[0]) / R, se_diff=float(np.sqrt(e[2] + e[3]) / R), mean_Tp=e[4] / R), t0)


def fw_arms(g, m, rho, sg, sh):
    Z = g.standard_normal((m, 9, N))
    sr, cr = np.sqrt(rho), np.sqrt(1 - rho)
    a = Q.disc(sg * (sr * Z + cr * g.standard_normal(Z.shape))).astype(np.float32)
    return a, [Q.disc(sr * Z + cr * g.standard_normal(Z.shape) + s).astype(np.float32) for s in sh]


def holm_c(c2, c3):
    return ((c2 <= c3) & (c2 <= 49)) | ((c3 <= c2) & (c3 <= 49) & (c2 <= 99)), ((c3 <= c2) & (c3 <= 49)) | ((c2 <= c3) & (c2 <= 49) & (c3 <= 99))


def errors(R, T, nulls, m):
    fw, wrong = np.zeros(m, bool), np.zeros(m, bool)
    for j in (1, 2, 3):
        if j in nulls:
            fw |= R[j]
        else:
            wrong |= R[j] & (T[j] < 0)
    return int(fw.sum()), int((fw | wrong).sum()), int(wrong.sum())


def cell_fw(x):
    t0 = time.process_time()
    i, group, sg, rho, name, nulls, d, R, key = x
    s0, s1 = Q.shift_for(0., sg), Q.shift_for(d, sg)
    sh = [s0 if j in nulls else s1 for j in (1, 2, 3)]
    g = np.random.default_rng([SEED, key, i])
    tot = np.zeros((3, 3), int)
    for k in range(0, R, 50):
        m = min(50, R - k)
        a, bs = fw_arms(g, m, rho, sg, sh)
        S = [stats(a, b) for b in bs]
        c1, p1 = perm_both(g, S[0][0], S[0][1], S[0][2], S[0][3], S[0][4], S[0][5])
        res = {}
        for lab, cn, ix in (('T', c1, 3), ('Tp', p1, 5)):
            res[lab] = dict(r1=cn <= 99, gate=(cn <= 99) & (S[0][ix] > 0))
        idx = np.where(res['T']['gate'] | res['Tp']['gate'])[0]
        c2, c3, p2, p3 = (np.full(m, 9999) for _ in range(4))
        if len(idx):
            x2 = perm_both(g, S[1][0][idx], S[1][1][idx], S[1][2][idx], S[1][3][idx], S[1][4][idx], S[1][5][idx])
            x3 = perm_both(g, S[2][0][idx], S[2][1][idx], S[2][2][idx], S[2][3][idx], S[2][4][idx], S[2][5][idx])
            c2[idx], p2[idx], c3[idx], p3[idx] = x2[0], x2[1], x3[0], x3[1]
        for row, (lab, cc2, cc3, ix) in enumerate((('T', c2, c3, 3), ('Tp', p2, p3, 5))):
            r2, r3 = holm_c(cc2, cc3)
            gt = res[lab]['gate']
            tot[row] += errors({1: res[lab]['r1'], 2: r2 & gt, 3: r3 & gt}, {1: S[0][ix], 2: S[1][ix], 3: S[2][ix]}, nulls, m)
        z = [np.abs(zval(S[j][5], S[j][4])) for j in range(3)]
        gate = (z[0] >= ZC) & (S[0][5] > 0)
        lo, hi = np.maximum(z[1], z[2]), np.minimum(z[1], z[2])
        f, bo = lo >= norm.isf(.0125), (lo >= norm.isf(.0125)) & (hi >= ZC)
        r2 = gate & (((z[1] >= z[2]) & f) | bo)
        r3 = gate & (((z[2] >= z[1]) & f) | bo)
        tot[2] += errors({1: z[0] >= ZC, 2: r2, 3: r3}, {1: S[0][5], 2: S[1][5], 3: S[2][5]}, nulls, m)
    d_ = dict(cell=i, group=group, sigma=sg, rho=rho, nulls=name, d_false=d, R=R)
    for row, lab in enumerate(('T', 'Tp', 'A_Tp')):
        d_.update({f'fwer_{lab}': tot[row, 0] / R, f'dir_{lab}': tot[row, 1] / R, f'wrong_{lab}': tot[row, 2] / R})
    return tag(d_, t0)


def boot_all(g, a, b, m=.147, B=4000):
    """a, b: (R, K, n). T*, proper T'* (all comparisons between draws of the same original seed removed), naive T'* (only l = m removed)."""
    r, k, n = a.shape
    I = g.integers(0, n, (B, k, n))
    off = (np.arange(B * k)[:, None] * n).reshape(B, k, 1)
    C = np.bincount((I + off).ravel(), minlength=B * k * n).reshape(B, k, n).astype(np.float32)
    C2 = C * C
    den = n * n - C2.sum(2)
    ok = (den > 0).all(1)
    out = []
    for i in range(r):
        t, p, q = np.zeros((B, k)), np.zeros((B, k)), np.zeros((B, k))
        for s in range(k):
            M = np.sign(b[i, s][None, :] - a[i, s][:, None]).astype(np.float32)
            d = np.diag(M)
            full = ((C[:, s] @ M) * C[:, s]).sum(1).astype(np.float64)
            t[:, s] = full / (n * n)
            p[:, s] = np.divide(full - (C2[:, s] * d).sum(1), den[:, s], out=np.zeros(B), where=den[:, s] > 0)
            q[:, s] = (full - (C[:, s] * d).sum(1)) / (n * (n - 1))
        out.append((np.quantile(t.mean(1), [.05, .95]), np.quantile(p[ok].mean(1), [.05, .95]), np.quantile(q.mean(1), [.05, .95]), float(p[ok].mean()), float(q.mean()), float(ok.mean())))
    return out


def bprime(c, n):
    return F((n - c) * (n + c - 1), n * (n - 1))


def labels_prime(a, b):
    n = a.shape[2]
    cc = (a == b).sum(2).astype(np.int64)
    num = ((n - cc) * (n + cc - 1)).sum(1)          # B' * K * n(n-1)
    den = a.shape[1] * n * (n - 1)
    me = num * MID.denominator < MID.numerator * den
    lo = (~me) & (num * LOW.denominator <= LOW.numerator * den)
    return me, lo, ~(me | lo)


def labels_t(a, b):
    n = a.shape[2]
    cc = (a == b).sum(2).astype(np.int64)
    num = (n * n - cc * cc).sum(1) * 10000
    den = a.shape[1] * n * n
    me = num < 1470 * den
    lo = (~me) & (num <= 2775 * den)
    return me, lo, ~(me | lo)


def boot_fast(g, a, b, B=4000):
    """Same replicates as boot_all for T and proper T'; returns (lo_T, hi_T, lo_Tp, hi_Tp, share of valid replicates) per dataset."""
    r, k, n = a.shape
    I = g.integers(0, n, (B, k, n))
    off = (np.arange(B * k)[:, None] * n).reshape(B, k, 1)
    C = np.bincount((I + off).ravel(), minlength=B * k * n).reshape(B, k, n).astype(np.float32)
    C2 = C * C
    den = (n * n - C2.sum(2)).astype(np.float64)
    ok = (den > 0).all(1)
    safe = np.where(den > 0, den, 1.)
    out = np.zeros((r, 5))
    for i in range(r):
        t, p = np.zeros(B), np.zeros(B)
        for s in range(k):
            M = np.sign(b[i, s][None, :] - a[i, s][:, None]).astype(np.float32)
            full = np.einsum('ij,ij->i', C[:, s] @ M, C[:, s]).astype(np.float64)
            t += full
            p += (full - (C2[:, s] @ np.diag(M)).astype(np.float64)) / safe[:, s]
        t /= k * n * n
        p /= k
        out[i] = *np.quantile(t, [.05, .95]), *np.quantile(p[ok], [.05, .95]), ok.mean()
    return out


TCELLS = [(r, s) for r in (0, .5, .7, .85, .95) for s in (0, .3, .5, .7, .8, .85, .9)]


def cell_tost(x):
    t0 = time.process_time()
    i, rho, s, R = x
    tau, mu, st, _ = P.calib(rho, 1, s, .147)
    g = np.random.default_rng([SEED, 1400, i])
    e = np.zeros(10)
    nb = R // 25
    for _ in range(nb):
        a, b = P.gen(g, 25, rho, 1, tau, mu, 10, N)
        O = boot_fast(g, a, b)
        n_ = a.shape[2]
        K = a.shape[1]
        Sg = np.sign(b[:, :, None, :] - a[:, :, :, None]).astype(np.float64)
        dk_, D_ = Sg.mean((2, 3)), np.sign(b - a).astype(np.float64).mean(2)
        phi_ = Sg.mean(3) + Sg.mean(2) - 2 * dk_[:, :, None]
        sV = (phi_ ** 2).sum(2).sum(1) / (n_ * (n_ - 1))
        sTp = ((n_ * dk_ - D_) / (n_ - 1)).sum(1)
        se = np.sqrt(sV) / K
        eqT = (-.147 < O[:, 0]) & (O[:, 1] < .147)
        eqP = (-.147 < O[:, 2]) & (O[:, 3] < .147) & (O[:, 4] >= .95)
        eqS = (-.147 < sTp / K - 1.645 * se) & (sTp / K + 1.645 * se < .147)
        lm, ll, lp = labels_prime(a, b)
        tm, tl, tp = labels_t(a, b)
        e += [eqT.sum(), (eqT & tm).sum(), (eqT & tl).sum(), (eqT & tp).sum(), eqP.sum(), (eqP & lm).sum(), (eqP & ll).sum(), (eqP & lp).sum(), eqS.sum(), float((a == b).mean()) * 25]
    R2 = nb * 25
    return tag(dict(rho=rho, s=s, R=R2, status=st, eq_T=e[0] / R2, T_mech=e[1] / R2, T_low=e[2] / R2, T_plain=e[3] / R2, eq_Tp=e[4] / R2, Tp_mech=e[5] / R2, Tp_low=e[6] / R2, Tp_plain=e[7] / R2, eq_Tp_ci=e[8] / R2, ties=e[9] / R2), t0)


def grid_cells():
    C = r'C:\Users\jedrz\AppData\Local\Temp\claude\301b028574f597c5\780a3267-3935-4259-b2a5-5a8fc7e0c520\scratchpad\c3'
    d = pd.concat([pd.read_csv(C + r'\pt2_grid.csv'), pd.read_csv(C + r'\pt3_grid_rest.csv')])
    return d[(d.delta == 0) & d.R.notna()].sort_values('idx')


def gen_e(g, R, s_true, S=2, n=30, tau=.4):
    e2 = np.ceil(g.uniform(30, 70, (R, S, n)))
    base = np.exp(g.normal(np.log(80), .55, (R, S, n)))
    v0 = np.minimum(351, np.ceil(e2 + base * np.exp(g.normal(-tau * tau / 2, tau, base.shape))))
    kg = np.minimum(351, np.ceil(e2 + (1 - s_true) * base * np.exp(g.normal(-tau * tau / 2, tau, base.shape))))
    return kg, v0


def fast(a, b):
    n = a.shape[2]
    r = rankdata(np.concatenate([a, b], 2), axis=2)
    ra, rb = r[:, :, :n], r[:, :, n:]
    A = 1 - 2 * (ra - rankdata(a, axis=2)) / n
    Bb = 2 * (rb - rankdata(b, axis=2)) / n - 1
    dk = A.mean(2)
    phi = A + Bb - 2 * dk[:, :, None]
    D = np.sign(b - a).mean(2)
    return dk.mean(1), ((n * dk - D) / (n - 1)).mean(1), (phi ** 2).sum(2) / (n * (n - 1))


def stage_e():
    t0 = time.process_time()
    g = np.random.default_rng([SEED, 1500])
    rows = []
    for st in (0, .02, .04, .06, .08, .10, .12, .15, .20, .30):
        a, b = gen_e(g, 1500, st, 2, 200)
        Tb, Tq, Vb = fast(a, b)
        Vn = Vb.mean() * 200 / 60
        pow_t = 0. if Vn <= 1e-15 else float(norm.cdf(Tb.mean() / np.sqrt(Vn / 10) - ZC))
        pow_p = 0. if Vn <= 1e-15 else float(norm.cdf(Tq.mean() / np.sqrt(Vn / 10) - ZC))
        a, b = gen_e(g, 4000, st)
        T, Tp, V = fast(a, b)
        sp, sd = np.sqrt(V.sum(1)) / 2, np.sqrt(V.mean(1) * (30 / 60) / 10)
        w = sd > 1e-12
        f = lambda x: np.mean(np.where(w, norm.cdf((x - norm.isf(.1) * sp) / np.where(w, sd, 1) - ZC), 0) >= .8)
        rows.append(dict(s=st, delta=float(Tq.mean()), power_T=pow_t, power_Tp=pow_p, rule_T=float(f(T)), rule_Tp=float(f(Tp)), differ=float(np.mean((np.where(w, norm.cdf((T - norm.isf(.1) * sp) / np.where(w, sd, 1) - ZC), 0) >= .8) != (np.where(w, norm.cdf((Tp - norm.isf(.1) * sp) / np.where(w, sd, 1) - ZC), 0) >= .8)))))
    d = pd.DataFrame(rows)
    d.to_csv('r12_e.csv', index=False)
    print(d.round(4).to_string(index=False))
    book('e', time.process_time() - t0)


def cliff16(x, y):
    n = len(x)
    S = np.sign(y[None] - x[:, None]).astype(float)
    M = S.copy()
    np.fill_diagonal(M, 0)
    db = M.sum() / (n * (n - 1))
    di, dj = M.sum(1) / (n - 1) - db, M.sum(0) / (n - 1) - db
    R = M - db
    np.fill_diagonal(R, 0)
    return db, ((n - 1) ** 2 * ((di ** 2).sum() + (dj ** 2).sum() + 2 * (di * dj).sum()) - (R ** 2).sum() - (R * R.T).sum()) / (n * (n - 1) * (n - 2) * (n - 3))


def stage_diag():
    t0 = time.process_time()
    g = np.random.default_rng([SEED, 1600])
    rows = []
    for rho, sg, t in ((0, 1, 0), (.5, 1, 0), (.85, 1, 0), (.95, 1, 0), (.95, 2, 0), (.85, 1, .5), (.95, 1, .5)):
        tau, mu = P.calib(rho, sg, t, .04)[:2]
        for n in (10, 30, 60):
            a, b = P.gen(g, 3000, rho, sg, tau, mu, 1, n)
            a, b = a[:, 0].astype(np.int64), b[:, 0].astype(np.int64)
            T, v16, v0 = [], [], []
            for x, y in zip(a, b):
                S = np.sign(y[None] - x[:, None])
                ia, ib, c = S.sum(1), S.sum(0), int(S.sum())
                ph = (n * (ia + ib) - 2 * c) / n ** 2
                v0.append((ph ** 2).sum() / (n * (n - 1)))
                db, s2 = cliff16(x, y)
                T.append(db)
                v16.append(s2)
            T, v16, v0 = map(np.array, (T, v16, v0))
            rows.append(dict(rho=rho, sigma=sg, ties=t, n=n, var_Tp=T.var(ddof=1), mean_V=v0.mean(), mean_s2_cliff=v16.mean(), ratio_V=v0.mean() / T.var(ddof=1), ratio_cliff=v16.mean() / T.var(ddof=1), neg_cliff=float((v16 < 0).mean())))
    d = pd.DataFrame(rows)
    d.to_csv('r12_var.csv', index=False)
    print(d.round(4).to_string(index=False))
    B = []
    for rho, t in ((.95, .3), (.95, 0), (.5, .3)):
        tau, mu = P.calib(rho, 1, t, .147)[:2]
        a, b = P.gen(g, 40, rho, 1, tau, mu, 10, N)
        O = boot_all(g, a, b)
        Tp = stats(a, b)[5] / 10
        B.append(dict(rho=rho, ties=t, mean_Tp=float(Tp.mean()), boot_proper_minus_Tp=float(np.mean([o[3] for o in O] - Tp)), boot_naive_minus_Tp=float(np.mean([o[4] for o in O] - Tp)), valid=float(np.mean([o[5] for o in O]))))
    x = pd.DataFrame(B)
    x.to_csv('r12_boot.csv', index=False)
    print(x.round(5).to_string(index=False))
    n = [2, 3, 5]
    print('P(no comparison in one stratum) = n^(1-n):', {k: k ** (1 - k) for k in n})
    book('diag', time.process_time() - t0)


def check():
    t0 = time.process_time()
    g = np.random.default_rng([SEED, 1300])
    a, b = P.gen(g, 3, .7, 1.3, .3, .2)
    W, gv, dd, sT, sV, sTp = stats(a, b)
    br = [np.mean([(np.sign(b[r, k][None] - a[r, k][:, None]).sum() - np.trace(np.sign(b[r, k][None] - a[r, k][:, None]))) / 3540 for k in range(9)]) for r in range(3)]
    print('T-prime matrix vs brute, max diff', float(np.abs(sTp / 9 - br).max()))
    mx = 0.
    for _ in range(100):
        E = (2 * g.integers(0, 2, (9, 60)) - 1).astype(np.float32)
        x, y = np.where(E > 0, a[0], b[0]), np.where(E > 0, b[0], a[0])
        sp, sv = 0., 0.
        for s in range(9):
            e = E[s][:, None]
            psi = W[0, s] @ e + gv[0, s][:, None] * e
            dl = psi.sum() / (2 * 3600.)
            sp += (60 * dl - float(dd[0, s] @ e[:, 0]) / 60) / 59
            sv += max(float((psi ** 2).sum()) / 3600 - 240 * dl * dl, 0) / 3540
        qt, qv = 0., 0.
        for u, w in zip(x, y):
            S = np.sign(w[None] - u[:, None]).astype(float)
            qt += (S.sum() - np.trace(S)) / 3540
            ph = (S.sum(1) + S.sum(0)) / 60 - 2 * S.mean()
            qv += (ph ** 2).sum() / 3540
        mx = max(mx, abs(sp - qt), abs(sv - qv))
    print('swapped T-prime and V: matrix vs brute, 100 swaps, max diff', mx)
    tie = np.arange(1., 61)
    sep = lambda u=1: (np.arange(1., 61), np.arange(1., 61) + 60) if u > 0 else (np.arange(1., 61) + 60, np.arange(1., 61))
    cases = [('pełne rozdzielenie 9/9', [sep()] * 9), ('1 rozdzielona + 8 identycznych', [sep()] + [(tie, tie)] * 8), ('9 identycznych', [(tie, tie)] * 9), ('4+, 4−, 1 identyczna', [sep()] * 4 + [sep(-1)] * 4 + [(tie, tie)]),
             ('miara stała w obu ramionach', [(np.ones(60), np.ones(60))] * 9)]
    S2 = [('n = 2, przesunięcie o 1', np.array([[1., 2.]]), np.array([[2., 3.]])), ('n = 2, zamiana wartości', np.array([[1., 2.]]), np.array([[2., 1.]])), ('n = 3, a=(1,2,3), b=(2,3,4)', np.array([[1., 2., 3.]]), np.array([[2., 3., 4.]]))]
    for nm, c in cases:
        x, y = np.array([u for u, _ in c], np.float32)[None], np.array([w for _, w in c], np.float32)[None]
        W_, gv_, dd_, sT_, sV_, sTp_ = stats(x, y)
        c1, cp = perm_both(g, W_, gv_, dd_, sT_, sV_, sTp_, early=False)
        print(f'{nm}: T={sT_[0] / x.shape[1]:.4f} T\'={sTp_[0] / x.shape[1]:.4f} SE={np.sqrt(sV_[0]) / x.shape[1]:.5f} p_B(T)={(1 + c1[0]) / 2000 if not (sV_[0] <= 1e-12 and abs(sT_[0]) < 1e-9) else 1.:.4f} p_B(T\')={(1 + cp[0]) / 2000 if not (sV_[0] <= 1e-12 and abs(sTp_[0]) < 1e-9) else 1.:.4f}')
    for nm, x, y in S2:
        x, y = x.astype(np.float32)[None], y.astype(np.float32)[None]
        W_, gv_, dd_, sT_, sV_, sTp_ = stats(x, y)
        c1, cp = perm_both(g, W_, gv_, dd_, sT_, sV_, sTp_, early=False)
        print(f'{nm}: T={sT_[0]:.4f} T\'={sTp_[0]:.4f} SE={np.sqrt(max(sV_[0], 0)):.5f} p_B(T\')={(1 + cp[0]) / 2000 if not (sV_[0] <= 1e-12 and abs(sTp_[0]) < 1e-9) else 1.:.4f}')
    found = {}
    for n in (2, 3, 4):
        for v in itertools.product(range(1, 4), repeat=2 * n):
            x, y = np.array(v[:n]), np.array(v[n:])
            S = np.sign(y[None] - x[:, None])
            t, tp = S.mean(), (S.sum() - np.trace(S)) / (n * (n - 1))
            ph = n * (S.sum(1) + S.sum(0)) - 2 * S.sum()
            k = ('SE=0' if not ph.any() else 'SE>0', "T'=0" if tp == 0 else "T'≠0", 'T=0' if t == 0 else 'T≠0')
            found[k] = found.get(k, 0) + 1
    print('exhaustive n = 2,3,4, values 1..3, one stratum:', {' '.join(k): v for k, v in sorted(found.items())})
    viol = tight = tot = 0
    for n in (2, 3, 4):
        for v in itertools.product(range(1, 5), repeat=2 * n if n < 4 else 0) if n < 4 else []:
            x, y = np.array(v[:n]), np.array(v[n:])
            S = np.sign(y[None] - x[:, None])
            c_ = int((x == y).sum())
            dp = F(int(S.sum() - np.trace(S)), n * (n - 1))
            viol += abs(dp) > bprime(c_, n)
            tight += abs(dp) == bprime(c_, n)
            tot += 1
    r = np.random.default_rng([SEED, 1301])
    for _ in range(300000 // 10):
        n = int(r.integers(2, 25))
        x, y = r.integers(1, 7, n), r.integers(1, 7, n)
        idx = r.random(n) < r.random()
        y[idx] = x[idx]
        S = np.sign(y[None] - x[:, None])
        c_ = int((x == y).sum())
        viol += abs(F(int(S.sum() - np.trace(S)), n * (n - 1))) > bprime(c_, n)
        tot += 1
    print(f"bound |delta'| <= B': {tot} tables, violations {viol}, exhaustive tables attaining the bound {tight}")
    print('B prime: c=51,n=60', bprime(51, 60), '; c=56', float(bprime(56, 60)), '; c=55', float(bprime(55, 60)))
    tb = []
    for n in (20, 30, 40, 50, 55, 58, 59, 60):
        cmin = next(c for c in range(n + 1) if bprime(c, n) <= LOW)
        cm = next(c for c in range(n + 1) if bprime(c, n) < MID)
        tb.append((n, cmin, round(cmin / n, 4), cm, round(cm / n, 4)))
    print('(n, min c for low-information, s, min c for B\' < .147, s):', tb)
    print('CPU', round(time.process_time() - t0, 1))
    book('check', time.process_time() - t0)


def pilot():
    t0 = time.process_time()
    d = grid_cells().iloc[::35]
    j = [((1305, int(c.idx)), c.rho, c.sigma, c.tau, c.mu, 100, dict(idx=int(c.idx))) for _, c in d.iterrows()]
    o, cpu1, dt1 = pmap(cell_size, j)
    ra = sum(dt1) / (len(j) * 100)
    q = [FW_CELLS[k] for k in range(0, len(FW_CELLS), 4)]
    o, cpu2, dt2 = pmap(cell_fw, [(*c, 30, 1306) for c in q])
    rb = sum(dt2) / (len(q) * 30)
    o, cpu3, dt3 = pmap(cell_tost, [(i, r, s, 25) for i, (r, s) in enumerate(TCELLS[::7])])
    rc = sum(dt3) / (len(dt3) * 25)
    M = pd.read_csv('r6_mde_b.csv')
    forecast = dict(a=175 * 1000 * ra, b=62 * 2000 * rb, c=35 * 500 * rc, d=M.shape[0] * 2 * 300 * ra * 2.5, e=30, diag=90)
    tot = sum(forecast.values())
    json.dump(dict(ra=ra, rb=rb, rc=rc), open('r12_rate.json', 'w'))
    print('CPU-ms per dataset: size %.2f, FWER %.2f, TOST %.2f' % (ra * 1e3, rb * 1e3, rc * 1e3))
    print({k: round(v) for k, v in forecast.items()}, 'sum', round(tot), 's =', round(tot / 60, 1), 'CPU-min, before rechecks')
    book('pilot', cpu1 + cpu2 + cpu3 - 2 * time.process_time())
    print(f'spent {spent():.0f} s; forecast + spent = {(spent() + tot) / 60:.1f} of {LIMIT / 60:.0f} CPU-min')


def pilot_c():
    o, cpu, dt = pmap(cell_tost, [(i, r, s, 25) for i, (r, s) in enumerate(TCELLS[::7])])
    r = json.load(open('r12_rate.json'))
    r['rc'] = sum(dt) / (len(dt) * 25)
    json.dump(r, open('r12_rate.json', 'w'))
    print('TOST CPU-ms per dataset %.2f; forecast c %.0f s' % (r['rc'] * 1e3, 35 * 500 * r['rc']))
    book('pilot_c', cpu)


def rate_b():
    q = [FW_CELLS[k] for k in range(0, len(FW_CELLS), 4)]
    o, cpu, dt = pmap(cell_fw, [(*c, 30, 1306) for c in q])
    print('procs', os.environ.get('R12_PROCS', 8), 'FWER CPU-ms per dataset %.2f; full stage %.0f s' % (sum(dt) / (len(q) * 30) * 1e3, 62 * 2000 * sum(dt) / (len(q) * 30)))
    book('rate_b', cpu)
    return sum(dt) / (len(q) * 30)


def stage_a():
    r = json.load(open('r12_rate.json'))
    need('a', 175 * 1000 * r['ra'] * 1.25 + 30)
    d = grid_cells()
    j = [((1310, int(c.idx)), c.rho, c.sigma, c.tau, c.mu, 1000, dict(idx=int(c.idx), rho=c.rho, ties=c.ties, sigma=c.sigma, tau=c.tau, mu=c.mu)) for _, c in d.iterrows()]
    o, cpu, dt = pmap(cell_size, j)
    x = pd.DataFrame(o)
    x['ms'] = np.array(dt) / 1000 * 1000
    x.to_csv('r12_a.csv', index=False)
    for c in ('B_T', 'B_Tp', 'A_T', 'A_Tp'):
        print(c, 'min/median/max', x[c].min(), x[c].median(), x[c].max(), '; cells >', round(THR_A, 4), int((x[c] > THR_A).sum()))
    print('discordant decisions: mean', x.discord.mean(), 'max', x.discord.max(), '; SE = 0 datasets', int(x.n_se0.sum()))
    book('a', cpu)


def stage_a2():
    x = pd.read_csv('r12_a.csv')
    f = x[x.B_Tp > THR_A]
    fc = float((f.ms / 1000 * 10000).sum() * 1.3 + 20)
    print('flagged cells for T-prime:', len(f))
    if f.empty:
        pd.DataFrame().to_csv('r12_a2.csv')
        return
    need('a2', fc)
    j = [((1320, int(c.idx)), c.rho, c.sigma, c.tau, c.mu, 10000, dict(idx=int(c.idx), rho=c.rho, ties=c.ties, sigma=c.sigma, first_T=c.B_T, first_Tp=c.B_Tp)) for _, c in f.iterrows()]
    o, cpu, _ = pmap(cell_size, j)
    y = pd.DataFrame(o)
    y['pass_Tp'] = y.B_Tp <= TOL
    y.to_csv('r12_a2.csv', index=False)
    print(y[['idx', 'rho', 'ties', 'sigma', 'first_T', 'first_Tp', 'B_T', 'B_Tp', 'A_Tp', 'pass_Tp']].round(4).to_string(index=False))
    print('max T-prime', y.B_Tp.max(), '; rule (a):', 'PASS' if y.pass_Tp.all() else 'FAIL')
    book('a2', cpu)


def stage_b():
    r = json.load(open('r12_rate.json'))
    need('b', 62 * 2000 * r['rb'] * 1.2 + 30)
    CP = 'r12_b_cp.jsonl'
    have = {}
    if os.path.exists(CP):
        for line in open(CP):
            q = json.loads(line)
            have[q['cell']] = q
    todo = [(*c, 2000, 1330) for c in FW_CELLS if c[0] not in have]
    print('checkpointed', len(have), 'to do', len(todo), flush=True)
    cpu_by_pid = {}
    with Pool(int(os.environ.get('R12_PROCS', 4))) as p, open(CP, 'a') as f:
        for q in p.imap_unordered(cell_fw, todo, chunksize=1):
            cpu_by_pid[q.pop('_pid')] = q.pop('_cpu')
            q['_dt'] = q['_dt']
            have[q['cell']] = q
            f.write(json.dumps(q) + chr(10))
            f.flush()
            print('cell', q['cell'], 'done', len(have), 'of', len(FW_CELLS), 'dt', round(q['_dt']), flush=True)
    cpu = sum(cpu_by_pid.values()) + time.process_time()
    rows = [have[c[0]] for c in FW_CELLS]
    dt = [r['_dt'] for r in rows]
    x = pd.DataFrame([{k: v for k, v in r.items() if not k.startswith('_')} for r in rows])
    x['ms'] = np.array(dt) / 2
    x['err_T'] = np.where(x.group == 'dir', x.dir_T, x.fwer_T)
    x['err_Tp'] = np.where(x.group == 'dir', x.dir_Tp, x.fwer_Tp)
    x['flag'] = x.err_Tp > THR_B
    x.to_csv('r12_b.csv', index=False)
    print('max error T', x.err_T.max(), '; T-prime', x.err_Tp.max(), '; flagged T-prime', int(x.flag.sum()), 'of', len(x), '; max wrong sign T-prime', x.wrong_Tp.max(), '; A on T-prime max', np.where(x.group == 'dir', x.dir_A_Tp, x.fwer_A_Tp).max())
    print(x[x.flag][['cell', 'group', 'sigma', 'rho', 'nulls', 'err_T', 'err_Tp']].to_string(index=False))
    book('b', cpu)


def stage_b2():
    x = pd.read_csv('r12_b.csv')
    f = x[x.flag]
    print('flagged', len(f))
    if f.empty:
        pd.DataFrame().to_csv('r12_b2.csv')
        return
    fc = float((f.ms / 1000 * 20000).sum() * 1.15 + 30)
    print('recheck forecast', round(fc), 'spent', round(spent()))
    if spent() + fc > LIMIT:
        print('RECHECK DOES NOT FIT: no verdict. Cost per cell:', {int(c): round(m / 1000 * 20000) for c, m in zip(f.cell, f.ms)})
        sys.exit(6)
    M = {c[0]: c for c in FW_CELLS}
    o, cpu, _ = pmap(cell_fw, [(*M[int(c)], 20000, 1340) for c in f.cell], min(8, max(2, 2 * len(f))))
    y = pd.DataFrame(o)
    y['err_T'] = np.where(y.group == 'dir', y.dir_T, y.fwer_T)
    y['err_Tp'] = np.where(y.group == 'dir', y.dir_Tp, y.fwer_Tp)
    y['verdict'] = np.where(y.err_Tp <= TOL, 'within O1 tolerance', 'STOP: author decision')
    y.to_csv('r12_b2.csv', index=False)
    print(y[['cell', 'group', 'sigma', 'rho', 'nulls', 'err_T', 'err_Tp', 'wrong_Tp', 'verdict']].round(4).to_string(index=False))
    book('b2', cpu)
    if (y.err_Tp > TOL).any():
        sys.exit(5)


def stage_c():
    r = json.load(open('r12_rate.json'))
    need('c', 35 * 500 * r['rc'] * 1.25 + 30)
    o, cpu, _ = pmap(cell_tost, [(i, a, b, 500) for i, (a, b) in enumerate(TCELLS)])
    x = pd.DataFrame(o)
    x.to_csv('r12_c.csv', index=False)
    print(x.round(3).to_string(index=False))
    book('c', cpu)


def stage_d():
    r = json.load(open('r12_rate.json'))
    M = pd.read_csv('r6_mde_b.csv')
    need('d', M.shape[0] * 2 * 300 * r['ra'] * 3.5 + 30)
    J = []
    for _, m in M.iterrows():
        for kind, de in (('d04', .04), ('mde', float(round(m.mde_B, 4)))):
            tau, mu, st, _ = P.calib(m.rho, m.sigma, m.ties, de)
            J.append(((1350, len(J)), m.rho, m.sigma, tau, mu, 300, dict(rho=m.rho, sigma=m.sigma, ties=m.ties, kind=kind, d=de, mde_B=m.mde_B, p04_B=m.p04_B)))
    o, cpu, _ = pmap(cell_power, J)
    x = pd.DataFrame(o)
    x.to_csv('r12_d_cells.csv', index=False)
    C = pd.read_csv('r5_mde_cells.csv')
    rows = []
    for (rho, sg, t), q in x.groupby(['rho', 'sigma', 'ties']):
        a, b = q[q.kind == 'd04'].iloc[0], q[q.kind == 'mde'].iloc[0]
        c = C[(C.rho == rho) & (C.sg == sg) & (C.ties == t)].sort_values('d')
        slope = max(float(np.interp(b.mde_B, (c.d.values[1:] + c.d.values[:-1]) / 2, np.diff(c.pw.values) / np.diff(c.d.values))), 1.)
        rows.append(dict(rho=rho, sigma=sg, ties=t, mde_T=b.mde_B, diff_at_mde=b['diff'], se=b.se_diff, mde_Tp=b.mde_B - b['diff'] / slope, p04_T=a.p04_B, p04_Tp=a.p04_B + a['diff'], diff04=a['diff'], se04=a.se_diff))
    y = pd.DataFrame(rows)
    y.to_csv('r12_d.csv', index=False)
    print(y.round(4).to_string(index=False))
    book('d', cpu)


if __name__ == '__main__':
    {'rate_b': rate_b, 'check': check, 'pilot': pilot, 'pilot_c': pilot_c, 'a': stage_a, 'a2': stage_a2, 'b': stage_b, 'b2': stage_b2, 'c': stage_c, 'd': stage_d, 'e': stage_e, 'diag': stage_diag}[sys.argv[1]]()
```

</details>
