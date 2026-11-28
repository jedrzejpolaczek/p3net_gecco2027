"""Does NB201 (12 epochs, 4 ops) stand in for NHB? Test 1: same network? Test 2: same edge-edge structure?"""
import sys, bz2, pickle, itertools, os, numpy as np
from pathlib import Path
from scipy.stats import spearmanr, pearsonr
NATS, NHB, CACHE = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
OPS = {"nor_conv_3x3": 0, "avg_pool_3x3": 1, "skip_connect": 2, "none": 3}   # NHB digit order (genotype module)
LRS = [0.003125, 0.00625, 0.0125, 0.025, 0.05, 0.1, 0.2, 0.4]; BSS = [16, 32, 64, 128, 256, 512]

def parse(s):  # |op~0|+|op~0|op~1|+|op~0|op~1|op~2| -> edges (0,1),(0,2),(1,2),(0,3),(1,3),(2,3)
    return [tok.split("~")[0] for part in s.split("+") for tok in part.strip("|").split("|")]

if CACHE.exists():
    z = np.load(CACHE); A = {k: z[k] for k in z.files}
else:
    A = {k: np.full((4,) * 6, np.nan) for k in ("c10v", "c100", "in16")}
    for f in sorted(NATS.glob("*.pickle.pbz2")):
        d = pickle.load(bz2.open(f, "rb"))
        if "12" not in d: continue
        e = d["12"]; ops = parse(e["arch_str"])
        if any(o not in OPS for o in ops): continue
        idx = tuple(OPS[o] for o in ops); R = e["all_results"]
        v = [R[k]["eval_acc1es"]["x-valid@11"] for k in R if k[0] == "cifar10-valid"]
        A["c10v"][idx] = np.mean(v)
        for name, ds in (("c100", "cifar100"), ("in16", "ImageNet16-120")):
            v = [R[k]["eval_acc1es"]["x-valid@11"] for k in R if k[0] == ds]
            if v: A[name][idx] = np.mean(v)
    np.savez(CACHE, **A)
for k, a in A.items(): print(k, "filled", int(np.isfinite(a).sum()), "of 4096")

b = pickle.load(open(NHB / "bench12.pkl", "rb")); ci = pickle.load(open(NHB / "cellinfo.pkl", "rb"))
va = b["valid_acc_11"]
T = np.full((4,) * 6 + (8, 6), np.nan); T222 = np.full_like(T, np.nan)
for ops in itertools.product(range(4), repeat=6):
    h = ci["hash"][f"{ops[0]}|{ops[1]}{ops[2]}|{ops[3]}{ops[4]}{ops[5]}"]
    for i, lr in enumerate(LRS):
        for j, bs in enumerate(BSS):
            vals = [va[(h, lr, bs, s)] for s in (222, 555, 888) if (h, lr, bs, s) in va]
            if vals: T[ops + (i, j)] = np.mean(vals); T222[ops + (i, j)] = va.get((h, lr, bs, 222), np.nan)
H = T[..., LRS.index(0.1), BSS.index(256)]
path = np.zeros((4,) * 6, bool)
for ops in itertools.product(range(4), repeat=6):  # input->output path through non-none edges
    E = [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (2, 3)]; reach = {0}
    for (a, c), o in zip(E, ops):
        if o != 3 and a in reach: reach.add(c)
    path[ops] = 3 in reach

print("\nTEST 1: Spearman of valid acc @12 across cells, NB201 vs NHB(lr=0.1, bs=256, 3-seed mean)")
for k in A:
    m = np.isfinite(A[k]) & np.isfinite(H)
    mp = m & path
    print(f"  {k}: all cells rho={spearmanr(A[k][m], H[m])[0]:.3f} (n={m.sum()}), cells with path rho={spearmanr(A[k][mp], H[mp])[0]:.3f} (n={mp.sum()})")

