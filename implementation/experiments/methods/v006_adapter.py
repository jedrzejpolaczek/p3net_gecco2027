"""Adapter between the production harness and the track-G arms of `p3net.v006` (interfaces §11.2, §11.4 I-C1,
I-C2, §11.6 I-B6, I-C1 (change), I-C3; W-C1-W-C3).

- One method kind, `v006_p3_elympus`; the arm is `params.arm` of `configs/methods/v006_*.yaml` (I-C2).
  MO-LS runs through `methods/v005_adapter.py` with `configs/methods/v005_mo_ls.yaml` unchanged (W-C3, G2-D1),
  so it is refused here.
- The configuration is `p3net.v006.arms.arm_config(arm, ...)` for every arm, with the pair strengths, q* and
  q_r* of the base strengths file (`p3net.v006.graph.load_base_strengths`, which refuses another target, a source
  equal to the target or excluded everywhere, and a hash mismatch, W-C2). The graphs of KG-random, weak and bad
  are therefore drawn per run from `arm_rng(seed)` (R2-D20, W-G11; I2-12). A graph arm without a strengths file
  -> ValueError (Q3-11 (a)).
- `shadow_objective` (on domain values, as the harness objective) is required by every arm whose shadow
  measurement is on (I-C3, I1-01 (a), Q3-16).
- Genotypes: the harness holds domain values, the v006 methods indices -- the v005 codec / wrapper is reused.
- G4d (interfaces §13.1 I-D2, I-D7, §13.2 I-D8, §13.8 Q3-28, Q1-47, Q1-48), R13 (§13.23 I-D39, I-D40): `oracle-KG`
  takes only an oracle file (`"oracle": true`, read by `p3net.v006.oracle.load_oracle_strengths`; q* = q_star of that
  file) and every other arm refuses such a file (W-D2, W-D32); the exploratory arms KG-f1 / KG-f2
  (`p3net.v006.arms.EXPLORATORY_ARMS`, W-D7) read the strengths file as KG; `fold = (T, S)` of a selection run is
  passed to `load_base_strengths` (W-D8); `params.q` of a selection / pilot run sets q* (KG) or q_r* (KG-random)
  (§13.13, I2-23 (a); the grid per item is checked by `run_experiment_v006.run_item`). `wrapper.q` = the q
  used by the arm (§13.15, I2-28 (c)): `params.q`, else q* / q_r* of the strengths file (`Q_USED_OF`); None for
  V0 / V0-v005-order; it goes to the run record as `"v006"["q"]`.
"""

from __future__ import annotations

import json
import random
from pathlib import Path
from typing import Any

from p3net.problem.genotype import SearchSpace
from p3net.v006.arms import (
    ARMS,
    BUDGET,
    EXPLORATORY_ARMS,
    GRAPH_ARMS,
    arm_config,
    build_method,
    guard_no_nkg,
)
from p3net.v006.graph import load_base_strengths
from p3net.v006.oracle import load_oracle_strengths

from methods.v005_adapter import V005Method, _Codec, _info

V006_METHODS: tuple[str, ...] = ("v006_p3_elympus",)
#: W-H3: arms that read the base strengths file -- graph arms and the one-objective KG arms (I-D7).
STRENGTHS_ARMS: frozenset[str] = frozenset(GRAPH_ARMS) | frozenset(EXPLORATORY_ARMS)
#: Q3-28 (Q-G4b-2, I-D2): the arm that needs a base file of `p3net.v006.oracle` (flag `"oracle": true`).
ORACLE_ARM = "oracle-KG"
#: §13.13 (I2-23 (a)): arms whose q in a selection / pilot run comes from `params.q` (A11a EX1, EX2, EX4; D-G8).
Q_PARAM_OF: dict[str, str] = {"KG": "q_star", "KG-random": "q_r_star"}
#: §13.15 (I2-28 (c); round 21): the field of the strengths file holding the q used by the arm -- weak / bad
#: perturb the KG graph built with q* (`arms._arm_graph`); arms not listed (V0, V0-v005-order) record q = None.
Q_USED_OF: dict[str, str] = {"KG": "q_star", "KG-f1": "q_star", "KG-f2": "q_star", "oracle-KG": "q_star",
                             "weak": "q_star", "bad": "q_star", "KG-random": "q_r_star"}


class V006Method(V005Method):
    """`p3net.harness.runner.Method` around a v006 arm; `config()` = the arm configuration (W-C1)."""

    def __init__(self, method, space: SearchSpace, config: dict):
        super().__init__(method, space, None)
        self._config = dict(config)

    def config(self) -> dict:
        return dict(self._config)

    def diagnostics(self) -> dict:
        fn = getattr(self.method, "diagnostics", None)
        return fn() if callable(fn) else {}

    @property
    def stop_reason(self):
        return getattr(self.method, "stop_reason", None)

    @property
    def v006_info(self) -> dict[str, Any]:
        return _info(self.method)


def oracle_flag(base_strengths_file) -> bool:
    """Q3-28: the `"oracle"` field of a base strengths file (absent = False); not a bool -> ValueError."""
    doc = json.loads(Path(base_strengths_file).read_text(encoding="utf-8"))
    flag = doc.get("oracle", False)
    if not isinstance(flag, bool):
        raise ValueError(f"{base_strengths_file}: field 'oracle' must be true / false, got {flag!r}")
    return flag


