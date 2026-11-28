"""Light check L3 (NAS-Bench-201, as v005 reads it): does the best value / the ordering of edge g change with edge v?

Variables: 6 cell edges, 5 operations each (order and op list of p3net.v005.benchmarks: edges (0,1),(0,2),(1,2),
(0,3),(1,3),(2,3); ops none, skip_connect, nor_conv_1x1, nor_conv_3x3, avg_pool_3x3).
f1 = 100 - valid accuracy of `cifar10-valid` after 200 epochs, mean over the logged seeds (as v005, is_random=False);
f2 = HW-NAS-Bench edgegpu_energy (Jetson TX2), the v005 table results/benchmark_tables/nb201_energy.json.
D_argmin / D_rank as in fcnet_dep.py. Noise N(g) for f1: two single seeds (only contexts in which every cell has
>= 2 seeds). f2 is one number per cell (no repetitions in the table) -> no noise reference.
Additivity of f2: least-squares fit f2 ~ const + sum_e w[e, op_e]; residual reported.
Run twice: all cells, and cells without an input->output path set to +inf (v005 rejects them, so FIHC never picks them).
Tables are cached in argv[3] (npz) after the first, slow load of the nats_bench archive.
"""
import itertools
import json
import sys
from pathlib import Path

import numpy as np

DATA, ENERGY, CACHE = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
OPS = ("none", "skip_connect", "nor_conv_1x1", "nor_conv_3x3", "avg_pool_3x3")
NAMES = ["e01", "e02", "e12", "e03", "e13", "e23"]
SHAPE = (5,) * 6
EDGES = [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (2, 3)]


def arch_str(o):
    o = [OPS[i] for i in o]
    return f"|{o[0]}~0|+|{o[1]}~0|{o[2]}~1|+|{o[3]}~0|{o[4]}~1|{o[5]}~2|"


def has_path(o):
    reach = {0}
    for (s, d), op in sorted(zip(EDGES, o), key=lambda t: t[0][1]):
        if op != 0 and s in reach:
            reach.add(d)
    return 3 in reach


def d_argmin(F, g, v):
    am = np.moveaxis(F, (g, v), (-2, -1)).argmin(axis=-2)
    k = am.shape[-1]
    return float(sum((am[..., a] != am[..., b]).mean() for a in range(k) for b in range(a + 1, k)) / (k * (k - 1) / 2))


def _signs(B):
    k = B.shape[-1]
    with np.errstate(invalid="ignore"):  # inf - inf for two rejected cells -> nan; treat as a tie
        return np.nan_to_num(np.stack([np.sign(B[..., i] - B[..., j]) for i in range(k) for j in range(i + 1, k)], -1))


def d_rank(F, g, v):
    S = _signs(np.moveaxis(F, (v, g), (-2, -1)))
    k = S.shape[-2]
    return float(sum((S[..., a, :] != S[..., b, :]).any(-1).mean() for a in range(k) for b in range(a + 1, k))
                 / (k * (k - 1) / 2))


def n_argmin(FA, FB, g, ok):
    ne = np.moveaxis(FA, g, -1).argmin(-1) != np.moveaxis(FB, g, -1).argmin(-1)
    return float(ne[np.moveaxis(ok, g, -1).all(-1)].mean())


def n_rank(FA, FB, g, ok):
    ne = (_signs(np.moveaxis(FA, g, -1)) != _signs(np.moveaxis(FB, g, -1))).any(-1)
    return float(ne[np.moveaxis(ok, g, -1).all(-1)].mean())


def summary(D, N, n):
    pairs = [(g, v) for g in range(n) for v in range(n) if g != v]
    s = f"D = 0: {sum(D[g][v] == 0 for g, v in pairs)}/{len(pairs)}"
    if N:
        s = (f"above noise (D > N + 0.10): {sum(D[g][v] > N[g] + 0.10 for g, v in pairs)}/{len(pairs)}, "
             f"D <= N: {sum(D[g][v] <= N[g] for g, v in pairs)}, ") + s
    return s


