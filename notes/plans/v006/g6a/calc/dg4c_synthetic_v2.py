"""D-G4c synthetic check of the c calibration, rule R11-A / R11-C (spec g6a/v006-g6a-helper-jobs-spec.md §6). SYNTHETIC ONLY.

No benchmark data: the space is the NB201 layout (6 edges x 5 operations, with 'none', cell rule G0-6) built from the
operation names alone. f_true is purely additive, so the true D of every pair is 0; replicas add iid noise per
configuration (data streams as in dg4c_synthetic.py, seeds [20261122, 4040, level, r]). Contexts: all settings per pair
(`pair_contexts`, R11-B), not random lists.

Per replication: sigma as in `measure_source` (`_d_configs` + `sigma_estimate` over the unfiltered D pass of replica 1);
c = `calibrate_c_quantile` (quantile 0.99, step 0.25); D = `pair_strength` of replica 1 with (c, sigma).
Outcome per replication: mean D over the 15 pairs (true value 0), max D, c.
Rule fixed before the run (R11-C): a noise level passes iff the upper bound of the 95 % percentile bootstrap
(B = 10 000 resamples of replications, seed [20261122, 4042, level]; 0.975 quantile as in dg4c_synthetic.py) of the mean
of the per-replication mean D is <= 0.01. Interpretation: control of the mechanism (E[D] <= 0.01 follows from the
definition of c under independent symmetric noise), not a quality test of the graph.

Every finished replication is appended to dg4c_v2_partial.jsonl (first line: SHA-256 of this script, graph.py and
measure_base.py; a difference -> refusal); the same command resumes. Data streams are per (level, r), so order and
resuming do not change the results.
Usage: dg4c_synthetic_v2.py time   (3 replications per level, seconds per replication; no result file)
       dg4c_synthetic_v2.py run    (300 replications per level -> dg4c_v2_result.json; refuses to overwrite)
"""
import hashlib
import json
import os
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "implementation" / "lib" / "src"))

from p3net.problem.genotype import CategoricalDomain, SearchSpace  # noqa: E402
from p3net.v005.benchmarks import OPS  # noqa: E402
from p3net.v006.graph import all_pairs, calibrate_c_quantile, pair_contexts, pair_strength, sigma_estimate  # noqa: E402
from p3net.v006.measure_base import C_QUANTILE, C_STEP, _d_configs, _Replica  # noqa: E402

SEED, TAG, TAG_BOOT = 20261122, 4040, 4042
LEVELS = (0.1, 0.5, 1.0)                                  # R8-D: sigma_eps x sd of the additive effects
R_FULL, R_TIME = 300, 3
LIMIT = 0.01                                              # R11-C
B_BOOT = 10_000
PROCESSES = 6
N_VARS, K = 6, len(OPS)
SPACE = SearchSpace(domains=tuple(CategoricalDomain(values=tuple(OPS)) for _ in range(N_VARS)))
INDEX = {v: i for i, v in enumerate(OPS)}
PAIRS = all_pairs(N_VARS)
PARTIAL, RESULT = HERE / "dg4c_v2_partial.jsonl", HERE / "dg4c_v2_result.json"


class _Sub:
    """Substrate with both objectives equal to the noisy additive function of one replica."""

    def __init__(self, table):
        self.table = table

    def query(self, g):
        j = 0
        for v in g.values:
            j = j * K + INDEX[v]
        x = float(self.table[j])
        return x, x


def replication(args):
    level_i, r = args
    rng = np.random.default_rng([SEED, TAG, level_i, r])
    w = rng.standard_normal((N_VARS, K))
    sd = float(w.std())
    eps = rng.standard_normal((2, K ** N_VARS)) * LEVELS[level_i] * sd
    # the old script indexes eps with the first edge as the fastest digit (POW = K ** arange); keep the same data streams
    idx = np.stack(np.meshgrid(*[np.arange(K)] * N_VARS, indexing="ij"), axis=-1).reshape(-1, N_VARS)
    old_flat = (idx * K ** np.arange(N_VARS)).sum(1)
    base = w[np.arange(N_VARS), idx].sum(1)
    tables = [base + eps[k][old_flat] for k in (0, 1)]
    rep1, rep2 = _Replica(_Sub(tables[0])), _Replica(_Sub(tables[1]))
    by_pair = {p: pair_contexts(SPACE, *p) for p in PAIRS}
    configs = _d_configs(rep1, SPACE, by_pair)
    f1, f2 = rep1.objective(0), rep2.objective(0)
    sigma = sigma_estimate(f1, f2, configs)
    c = calibrate_c_quantile(f1, f2, SPACE, by_pair, sigma=sigma, quantile=C_QUANTILE, step=C_STEP)
    d = [pair_strength(f1, SPACE, i, j, by_pair[i, j], c=c, sigma=sigma) for i, j in PAIRS]
    return dict(level_i=level_i, r=r, c=c, sigma=sigma, mean_d=float(np.mean(d)), max_d=float(max(d)),
                share_positive=float(np.mean([x > 0 for x in d])))


