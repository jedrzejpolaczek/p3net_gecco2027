"""S15 (MDE of H1') and S21 (FWER under unequal spread across strata) of test (B). SYNTHETIC ONLY.
Spec: g6a/v006-g6a-helper-jobs-spec.md §2-§3 (R8-A, R8-C). Test = p3net.v006.stats.test_b (import, no copy).

Run model (per seed, per stratum): L_arm = sqrt(rho)*Z + sqrt(1-rho)*e_arm (Gaussian copula, common Z per seed, as
G2-D13 arms3); V0: L = L_V0; KG: L = sigma_KG * L_KG - u. For b in (100, 200, 350):
log T_b = log b + s*L + tau*eps_b, eps_b ~ N(0, 1) iid; T_b := max(T_b, T_b') for b' < b (harder target not earlier);
T_b := clip(ceil(T_b), 1, 351) (351 = target not reached; at least 1 evaluation [MY CHOICE, spec silent]). Measure = T_100 + T_200 + T_350 (int; R8-A sum = 3 x main measure).
u solves: population Cliff delta of the sum (KG vs V0, independent arms; positive = KG smaller) = delta. Population delta
by Monte Carlo, 10^6 draws per arm, common random numbers per (s, sigma_KG), seed [20261122, 1515, s_i, sg_i]
[MY CHOICE: one stream per (s, sigma_KG) instead of per grid point, because u does not depend on rho (marginal)].
S15 data: default_rng([20261122, 1516, point, r]); S21 data: default_rng([20261122, 2121, r]) [MY CHOICE, disjoint tags].
test_b is called with contrast="H1'" and its default PERMUTATION_SEED (spec §2: same permutation stream for every r,
accepted because the data are independent).

Usage: s15_s21_power.py time          (20 tests: 10 at S15 delta = 0.06, 10 at S21 null; prints s per test, no file)
       s15_s21_power.py s15 | s21 | all  (writes s15_power_grid.json + s15_mde.json / s21_fwer.json next to this file)
Partial results (author decision 2026-11-30, after the crash of the run of 2026-11-29): every finished chunk of CHUNK
tests is appended and fsynced to s15_partial.jsonl / s21_partial.jsonl; the same command resumes. The first line holds
the SHA-256 of this script and of p3net/v006/stats.py and the job list; any difference -> refusal. Data streams are
per (point, r), so order and resuming do not change the results. "seconds" = the last session only. PROCESSES = 8.
"""
import hashlib
import json
import os
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "implementation" / "lib" / "src"))

from p3net.v006.stats import test_b  # noqa: E402

SEED = 20261122
TAG_U, TAG_S15, TAG_S21 = 1515, 1516, 2121
BUDGETS = (100, 200, 350)
CENSOR = 351
K, N = 10, 60
ALPHA = 0.05
TAU = 0.3
S_GRID = (0.5, 1.0)
RHOS = (0.0, 0.5, 0.7, 0.85, 0.95)
SIGMAS = (1.0, 2.0)
DELTAS = (0.02, 0.03, 0.045, 0.06, 0.08, 0.10)
R_S15, R_S21 = 1000, 10_000
N_POP = 1_000_000
S21_RHO = 0.7
S21_S = tuple(0.5 + 0.5 * k / 9 for k in range(K))
CHUNK = 50
PROCESSES = 8
OUT = Path(__file__).parent


def measure(L, eps, s):
    """L: (...,), eps: (..., 3) -> sum of the three censored, monotone budgets (int64)."""
    logt = np.log(np.array(BUDGETS, dtype=float)) + s * L[..., None] + TAU * eps
    t = np.maximum.accumulate(np.exp(logt), axis=-1)
    t = np.clip(np.ceil(t - 1e-9), 1, CENSOR).astype(np.int64)   # 1e-9: exp(log 350) > 350 in floating point; >= 1 eval
    return t.sum(-1)


def cliff_pop(a, b):
    """P(a < b) - P(a > b) for independent samples a, b (positive = a smaller)."""
    bs = np.sort(b)
    less = len(bs) - np.searchsorted(bs, a, side="right")   # #b > a
    more = np.searchsorted(bs, a, side="left")              # #b < a
    return float((less.sum() - more.sum()) / (len(a) * len(bs)))


_U_CACHE = {}


def _init_u(us):
    _U_CACHE.update(us)