if CACHE.exists():
    z = np.load(CACHE)
    F1, F2, S1, S2, P, nseeds = z["F1"], z["F2"], z["S1"], z["S2"], z["P"], z["nseeds"]
else:
    from nats_bench import create

    api = create(str(DATA), "tss", fast_mode=True, verbose=False)
    energy = json.load(open(ENERGY))["energy"]
    F1, F2 = np.empty(SHAPE), np.empty(SHAPE)
    S1, S2 = np.full(SHAPE, np.nan), np.full(SHAPE, np.nan)
    P, nseeds = np.zeros(SHAPE, bool), np.zeros(SHAPE, int)
    for o in itertools.product(range(5), repeat=6):
        s = arch_str(o)
        idx = api.query_index_by_arch(s)
        F1[o] = 100.0 - api.get_more_info(idx, "cifar10-valid", hp="200", is_random=False)["valid-accuracy"]
        seeds = sorted(api.arch2infos_dict[idx]["200"].get_dataset_seeds("cifar10-valid"))
        nseeds[o] = len(seeds)
        if len(seeds) >= 2:
            S1[o] = 100.0 - api.get_more_info(idx, "cifar10-valid", hp="200", is_random=seeds[0])["valid-accuracy"]
            S2[o] = 100.0 - api.get_more_info(idx, "cifar10-valid", hp="200", is_random=seeds[1])["valid-accuracy"]
        F2[o] = energy[s]
        P[o] = has_path(o)
        api.arch2infos_dict.pop(idx, None)  # keep memory flat
    np.savez(CACHE, F1=F1, F2=F2, S1=S1, S2=S2, P=P, nseeds=nseeds)

print("seeds per cell:", dict(zip(*np.unique(nseeds, return_counts=True))), "| cells with a path:", int(P.sum()))
two = ~np.isnan(S1)
for obj, F in (("f1 = 100 - valid acc (cifar10-valid, 200 ep, seed mean)", F1), ("f2 = edge-GPU energy (HW-NAS-Bench)", F2)):
    for label, mask in (("all cells", np.ones(SHAPE, bool)), ("no-path cells = +inf", P)):
        FF = np.where(mask, F, np.inf)
        print(f"\n## NB201 | {obj} | {label}")
        for m, dfun, nfun in (("argmin", d_argmin, n_argmin), ("rank", d_rank, n_rank)):
            N = {}
            if obj.startswith("f1"):
                A, B = np.where(mask, S1, np.inf), np.where(mask, S2, np.inf)
                N = {g: nfun(A, B, g, two) for g in range(6)}
                print(f"noise N_{m}(g) [seed a vs seed b; contexts where all 5 cells have 2 seeds]:",
                      {NAMES[g]: round(N[g], 3) for g in range(6)})
            D = [[(0.0 if v == g else dfun(FF, g, v)) for v in range(6)] for g in range(6)]
            print(f"D_{m}(g <- v), rows g, cols v:")
            print("".ljust(6) + "".join(n.rjust(8) for n in NAMES))
            for g in range(6):
                print(NAMES[g].ljust(6) + "".join(("-" if v == g else f"{D[g][v]:.3f}").rjust(8) for v in range(6)))
            print(f"SUMMARY {m}:", summary(D, N, 6))

X = np.zeros((5 ** 6, 31))
y = np.empty(5 ** 6)
for r, o in enumerate(itertools.product(range(5), repeat=6)):
    X[r, 0] = 1
    for e, op in enumerate(o):
        X[r, 1 + 5 * e + op] = 1
    y[r] = F2[o]
w, *_ = np.linalg.lstsq(X, y, rcond=None)
res = y - X @ w
print(f"\nf2 additive fit (const + per-edge op weights): R^2 = {1 - res.var() / y.var():.4f}, "
      f"max |residual| = {np.abs(res).max():.3f}, median |residual| = {np.median(np.abs(res)):.3f}, "
      f"f2 range {y.min():.3f}-{y.max():.3f}")