def _header():
    src = ROOT / "implementation" / "lib" / "src" / "p3net" / "v006"
    files = {"script": Path(__file__), "graph": src / "graph.py", "measure_base": src / "measure_base.py"}
    return {k: hashlib.sha256(p.read_bytes()).hexdigest() for k, p in files.items()}


def summary(rows):
    out = []
    for li, lev in enumerate(LEVELS):
        x = np.array([row["mean_d"] for row in rows if row["level_i"] == li])
        cs = np.array([row["c"] for row in rows if row["level_i"] == li])
        g = np.random.default_rng([SEED, TAG_BOOT, li])
        boot = x[g.integers(0, len(x), size=(B_BOOT, len(x)))].mean(1)
        hi = float(np.quantile(boot, 0.975))
        out.append(dict(level=lev, n=len(x), mean_d=float(x.mean()), median_d=float(np.median(x)),
                        iqr_d=[float(q) for q in np.quantile(x, [.25, .75])], boot_upper_95=hi, passes=hi <= LIMIT,
                        max_replication_mean_d=float(x.max()),
                        mean_share_positive=float(np.mean([row["share_positive"] for row in rows if row["level_i"] == li])),
                        c_median=float(np.median(cs)), c_iqr=[float(q) for q in np.quantile(cs, [.25, .75])],
                        c_min=float(cs.min()), c_max=float(cs.max())))
    return out


def run():
    if RESULT.exists():
        raise SystemExit(f"{RESULT} exists; move it away first")
    head, done = _header(), {}
    if PARTIAL.exists():
        raw = PARTIAL.read_bytes()
        if not raw.endswith(b"\n"):
            raw = raw[:raw.rfind(b"\n") + 1]               # unfinished last line after a crash
        lines = raw.decode("utf-8").splitlines()
        if lines and json.loads(lines[0]) != head:
            raise SystemExit(f"{PARTIAL}: written by another script or library version; move it away first")
        for ln in lines[1:]:
            row = json.loads(ln)
            done[row["level_i"], row["r"]] = row
        PARTIAL.write_bytes(raw)
    todo = [(li, r) for li in range(len(LEVELS)) for r in range(R_FULL) if (li, r) not in done]
    print(f"{len(done)}/{len(LEVELS) * R_FULL} replications already done", flush=True)
    t0 = time.perf_counter()
    with open(PARTIAL, "ab") as f:
        def put(x):
            f.write(json.dumps(x).encode() + b"\n")
            f.flush()
            os.fsync(f.fileno())
        if f.tell() == 0:
            put(head)
        with Pool(PROCESSES) as pool:
            for n, row in enumerate(pool.imap_unordered(replication, todo), 1):
                put(row)
                done[row["level_i"], row["r"]] = row
                if n % 50 == 0:
                    print(f"{n}/{len(todo)} {time.perf_counter() - t0:.0f} s", flush=True)
    rows = [done[k] for k in sorted(done)]
    out = dict(spec="g6a/v006-g6a-helper-jobs-spec.md §6", limit=LIMIT, quantile=C_QUANTILE, step=C_STEP, contexts="all",
               header=head, seconds_last_session=time.perf_counter() - t0, levels=summary(rows), rows=rows)
    RESULT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    for x in out["levels"]:
        print({k: x[k] for k in ("level", "n", "mean_d", "boot_upper_95", "passes", "c_median", "c_min", "c_max")}, flush=True)


def timing():
    t0 = time.perf_counter()
    n = 0
    for li in range(len(LEVELS)):
        for r in range(R_TIME):
            replication((li, r))
            n += 1
    dt = (time.perf_counter() - t0) / n
    print(json.dumps(dict(replications=n, seconds_per_replication=dt, total_replications=len(LEVELS) * R_FULL,
                          estimated_worker_h=len(LEVELS) * R_FULL * dt / 3600)))


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "time"
    {"time": timing, "run": run}[mode]()