def check_oracle_file(arm: str, base_strengths_file) -> None:
    """I-D2 (S2, I-H8), Q3-28, I-D39 (W-D2, W-D32): `oracle-KG` needs a file with `"oracle": true` (a base of
    `p3net.v006.oracle`); every other arm refuses such a file (a base from the target must not reach a transfer
    arm). Without a file: `oracle-KG` -> ValueError; the other arms are checked by Q3-11."""
    if base_strengths_file is None:
        if arm == ORACLE_ARM:
            raise ValueError("oracle-KG needs a base file of p3net.v006.oracle ('oracle': true) (I-D2)")
        return
    flag = oracle_flag(base_strengths_file)
    if arm == ORACLE_ARM and not flag:
        raise ValueError(f"oracle-KG: {base_strengths_file} is not an oracle base file ('oracle': true) (I-D2)")
    if arm != ORACLE_ARM and flag:
        raise ValueError(f"arm {arm!r} refuses the oracle base file {base_strengths_file} (Q3-28)")


def _arm_and_config(params: dict, *, budget: int, seed: int, instance: str, base_strengths_file,
                    fold: tuple[str, str] | None = None) -> tuple[dict, int | None]:
    """I-C1 (§11.6), I2-12: `arm_config(arm, space, dataset=..., q_star, q_r_star, seed, base_strengths)` with the
    values of the strengths file (None without a file, which graph arms refuse). `fold` (I-D8) is passed to
    `load_base_strengths`; `params.q` (§13.13, I2-23 (a)) replaces q* (KG) or q_r* (KG-random) of the file.
    oracle-KG (W-D32; I-D39, I-D40): the file is read by `load_oracle_strengths` (strengths and q_star); no fold.
    Returns (configuration, q used by the arm, §13.15 I2-28 (c))."""
    arm = params.get("arm")
    guard_no_nkg({"arm": arm})
    if arm not in ARMS + EXPLORATORY_ARMS or arm == "MO-LS":
        raise ValueError(f"v006 bridge: arm {arm!r} not supported (MO-LS runs through the v005 adapter, W-C3)")
    space_name, sep, dataset = instance.partition("/")
    if not sep:
        raise ValueError(f"instance {instance!r} is not '<space>/<dataset>' (I-S7)")
    if int(budget) != BUDGET:
        raise ValueError(f"v006 arms run at b = {BUDGET} only (G1-V3), got {budget}")
    if "q" in params and arm not in Q_PARAM_OF:
        raise ValueError(f"params.q is defined only for {tuple(Q_PARAM_OF)}, not for {arm!r} (§13.13, I2-23)")
    check_oracle_file(arm, base_strengths_file)
    if base_strengths_file is None:
        if arm in STRENGTHS_ARMS:
            raise ValueError(f"graph arm {arm!r} needs base_strengths_file (Q3-11 (a)), never a silent V0")
        base = {"base_strengths": None, "q_star": None, "q_r_star": None}
    elif arm == ORACLE_ARM:
        if fold is not None:
            raise ValueError("oracle-KG: fold only in selection runs (EX1: KG, KG-random) (Q3-29, A11a)")
        base = {**load_oracle_strengths(Path(base_strengths_file), target=instance), "q_r_star": None}
    else:
        kw = {} if fold is None else {"fold": tuple(fold)}  # fold=None = the default of load_base_strengths
        base = dict(load_base_strengths(Path(base_strengths_file), target=instance, **kw))
    if "q" in params:  # §13.13, I2-23 (a)
        q = params["q"]
        if isinstance(q, bool) or not isinstance(q, int):
            raise ValueError(f"params.q must be an integer, got {q!r}")
        base[Q_PARAM_OF[arm]] = q
    config = arm_config(arm, space_name, dataset=dataset, q_star=base["q_star"], q_r_star=base["q_r_star"],
                        seed=seed, base_strengths=base["base_strengths"])
    return config, (base[Q_USED_OF[arm]] if arm in Q_USED_OF else None)


def build_v006_method(kind: str, params: dict, *, search_space: SearchSpace, budget: int, seed: int, instance: str,
                      base_strengths_file: Path | None, shadow_objective=None,
                      fold: tuple[str, str] | None = None) -> V006Method:
    """§11.4 I-C1, §11.6 I-C1, I-C3 (W-C1, W-C2), §13.1 I-D2, §13.2 I-D8 (W-D2, W-D8): the method of a track-G
    arm; `seed` seeds `random.Random(seed)` (Q3-08). `shadow_objective` (on domain values) is required when the
    arm's shadow measurement is on; `build_method` refuses otherwise (I1-01 (a), W-G14). `fold = (T, S)` only
    for a selection run (EX1), passed to `load_base_strengths`."""
    if kind not in V006_METHODS:
        raise ValueError(f"unknown v006 method {kind!r}")
    config, q_used = _arm_and_config(dict(params), budget=budget, seed=seed, instance=instance,
                             base_strengths_file=base_strengths_file, fold=fold)
    codec = _Codec(search_space)
    index_objective = None if shadow_objective is None else (lambda g: shadow_objective(codec.to_values(g)))
    method = build_method(config, search_space, random.Random(seed), shadow_objective=index_objective)
    wrapper = V006Method(method, search_space, config)
    wrapper.kind = kind
    wrapper.q = q_used  # §13.15 (I2-28 (c)): recorded as "v006"["q"]
    return wrapper