def u_for(s_i, sg_i, delta):
    key = (s_i, sg_i, delta)
    if key not in _U_CACHE:
        s, sg = S_GRID[s_i], SIGMAS[sg_i]
        g = np.random.default_rng([SEED, TAG_U, s_i, sg_i])
        la, lb = g.standard_normal(N_POP), g.standard_normal(N_POP)
        ea, eb = g.standard_normal((N_POP, 3)), g.standard_normal((N_POP, 3))
        b = measure(lb, eb, s)
        f = lambda u: cliff_pop(measure(sg * la - u, ea, s), b) - delta  # noqa: E731
        _U_CACHE[key] = 0.0 if delta == 0 and sg == 1.0 else brentq(f, -6, 6, xtol=1e-6)
    return _U_CACHE[key]


def arms(g, rho, sg, u, s_by_stratum):
    """One data set: {stratum: [(kg_i, v0_i), ...]} with n = N pairs per stratum."""
    z = g.standard_normal((K, N))
    lk = np.sqrt(rho) * z + np.sqrt(1 - rho) * g.standard_normal((K, N))
    lv = np.sqrt(rho) * z + np.sqrt(1 - rho) * g.standard_normal((K, N))
    s = np.asarray(s_by_stratum)[:, None]
    ek, ev = g.standard_normal((K, N, 3)), g.standard_normal((K, N, 3))
    kg = np.stack([measure(sg * lk[k] - u, ek[k], s[k, 0]) for k in range(K)])
    v0 = np.stack([measure(lv[k], ev[k], s[k, 0]) for k in range(K)])
    return {f"k{k}": [(int(a), int(b)) for a, b in zip(kg[k], v0[k])] for k in range(K)}


def s15_chunk(x):
    point, s_i, rho, sg_i, delta, r0, r1 = x
    u = u_for(s_i, sg_i, delta)
    rej = 0
    for r in range(r0, r1):
        g = np.random.default_rng([SEED, TAG_S15, point, r])
        res = test_b(arms(g, rho, SIGMAS[sg_i], u, [S_GRID[s_i]] * K), alpha=ALPHA, contrast="H1'")
        rej += int(bool(res["reject"]))
    return point, rej


def s21_chunk(x):
    r0, r1 = x
    rej = 0
    for r in range(r0, r1):
        g = np.random.default_rng([SEED, TAG_S21, r])
        res = test_b(arms(g, S21_RHO, 1.0, 0.0, S21_S), alpha=ALPHA, contrast="H1'")
        rej += int(bool(res["reject"]))
    return rej


def s15_points():
    pts, i = [], 0
    for s_i in range(len(S_GRID)):
        for sg_i in range(len(SIGMAS)):
            for rho in RHOS:
                for d in DELTAS:
                    pts.append((i, s_i, rho, sg_i, d)); i += 1
    return pts


def _header(jobs):
    stats = ROOT / "implementation" / "lib" / "src" / "p3net" / "v006" / "stats.py"
    return {"script": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "stats": hashlib.sha256(stats.read_bytes()).hexdigest(),
            "jobs": hashlib.sha256(json.dumps(jobs).encode()).hexdigest(), "n_jobs": len(jobs)}


def _indexed(x):
    fn, i, job = x
    return i, fn(job)


def run_chunks(fn, jobs, path, processes=PROCESSES, **pool_kw):
    """Results of fn over jobs, in job order; finished chunks are read from `path`, new ones appended to it."""
    head, done = _header(jobs), {}
    if path.exists():
        raw = path.read_bytes()
        if not raw.endswith(b"\n"):                  # crash during a write: drop the unfinished last line
            raw = raw[:raw.rfind(b"\n") + 1]
        lines = raw.decode("utf-8").splitlines()
        if lines and json.loads(lines[0]) != head:
            raise ValueError(f"{path}: written by another script, stats.py or job list; move it away first")
        for ln in lines[1:]:
            i, res = json.loads(ln)
            if i in done:
                raise ValueError(f"{path}: chunk {i} twice")
            done[i] = res
        tmp = path.with_suffix(".tmp")
        tmp.write_bytes(raw)
        os.replace(tmp, path)
    print(f"{path.name}: {len(done)}/{len(jobs)} chunks already done", flush=True)
    todo = [(fn, i, j) for i, j in enumerate(jobs) if i not in done]
    with open(path, "ab") as f:
        def put(x):
            f.write(json.dumps(x).encode() + b"\n")
            f.flush()
            os.fsync(f.fileno())
        if f.tell() == 0:
            put(head)
        with Pool(processes, **pool_kw) as p:
            for i, res in p.imap_unordered(_indexed, todo):
                put([i, res])
                done[i] = json.loads(json.dumps(res))   # same types as read from the file
    return [done[i] for i in range(len(jobs))]


