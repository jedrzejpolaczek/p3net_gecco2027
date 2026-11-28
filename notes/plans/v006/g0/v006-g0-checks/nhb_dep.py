"""Light check L2 (NAS-HPO-Bench-II, 12-epoch table): how often does the best value of g change when v changes?

Variables as in our encoding: 6 cell edges (4 ops each, the benchmark's cellcode digits), lr (8), batch (6).
f1 = 100 - valid_acc after 12 epochs, f2 = total_trainval_time; v005 reads seed 222 only (API default seed).
D_argmin(g <- v) / D_rank(g <- v): over contexts (other 6 variables) and pairs of values of v, fraction in which the
best value of g / any comparison between two values of g differs (definitions as in fcnet_dep.py).
Noise reference N(g): the same between two seeds (555 vs 888) on full contexts.
"""
import itertools
import pickle
import sys
from pathlib import Path

import numpy as np

ROOT = Path(sys.argv[1])  # implementation/experiments/data/cache/nashpobench2
bench = pickle.load(open(ROOT / "bench12.pkl", "rb"))
cellinfo = pickle.load(open(ROOT / "cellinfo.pkl", "rb"))
LRS = [0.003125, 0.00625, 0.0125, 0.025, 0.05, 0.1, 0.2, 0.4]
BSS = [16, 32, 64, 128, 256, 512]
NAMES = ["e0", "e1", "e2", "e3", "e4", "e5", "lr", "batch"]
SHAPE = (4,) * 6 + (8, 6)


def table(metric, seed):
    T = np.empty(SHAPE)
    vals = bench[metric]
    for ops in itertools.product(range(4), repeat=6):
        code = f"{ops[0]}|{ops[1]}{ops[2]}|{ops[3]}{ops[4]}{ops[5]}"
        h = cellinfo["hash"][code]
        for i, lr in enumerate(LRS):
            for j, bs in enumerate(BSS):
                T[ops + (i, j)] = vals[(h, lr, bs, seed)]
    return T


def d_argmin(F, g, v):
    A = np.moveaxis(F, (g, v), (-2, -1))
    am = A.argmin(axis=-2)  # ..., v
    # pairwise: mean over pairs (a < b) of values of v of [argmin_g at v=a != argmin_g at v=b];
    # comparable with the noise reference, which compares one pair of tables
    k = am.shape[-1]
    return float(sum((am[..., a] != am[..., b]).mean() for a in range(k) for b in range(a + 1, k)) / (k * (k - 1) / 2))


def n_argmin(FA, FB, g):
    return float((np.moveaxis(FA, g, -1).argmin(-1) != np.moveaxis(FB, g, -1).argmin(-1)).mean())


# D_rank: the stricter notion eLyMPuS needs (any comparison between two values of g changes); see fcnet_dep.py
def _signs(B):
    k = B.shape[-1]
    return np.stack([np.sign(B[..., i] - B[..., j]) for i in range(k) for j in range(i + 1, k)], -1)


def d_rank(F, g, v):
    S = _signs(np.moveaxis(F, (v, g), (-2, -1)))
    k = S.shape[-2]
    return float(sum((S[..., a, :] != S[..., b, :]).any(-1).mean() for a in range(k) for b in range(a + 1, k))
                 / (k * (k - 1) / 2))


def n_rank(FA, FB, g):
    return float((_signs(np.moveaxis(FA, g, -1)) != _signs(np.moveaxis(FB, g, -1))).any(-1).mean())


def summary(D, N, n):
    pairs = [(g, v) for g in range(n) for v in range(n) if g != v]
    return (f"above noise (D > N + 0.10): {sum(D[g][v] > N[g] + 0.10 for g, v in pairs)}/{len(pairs)}, "
            f"D <= N: {sum(D[g][v] <= N[g] for g, v in pairs)}, D = 0: {sum(D[g][v] == 0 for g, v in pairs)}")


for obj, metric, sign in (("f1 = 100 - valid acc @12", "valid_acc_11", -1.0), ("f2 = trainval time", "total_trainval_time", 1.0)):
    F = sign * table(metric, 222)
    FA, FB = sign * table(metric, 555), sign * table(metric, 888)
    print(f"\n## NHB | {obj}")
    for label, dfun, nfun in (("argmin", d_argmin, n_argmin), ("rank", d_rank, n_rank)):
        noise = {g: nfun(FA, FB, g) for g in range(8)}
        D = [[(0.0 if v == g else dfun(F, g, v)) for v in range(8)] for g in range(8)]
        print(f"noise N_{label}(g) [seed 555 vs 888]:", {NAMES[g]: round(noise[g], 3) for g in range(8)})
        print(f"D_{label}(g <- v) on seed 222 (as v005 reads it), rows g, cols v:")
        print("".ljust(8) + "".join(n.rjust(8) for n in NAMES))
        for g in range(8):
            print(NAMES[g].ljust(8) + "".join(("-" if v == g else f"{D[g][v]:.3f}").rjust(8) for v in range(8)))
        print(f"SUMMARY {label}:", summary(D, noise, 8))
    Fm = sign * (table(metric, 222) + table(metric, 555) + table(metric, 888)) / 3
    print("same on the 3-seed mean, row lr and row batch only:")
    for g in (6, 7):
        print(NAMES[g].ljust(8) + "".join(("-" if v == g else f"{d_argmin(Fm, g, v):.3f}").rjust(8) for v in range(8)))
    if obj.startswith("f1"):
        best_lr = Fm.mean(axis=tuple(range(6))).argmin(axis=0)  # best lr per batch, averaged over architectures
        print("best lr per batch size (3-seed mean, averaged over all 4096 cells):",
              {bs: LRS[i] for bs, i in zip(BSS, best_lr)})


def additive_fit(F):
    """R^2 and max relative residual of F ~ const + sum over variables of a per-value weight (one-hot least squares)."""
    idx = np.indices(F.shape).reshape(len(F.shape), -1).T
    off = np.cumsum([0] + list(F.shape))
    X = np.zeros((idx.shape[0], 1 + off[-1]))
    X[:, 0] = 1
    for j in range(len(F.shape)):
        X[np.arange(idx.shape[0]), 1 + off[j] + idx[:, j]] = 1
    y = F.ravel()
    w, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = y - X @ w
    return 1 - res.var() / y.var(), float(np.max(np.abs(res) / np.abs(y)))


T = (table("total_trainval_time", 222) + table("total_trainval_time", 555) + table("total_trainval_time", 888)) / 3
for name, G in (("f2 (3-seed mean)", T), ("log f2 (3-seed mean)", np.log(T))):
    r2, mx = additive_fit(G)
    print(f"additivity of {name} over the 8 variables: R^2 = {r2:.4f}, max relative residual = {mx:.3f}")