def signs(B):
    k = B.shape[-1]
    return np.stack([np.sign(B[..., i] - B[..., j]) for i in range(k) for j in range(i + 1, k)], -1)
def d_rank(F, g, v):
    S = signs(np.moveaxis(F, (v, g), (-2, -1))); k = S.shape[-2]
    return float(sum((S[..., a, :] != S[..., b, :]).any(-1).mean() for a in range(k) for b in range(a + 1, k)) / (k * (k - 1) / 2))
def d_argmin(F, g, v):
    B = np.argmin(np.moveaxis(F, (v, g), (-2, -1)), -1); k = B.shape[-1]
    return float(sum((B[..., a] != B[..., b]).mean() for a in range(k) for b in range(a + 1, k)) / (k * (k - 1) / 2))
def mats(F):
    pairs = [(g, v) for g in range(6) for v in range(6) if g != v]
    return np.array([d_rank(F, g, v) for g, v in pairs]), np.array([d_argmin(F, g, v) for g, v in pairs])

err = lambda a: 100.0 - np.where(path, a, -np.inf)  # no-path cells worst (+inf error), as rejected in all methods
tgt_rank, tgt_arg = mats(err(H))            # NHB context lr=0.1, bs=256 (3-seed mean)
tgt222 = T222[..., LRS.index(0.1), BSS.index(256)]
t222_rank, t222_arg = mats(err(tgt222))     # same context, seed 222 only (as v005 reads it)
print("\nTEST 2: edge-edge D (30 ordered pairs), source vs NHB target; values: corr over pairs, mean |diff|")
print(f"  NHB target (3-seed mean, lr0.1 bs256): D_rank mean {tgt_rank.mean():.3f}, D_argmin mean {tgt_arg.mean():.3f}")
for k in A:
    r, a = mats(err(np.nan_to_num(A[k], nan=-1.0)))
    print(f"  {k}: D_rank mean {r.mean():.3f}; vs NHB: pearson {pearsonr(r, tgt_rank)[0]:.3f}, mean|diff| {np.abs(r - tgt_rank).mean():.3f} | "
          f"D_argmin vs NHB: pearson {pearsonr(a, tgt_arg)[0]:.3f}, mean|diff| {np.abs(a - tgt_arg).mean():.3f}")
print(f"  reference, NHB seed222 vs NHB 3-seed mean (same data, noise only): D_rank pearson {pearsonr(t222_rank, tgt_rank)[0]:.3f}, "
      f"mean|diff| {np.abs(t222_rank - tgt_rank).mean():.3f}; D_argmin pearson {pearsonr(t222_arg, tgt_arg)[0]:.3f}")
# NHB over all lr/bs contexts (what eLyMPuS sees: seed 222, full table) for edge-edge only
full = np.where(path[..., None, None], 100.0 - T222, np.inf)
fr = np.array([d_rank(full, g, v) for g in range(6) for v in range(6) if g != v])
print(f"  NHB all lr/bs contexts, seed 222 (v005 view): D_rank mean {fr.mean():.3f}; corr with lr0.1/bs256 slice {pearsonr(fr, t222_rank)[0]:.3f}")
for k in A:
    r, _ = mats(err(np.nan_to_num(A[k], nan=-1.0)))
    print(f"  {k} vs NHB all-context view: D_rank pearson {pearsonr(r, fr)[0]:.3f}, mean|diff| {np.abs(r - fr).mean():.3f}")
print("\nMIN / count of D_rank == 0 (edge absent under threshold D > 0):")
print(f"  NHB lr0.1/bs256 3-seed: min {tgt_rank.min():.3f}, zeros {int((tgt_rank == 0).sum())}/30; NHB all-context seed222: min {fr.min():.3f}, zeros {int((fr == 0).sum())}/30")
for k in A:
    r, _ = mats(err(np.nan_to_num(A[k], nan=-1.0)))
    print(f"  {k}: min {r.min():.3f}, zeros {int((r == 0).sum())}/30")
