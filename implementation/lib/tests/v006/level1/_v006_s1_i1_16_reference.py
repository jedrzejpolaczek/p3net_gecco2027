"""Rachunek referencyjny do `test_W_D15_tost_default_seed_is_tost_seed_v006` (I1-16, runda G4d-7). Nie jest testem
(nazwa z `_`, pytest go nie zbiera); uruchomienie: `python -I _v006_s1_i1_16_reference.py`, ~2,5 min.

Bootstrap referencyjny autora testów 1 (nie kod implementacji): w każdej warstwie losowanie par ze zwracaniem (te same
indeksy dla obu ramion), 4 000 prób, T* = średnia δ Cliffa po warstwach, CI = kwantyle 5 % / 95 %, strumień
`default_rng([seed, 3])`. Wynik autora 2026-11-28: przy 60 parach na warstwę 3 483 różne T*, 0 z 40 seedów (1–40) z tym
samym CI co 20261122; przy 30 parach (dane testu) 2 954 różne T*, 0 z 10 seedów (1–10).
"""
import random
import numpy as np

N_PAIRS = 30          # 30 = dane testu; 60 = wariant z rachunku
SEEDS = range(1, 11)  # przy N_PAIRS = 60: range(1, 41)

def data():
    r = random.Random(20261128)
    return {f"k{k}": [(r.randint(0, 300), r.randint(0, 300)) for _ in range(N_PAIRS)] for k in range(10)}

def delta(a, b):
    s = np.sign(b[None, :] - a[:, None])
    return s.mean()

def ci(d, seed, method):
    rng = np.random.default_rng([seed, 3])
    arrs = [np.array(v) for v in d.values()]
    T = np.empty(4000)
    for t in range(4000):
        vals = []
        for x in arrs:
            idx = rng.integers(0, len(x), len(x))
            vals.append(delta(x[idx, 0], x[idx, 1]))
        T[t] = np.mean(vals)
    return tuple(np.quantile(T, [0.05, 0.95], method=method)), T

d = data()
for method in ("linear",):
    ref, T = ci(d, 20261122, method)
    same = sum(ci(d, s, method)[0] == ref for s in SEEDS)
    print(method, "ref", ref, "distinct T*", len(np.unique(T)), "same as ref among SEEDS:", same)
