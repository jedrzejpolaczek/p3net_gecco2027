"""Light check L1 (FCNet): how often does the best value of variable g change when variable v changes?

For every ordered pair (g, v) and objective, over all contexts (values of the other 7 variables) and all pairs (a, b)
of values of v:
  D_argmin = fraction in which the best value of g differs between v = a and v = b;
  D_rank   = fraction in which ANY comparison between two values of g differs (what eLyMPuS's stored answers need).
Noise reference: the same table split into two halves of the 4 training seeds (A = seeds 0,1; B = seeds 2,3);
  N_argmin(g), N_rank(g) = fraction of full contexts (all 8 other variables fixed) in which the best value / any
  comparison of g differs between A and B.
If D_argmin(g<-v) is not clearly above the noise level, the "dependency" cannot be told apart from seed noise.
Also: one-pass coordinate descent (each variable optimised once, random order, from the worst configuration),
as in Pushak & Hoos (TELO 2022), on the seed-mean table: rank of the result.
"""
import itertools
import sys
from pathlib import Path

import numpy as np


ROOT = Path(sys.argv[1])  # implementation/experiments/data/cache/fcnet
NAMES = ["n_units_1", "n_units_2", "activation_fn_1", "activation_fn_2", "dropout_1", "dropout_2",
         "init_lr", "lr_schedule", "batch_size"]
VALUES = [["16", "32", "64", "128", "256", "512"]] * 2 + [["tanh", "relu"]] * 2 + [["0.0", "0.3", "0.6"]] * 2 + \
         [["0.0005", "0.001", "0.005", "0.01", "0.05", "0.1"], ["cosine", "const"], ["8", "16", "32", "64"]]
TASKS = ["protein_structure", "naval_propulsion", "parkinsons_telemonitoring", "slice_localization"]
SHAPE = tuple(len(v) for v in VALUES)
METRICS = ("valid_loss", "train_loss", "final_test_error", "n_params", "elapsed_time")

# Row keys in tensor order: the adapter's derived files store them (built from the same parquet, same order).
keys = np.load(ROOT / "derived" / "protein_structure.npz")["keys"].tolist()
for task in ["naval_propulsion", "parkinsons_telemonitoring", "slice_localization"]:
    assert np.load(ROOT / "derived" / f"{task}.npz")["keys"].tolist() == keys
idx = np.array([[VALUES[j].index(p) for j, p in enumerate(k.split("|"))] for k in keys])
flat = np.ravel_multi_index(idx.T, SHAPE)
assert len(set(flat)) == 62208
tensor = np.load(ROOT / "objectives_evaluations.npy", mmap_mode="r")  # (task, config, seed, epoch, metric)


def grid(values):
    g = np.empty(62208)
    g[flat] = values
    return g.reshape(SHAPE)


def d_argmin(F, g, v):
    """Fraction of contexts (other 7 vars) where argmin over g differs across values of v."""
    A = np.moveaxis(F, (g, v), (-2, -1))  # ..., g, v
    am = A.argmin(axis=-2)  # ..., v
    # pairwise: mean over pairs (a < b) of values of v of [argmin_g at v=a != argmin_g at v=b];
    # comparable with the noise reference, which compares one pair of tables
    k = am.shape[-1]
    return float(sum((am[..., a] != am[..., b]).mean() for a in range(k) for b in range(a + 1, k)) / (k * (k - 1) / 2))


def n_argmin(FA, FB, g):
    a = np.moveaxis(FA, g, -1).argmin(-1)
    b = np.moveaxis(FB, g, -1).argmin(-1)
    return float((a != b).mean())


# D_rank: the stricter notion eLyMPuS needs -- a stored comparison of two values of g is reused, so the answer is
# wrong as soon as ANY comparison between two values of g changes (not only the best value).
def _signs(B):
    """B (..., k) -> signs of all pairwise differences (..., k(k-1)/2)."""
    k = B.shape[-1]
    return np.stack([np.sign(B[..., i] - B[..., j]) for i in range(k) for j in range(i + 1, k)], -1)