def run_s15():
    pts = s15_points()
    with Pool(PROCESSES) as p:   # u per (s, sigma_KG, delta) in the parent first: 24 root searches
        us = dict(zip([(s_i, sg_i, d) for s_i in range(2) for sg_i in range(2) for d in DELTAS],
                      p.starmap(u_for, [(s_i, sg_i, d) for s_i in range(2) for sg_i in range(2) for d in DELTAS])))
    _U_CACHE.update(us)
    jobs = [(i, s_i, rho, sg_i, d, r0, min(r0 + CHUNK, R_S15)) for i, s_i, rho, sg_i, d in pts
            for r0 in range(0, R_S15, CHUNK)]
    t0 = time.perf_counter()
    out = run_chunks(s15_chunk, jobs, OUT / "s15_partial.jsonl", initializer=_init_u, initargs=(us,))
    rej = {}
    for i, k in out:
        rej[i] = rej.get(i, 0) + k
    grid = [dict(point=i, s=S_GRID[s_i], rho=rho, sigma_kg=SIGMAS[sg_i], delta=d, u=us[(s_i, sg_i, d)],
                 R=R_S15, power=rej[i] / R_S15) for i, s_i, rho, sg_i, d in pts]
    mdes = []
    for s in S_GRID:
        for sg in SIGMAS:
            for rho in RHOS:
                rr = sorted([x for x in grid if x["s"] == s and x["sigma_kg"] == sg and x["rho"] == rho],
                            key=lambda x: x["delta"])
                m = None
                for lo, hi in zip(rr, rr[1:]):
                    if lo["power"] < .8 <= hi["power"]:
                        m = lo["delta"] + (.8 - lo["power"]) * (hi["delta"] - lo["delta"]) / (hi["power"] - lo["power"])
                        break
                if m is None and rr[0]["power"] >= .8:
                    m = f"<= {rr[0]['delta']}"
                if m is None:
                    m = f"> {rr[-1]['delta']}"
                mdes.append(dict(s=s, sigma_kg=sg, rho=rho, mde=m))
    meta = dict(spec="g6a/v006-g6a-helper-jobs-spec.md §2", seconds=time.perf_counter() - t0)
    (OUT / "s15_power_grid.json").write_text(json.dumps(dict(meta, grid=grid), indent=1), encoding="utf-8")
    (OUT / "s15_mde.json").write_text(json.dumps(dict(meta, mde=mdes), indent=1), encoding="utf-8")
    print(json.dumps(mdes))


def run_s21():
    t0 = time.perf_counter()
    jobs = [(r0, min(r0 + CHUNK, R_S21)) for r0 in range(0, R_S21, CHUNK)]
    rej = sum(run_chunks(s21_chunk, jobs, OUT / "s21_partial.jsonl"))
    f = rej / R_S21
    res = dict(spec="g6a/v006-g6a-helper-jobs-spec.md §3", rho=S21_RHO, s_by_stratum=list(S21_S), tau=TAU, R=R_S21,
               rejections=rej, fwer=f, mc_se=float(np.sqrt(f * (1 - f) / R_S21)), seconds=time.perf_counter() - t0)
    (OUT / "s21_fwer.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res))


def timing():
    s_i, sg_i, d = 1, 1, 0.06          # s = 1.0, sigma_KG = 2: the larger arrays of the grid
    t0 = time.perf_counter()
    u = u_for(s_i, sg_i, d)
    t_u = time.perf_counter() - t0
    t1 = time.perf_counter()
    for r in range(10):
        g = np.random.default_rng([SEED, 9999, r])   # timing stream, disjoint from S15 / S21 data
        test_b(arms(g, 0.7, SIGMAS[sg_i], u, [S_GRID[s_i]] * K), alpha=ALPHA, contrast="H1'")
    t_s15 = (time.perf_counter() - t1) / 10
    t2 = time.perf_counter()
    for r in range(10):
        g = np.random.default_rng([SEED, 9998, r])
        test_b(arms(g, S21_RHO, 1.0, 0.0, S21_S), alpha=ALPHA, contrast="H1'")
    t_s21 = (time.perf_counter() - t2) / 10
    n15 = len(s15_points()) * R_S15
    print(json.dumps(dict(seconds_u_root=t_u, seconds_per_test_s15=t_s15, seconds_per_test_s21=t_s21,
                          tests_s15=n15, tests_s21=R_S21,
                          worker_h_s15=n15 * t_s15 / 3600, worker_h_s21=R_S21 * t_s21 / 3600,
                          worker_h_u_roots=24 * t_u / 3600)))


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "time"
    if mode == "time":
        timing()
    if mode in ("s15", "all"):
        run_s15()
    if mode in ("s21", "all"):
        run_s21()
