"""S15 supplement: MDE of H1' in evaluations (spec g6a/v006-g6a-helper-jobs-spec.md §2, R4 S15). SYNTHETIC ONLY.

For each of the 20 rows (s, sigma_KG, rho) of s15_mde.json: u with population Cliff delta = MDE (u_for of
s15_s21_power.py, imported, not changed; 10^6 draws per arm, same stream [20261122, 1515, s_i, sg_i]); then, on the same
draws, the raw difference V0 - KG (positive = KG needs fewer evaluations) of the sum of the three targets and of the mean
(sum / 3): difference of medians (main, proposal) and difference of means; per arm median, mean, IQR and the share of runs
without the target (T_b = 351) per b. Descriptive: changes no MDE and no decision. rho enters only through the MDE (the
population delta is for independent arms); paired differences are not computed.
The tests are not repeated. Refuses to run if the script, the MDE file or the grid file differ from the recorded SHA-256.

Usage: s15_mde_raw.py        (writes s15_mde_raw.json next to this file; refuses to overwrite)
"""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import s15_s21_power as m  # noqa: E402

EXPECTED = {
    "s15_s21_power.py": "be3852c76bdaf3036674597dfb4ff7d019412d73506cde17742fb2df1d666825",
    "s15_mde.json": "0023e0ef52463fc267b0c07c3076d7b579bd9e69029fcc57c056aa6b34c32ef8",
    "s15_power_grid.json": "bf3cb7a8b9ec328433262356b60cb67258d443fc4b72d3d31f2f803eb4ebbdec",
}
DELTA_TOL = 0.002       # |population delta at u - MDE|; the measure is discrete [MY CHOICE]


def sha(name):
    return hashlib.sha256((HERE / name).read_bytes()).hexdigest()


def times(L, eps, s):
    """T_b per budget (int64), same steps as m.measure; m.measure = times(...).sum(-1) (asserted in row())."""
    logt = np.log(np.array(m.BUDGETS, dtype=float)) + s * L[..., None] + m.TAU * eps
    t = np.maximum.accumulate(np.exp(logt), axis=-1)
    return np.clip(np.ceil(t - 1e-9), 1, m.CENSOR).astype(np.int64)


def draws(s_i, sg_i):
    """The draws of m.u_for (same generator, same order)."""
    g = np.random.default_rng([m.SEED, m.TAG_U, s_i, sg_i])
    la, lb = g.standard_normal(m.N_POP), g.standard_normal(m.N_POP)
    ea, eb = g.standard_normal((m.N_POP, 3)), g.standard_normal((m.N_POP, 3))
    return la, lb, ea, eb


def arm_stats(t):
    x = t.sum(-1)
    q1, med, q3 = np.percentile(x, [25, 50, 75])
    return dict(sum_median=float(med), sum_mean=float(x.mean()), sum_iqr=float(q3 - q1), sum_q1=float(q1),
                sum_q3=float(q3), no_target_share={str(b): float((t[:, i] == m.CENSOR).mean())
                                                   for i, b in enumerate(m.BUDGETS)})


def row(x):
    if not isinstance(x["mde"], float):
        raise ValueError(f"MDE outside the delta grid: {x}")
    s_i, sg_i = m.S_GRID.index(x["s"]), m.SIGMAS.index(x["sigma_kg"])
    u = m.u_for(s_i, sg_i, x["mde"])
    la, lb, ea, eb = draws(s_i, sg_i)
    tkg, tv0 = times(x["sigma_kg"] * la - u, ea, x["s"]), times(lb, eb, x["s"])
    kg, v0 = tkg.sum(-1), tv0.sum(-1)
    assert np.array_equal(kg, m.measure(x["sigma_kg"] * la - u, ea, x["s"]))
    assert np.array_equal(v0, m.measure(lb, eb, x["s"]))
    delta = m.cliff_pop(kg, v0)
    if abs(delta - x["mde"]) > DELTA_TOL:
        raise ValueError(f"population delta {delta} differs from MDE {x['mde']}")
    a, b = arm_stats(tkg), arm_stats(tv0)
    d_med = b["sum_median"] - a["sum_median"]
    d_mean = b["sum_mean"] - a["sum_mean"]
    se_mean = float(np.sqrt(kg.var() / len(kg) + v0.var() / len(v0)))
    return dict(s=x["s"], sigma_kg=x["sigma_kg"], rho=x["rho"], mde=x["mde"], u=u, delta_at_u=delta,
                raw_diff_sum=dict(median=d_med, mean=d_mean, mean_mc_se=se_mean),
                raw_diff_mean_of_three=dict(median=d_med / 3, mean=d_mean / 3, mean_mc_se=se_mean / 3),
                kg=a, v0=b)


def main():
    for name, want in EXPECTED.items():
        if sha(name) != want:
            raise SystemExit(f"{name}: SHA-256 differs from the recorded one; stop")
    out = HERE / "s15_mde_raw.json"
    if out.exists():
        raise SystemExit(f"{out} exists; move it away first")
    t0 = time.perf_counter()
    rows = [row(x) for x in json.loads((HERE / "s15_mde.json").read_text(encoding="utf-8"))["mde"]]
    out.write_text(json.dumps(dict(
        spec="g6a/v006-g6a-helper-jobs-spec.md §2 (raw difference, R4 S15)", script=sha(Path(__file__).name),
        inputs=EXPECTED, n_pop=m.N_POP, main="difference of medians (proposal)", seconds=time.perf_counter() - t0,
        rows=rows), indent=1), encoding="utf-8")
    for r in rows:
        print(f"s={r['s']} sigma={r['sigma_kg']} rho={r['rho']} mde={r['mde']:.4f} "
              f"d_median={r['raw_diff_sum']['median']:.1f} d_mean={r['raw_diff_sum']['mean']:.1f} (sum)", flush=True)


if __name__ == "__main__":
    main()