def d_rank(F, g, v):
    S = _signs(np.moveaxis(F, (v, g), (-2, -1)))  # ..., v, pairs
    k = S.shape[-2]
    return float(sum((S[..., a, :] != S[..., b, :]).any(-1).mean() for a in range(k) for b in range(a + 1, k))
                 / (k * (k - 1) / 2))


def n_rank(FA, FB, g):
    return float((_signs(np.moveaxis(FA, g, -1)) != _signs(np.moveaxis(FB, g, -1))).any(-1).mean())


def summary(D, N, n):
    """D[g][v], N[g]: counts of ordered pairs clearly above noise / at or below noise / exactly zero."""
    pairs = [(g, v) for g in range(n) for v in range(n) if g != v]
    return (f"above noise (D > N + 0.10): {sum(D[g][v] > N[g] + 0.10 for g, v in pairs)}/{len(pairs)}, "
            f"D <= N: {sum(D[g][v] <= N[g] for g, v in pairs)}, D = 0: {sum(D[g][v] == 0 for g, v in pairs)}")


def one_pass(F, rng, n_perm=2000):
    order_vals = np.sort(F.ravel())
    worst = np.unravel_index(F.argmax(), SHAPE)
    ranks = []
    for _ in range(n_perm):
        x = list(worst)
        for j in rng.permutation(len(SHAPE)):
            sl = list(x)
            sl[j] = slice(None)
            x[j] = int(np.argmin(F[tuple(sl)]))
        ranks.append(np.searchsorted(order_vals, F[tuple(x)]))
    return np.array(ranks)


rng = np.random.default_rng(0)
for t, task in enumerate(TASKS):
    vl = np.asarray(tensor[t, :, :, 99, METRICS.index("valid_loss")], dtype=np.float64)  # (config, seed)
    rt = np.asarray(tensor[t, :, :, -1, METRICS.index("elapsed_time")], dtype=np.float64)
    for obj, arr in (("f1=valid MSE@100", vl), ("f2=train time", rt)):
        F = grid(arr.mean(1))
        FA, FB = grid(arr[:, :2].mean(1)), grid(arr[:, 2:].mean(1))
        print(f"\n## {task} | {obj}")
        for label, dfun, nfun in (("argmin", d_argmin, n_argmin), ("rank", d_rank, n_rank)):
            noise = {g: nfun(FA, FB, g) for g in range(9)}
            D = [[(0.0 if v == g else dfun(F, g, v)) for v in range(9)] for g in range(9)]
            print(f"noise N_{label}(g) [A vs B seeds]:", {NAMES[g]: round(noise[g], 3) for g in range(9)})
            print(f"D_{label}(g <- v)  rows g, cols v:")
            print("".ljust(16) + "".join(n[:9].rjust(10) for n in NAMES))
            for g in range(9):
                row = [("-" if v == g else f"{D[g][v]:.3f}") for v in range(9)]
                print(NAMES[g][:15].ljust(16) + "".join(r.rjust(10) for r in row))
            print(f"SUMMARY {label}:", summary(D, noise, 9))
        if obj.startswith("f1"):
            r = one_pass(F, rng)
            print(f"one-pass coordinate descent from worst, 2000 random orders: rank of result (0 = best of 62208): "
                  f"median {np.median(r):.0f}, 90th pct {np.percentile(r, 90):.0f}, max {r.max()}, "
                  f"share reaching top-1%: {(r < 622).mean():.3f}")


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


print()
for t, task in enumerate(TASKS):
    rt = grid(np.asarray(tensor[t, :, :, -1, METRICS.index("elapsed_time")], dtype=np.float64).mean(1))
    for name, G in (("f2", rt), ("log f2", np.log(rt))):
        r2, mx = additive_fit(G)
        print(f"{task}: additivity of {name} over the 9 variables: R^2 = {r2:.4f}, max relative residual = {mx:.3f}")
