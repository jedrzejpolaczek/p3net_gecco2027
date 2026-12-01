"""v006 runs in the production harness through new files only (interfaces §12, §12.3; W-H1-W-H8; decision of
the author 2026-11-27, I2-14: existing `scripts/`, `substrates/`, `methods/`, `configs/` unchanged).

- `run_single_v006`: a method kind of `methods.v006_adapter.V006_METHODS` is built by `build_v006_method`
  (instance from the space config's `instance`, strengths file `base_strengths_path(instance)` for graph arms,
  `shadow_objective` = true objectives of the same substrate, outside the budget and the history). Any other
  kind on a v005 space goes to `run_experiment.run_single` unchanged (W-H1); on a v006-only space (II-Plus) it
  is built by `run_experiment.build_method` and run with the same loop as `run_single`.
- `persist_run_v006`: `run_experiment.persist_run` + key "v006" = `p3net.v006.arms.run_record(...)` (§8).
- `build_substrate_v006` / `build_search_space_v006`: the v006 registries; anything else is delegated to the
  `run_experiment` functions, looked up at call time (W-H6, Q3-20).
- G4d (§13.1 I-D2, §13.2 I-D8, §13.8 Q3-28, Q3-29; W-D2, W-D8): before the substrate is built `run_single_v006`
  refuses an unknown instance, an item outside the closed list A11a or EX3 (no runs of its own, R5-A), `fold`
  outside EX1 and EX1 without `fold`, a seed / b / arm outside the item, and an oracle flag that does not match
  the arm; a selection run reads `base_strengths_path(instance, fold=(T, S))`.
- §13.13 (round 17): `params.q` only in EX1 / EX2 / EX4, only for KG / KG-random, on the grid of the item
  (I2-23 (a)); `"v006"["q"]` = the q used by the arm in every v006 run file (§13.15, I2-28 (c)); an EX2 run (b = 100) is the prefix of the b = 350 run and its file has
  the form of `p3net.v006.arms.prefix_record` (I2-24 (a), §13.14 Q3-47).
- R13, oracle (§13.23 I-D39, I-D40, Q3-63; W-D32): oracle-KG reads only `oracle_strengths_path(instance)` in `ORACLE_DIR`
  (`oracle_dir`), every other graph arm only its base file.
- R13, Q-3 (§13.24 I-D41, I-D43, I-D44; W-D34, W-D36, W-D37): the kind `v006_p3net_gate_q` (`GATE_METHODS`) is built by
  `build_gate_method` on v005 and v006 spaces, without a strengths file; `"v006"` of its run file = `gate_record`.
  `item: Q3COST` = the cost measurement (values of `check_q3cost_manifest`); the gate is refused on A11a items (R3-Q3).
"""

from __future__ import annotations

import json
import os
import random
import sys
from pathlib import Path
from typing import Any

EXPERIMENTS_ROOT = Path(__file__).resolve().parent.parent
if str(EXPERIMENTS_ROOT) not in sys.path:
    sys.path.insert(0, str(EXPERIMENTS_ROOT))

from p3net.harness.evaluation_cache import EvaluationCache  # noqa: E402
from p3net.harness.runner import Observation, Runner, RunState  # noqa: E402
from p3net.problem.genotype import CategoricalDomain, Genotype, SearchSpace  # noqa: E402
from p3net.v006.arms import BUDGET, RUN_INSTANCES, prefix_record, run_record  # noqa: E402
from p3net.v006.graph import NB201_SOURCES, SELECTION_GRID, DomainGraph  # noqa: E402
from p3net.v006.measure_base import NB201_TARGET_SEEDS, V005_BUDGET, V005_METHOD  # noqa: E402
from p3net.v006.stages import (  # noqa: E402
    ITEMS,
    Q3COST_BUDGET,
    Q3COST_INSTANCES,
    Q3COST_METHOD,
    Q3COST_SEEDS,
)

from measurement.resources import ResourceMeter, TimedSubstrate  # noqa: E402
from measurement.training_cost import simulated_training_seconds  # noqa: E402
from measurement.v005_checks import level4_checks  # noqa: E402
from methods.multi_fidelity import MultiFidelityRunner  # noqa: E402
from methods.v006_adapter import (  # noqa: E402
    ORACLE_ARM,
    STRENGTHS_ARMS,
    V006_METHODS,
    build_v006_method,
    check_oracle_file,
)
from methods.v006_gate_adapter import GATE_METHODS, build_gate_method, gate_record  # noqa: E402
from scripts import run_experiment  # noqa: E402
from search_spaces._cell_graph import N_EDGES, has_input_output_path  # noqa: E402
from stopping_rules import BudgetOrExplorationCollapse  # noqa: E402
from substrates.v006_substrates import (  # noqa: E402
    NB201SourceHarnessSubstrate,
    NHB2PlusHarnessSubstrate,
)

#: §12.1: base strengths files, one per target instance ("<space>__<dataset>.json").
BASE_DIR = EXPERIMENTS_ROOT / "results" / "v006" / "base"
#: §13.23 I-D38, Q3-63: oracle strengths files, `oracle__<space>__<dataset>.json` (Q3-62); not `BASE_DIR`, which is
#: frozen at G6b.
ORACLE_DIR = EXPERIMENTS_ROOT / "results" / "v006" / "oracle"
IIPLUS_SPACE = "NAS-HPO-Bench-II-Plus"
#: `search_space` field of the II-Plus config (configs/search_spaces/nas_hpo_bench_ii_plus_v006.yaml).
IIPLUS_SEARCH_SPACE = "nhb2plus_genotype"

# -- substrates (W-H5, W-H6) ----------------------------------------------------------------------------

_IIPLUS_SUBSTRATE: NHB2PlusHarnessSubstrate | None = None


def _nb201_source(cfg: dict[str, Any]) -> NB201SourceHarnessSubstrate:
    from p3net.v006.benchmarks.nb201_source import NB201SourceSubstrate

    # I2-16 (closed in G4d, I-D20): fields `dataset` (cifar100 / ImageNet16-120) and `source_seed`, both required;
    # `source_seed: null` = mean over seeds 777 / 888 (§11.1) in every NB201 source config (R7-A, §13.13).
    if "source_seed" not in cfg:
        raise ValueError("nb201_source space config without source_seed (I2-16, R6-C)")
    return NB201SourceHarnessSubstrate(NB201SourceSubstrate(cfg["dataset"], seed=cfg["source_seed"]))


def _nhb2plus(cfg: dict[str, Any]) -> NHB2PlusHarnessSubstrate:
    """W-H5, Q3-21: one bridge per process; a closed one is replaced."""
    global _IIPLUS_SUBSTRATE
    if _IIPLUS_SUBSTRATE is None or _IIPLUS_SUBSTRATE.bridge_pid() is None:
        from p3net.v006.benchmarks.nhb2plus import NHB2PlusSubstrate

        _IIPLUS_SUBSTRATE = NHB2PlusHarnessSubstrate(NHB2PlusSubstrate())
    return _IIPLUS_SUBSTRATE


#: §12.1: `substrate` field of configs/search_spaces/*_v006.yaml -> builder.
V006_SUBSTRATES = {"nb201_source": _nb201_source, "nhb2plus": _nhb2plus}


def build_substrate_v006(search_space_config: dict[str, Any]):
    """§12.1, W-H6: v006 substrates; any other name -> `run_experiment.build_substrate` (looked up now)."""
    builder = V006_SUBSTRATES.get(search_space_config.get("substrate"))
    if builder is None:
        return run_experiment.build_substrate(search_space_config)
    return builder(search_space_config)


# -- search spaces (W-H6) ---------------------------------------------------------------------------------

def iiplus_search_space() -> SearchSpace:
    """D-N1: the space of `NHB2PlusSubstrate.space()` (domain values = `nhb2plus.DOMAINS`), built without
    starting a bridge."""
    from p3net.v006.benchmarks.nhb2plus import DOMAINS, VARIABLES

    return SearchSpace(domains=tuple(CategoricalDomain(values=DOMAINS[n]) for n in VARIABLES))


def iiplus_validity(genotype: Genotype) -> float:
    """g(x) <= 0 iff an input-output path exists (the NAS-HPO-Bench-II rule, `nas_hpo_bench_ii_genotype.py:103-108`)."""
    return -1.0 if has_input_output_path(tuple(genotype.values[:N_EDGES]), "none") else 1.0


def build_search_space_v006(search_space_config: dict[str, Any]):
    """§12.1, W-H6: II-Plus -> (`iiplus_search_space()`, `iiplus_validity`); anything else ->
    `run_experiment.build_search_space` (looked up now)."""
    if search_space_config.get("search_space") == IIPLUS_SEARCH_SPACE:
        return iiplus_search_space(), iiplus_validity
    return run_experiment.build_search_space(search_space_config)


def _is_v006_space(search_space_config: dict[str, Any]) -> bool:
    return (search_space_config.get("search_space") == IIPLUS_SEARCH_SPACE
            or search_space_config.get("substrate") in V006_SUBSTRATES)


# -- base strengths files (W-H3) --------------------------------------------------------------------------

def _encoded(instance: str) -> str:
    space, sep, dataset = instance.partition("/")
    if not sep:
        raise ValueError(f"instance {instance!r} is not '<space>/<dataset>' (I-S7)")
    return f"{space}__{dataset}"


def base_strengths_path(instance: str, *, fold: tuple[str, str] | None = None, root: Path = BASE_DIR) -> Path:
    """§12.1: `root / "<space>__<dataset>.json"`; §13.2 I-D8, Q1-48 (i): with `fold = (T, S)` (selection run on
    S = `instance`) `root / "<T>__<S>__fold.json"`, each instance encoded as in §12.1."""
    if fold is None:
        return Path(root) / f"{_encoded(instance)}.json"
    target, held_out = fold
    if held_out != instance:
        raise ValueError(f"fold {tuple(fold)!r}: the selection run is on S = {held_out!r}, not on {instance!r}")
    return Path(root) / f"{_encoded(target)}__{_encoded(held_out)}__fold.json"


def oracle_strengths_path(instance: str, *, root: Path = ORACLE_DIR) -> Path:
    """§13.23 I-D38, Q1-77, Q3-62 (W-D32): `root / "oracle__<space>__<dataset>.json"`."""
    return Path(root) / f"oracle__{_encoded(instance)}.json"


# -- stage guards of a run (G4d: W-D2, W-D8; A11a) --------------------------------------------------------

#: A11a: items with runs of their own (EX3 = the V0 runs of EX2, R5-A).
RUN_ITEMS: tuple[str, ...] = tuple(k for k, v in ITEMS.items() if v["runs"] > 0)
#: §13.19 I-D27, §13.20 Q3-53: `item` of the NB201 source target runs (configs v006_tgt__*); not in `ITEMS`.
TARGETS_ITEM = "TGT"
#: §13.24 I-D43: `item` of the cost runs of the gate arm (configs q3cost__*); not in `ITEMS`.
Q3COST_ITEM = "Q3COST"
#: §13.13 (I2-23 (a)): items whose KG / KG-random runs take q from `params.q`, with the allowed q (EX1: the
#: selection grid of D-G7; EX2, EX4: q in {10, 30}, A11a).
Q_GRID_OF: dict[str, tuple[int, ...]] = {"EX1": SELECTION_GRID, "EX2": (10, 30), "EX4": (10, 30)}
Q_PARAM_ITEMS: frozenset[str] = frozenset(Q_GRID_OF)
#: §13.13 (I2-23): the arms that take `params.q`.
Q_ARMS: frozenset[str] = frozenset({"KG", "KG-random"})


def run_item(method_config: dict[str, Any], search_space_config: dict[str, Any], budget: int,
             seed: int) -> tuple[str | None, tuple[str, str] | None]:
    """Q3-29 (a), Q3-31, R5-A (W-D8): `(item, fold)` of a run, checked before any data access.
    - `instance` (when present) must be a run instance of track G (default refusal, Q1-38);
    - no `item` = main run (configs/pipeline/v006.yaml): no `fold`, no `params.q`;
    - `item` TGT / Q3COST: method, instance, seed and b of `check_targets_manifest` / `check_q3cost_manifest`;
    - `item` in RUN_ITEMS (EX3 and the gate arm refused, R3-Q3); seed, b and instance of the item (A11a); a v006
      arm of the item;
    - `item == "EX1"` needs `fold: [T, S]` with S = instance and (T, S) one of the 20 folds (A11a EX1); the
      other items take no `fold`."""
    instance = search_space_config.get("instance")
    if instance is not None and instance not in RUN_INSTANCES:
        raise ValueError(f"unknown run instance {instance!r} (Q3-31, Q1-38)")
    item = search_space_config.get("item")
    fold = search_space_config.get("fold")
    params = method_config.get("params") or {}
    v006 = method_config.get("method") in V006_METHODS
    if item is None:
        if fold is not None:
            raise ValueError("fold without item: only selection runs (EX1) have a fold (Q3-29)")
        if v006 and "q" in params:
            raise ValueError("params.q outside a selection / pilot run: main runs take q* from the base file")
        return None, None
    if item == TARGETS_ITEM:  # §13.21 I2-30 (a): the values of check_targets_manifest (I-D27)
        if fold is not None:
            raise ValueError("TGT: fold only in selection runs (EX1) (Q3-29)")
        if method_config.get("method") != V005_METHOD:
            raise ValueError(f"TGT: method {method_config.get('method')!r} != {V005_METHOD!r} (I-D27)")
        if instance not in NB201_SOURCES:
            raise ValueError(f"TGT: instance {instance!r} is not an NB201 source (I-D27)")
        if seed not in NB201_TARGET_SEEDS:
            raise ValueError(f"TGT: seed {seed} outside {NB201_TARGET_SEEDS[0]}-{NB201_TARGET_SEEDS[-1]} (A8-I)")
        if isinstance(budget, bool) or budget != V005_BUDGET:
            raise ValueError(f"TGT: b = {budget}, I-D27: {V005_BUDGET}")
        return item, None
    if item == Q3COST_ITEM:  # W-D36: the values of check_q3cost_manifest (I-D43)
        if fold is not None:
            raise ValueError("Q3COST: fold only in selection runs (EX1) (Q3-29)")
        if method_config.get("method") != Q3COST_METHOD:
            raise ValueError(f"Q3COST: method {method_config.get('method')!r} != {Q3COST_METHOD!r} (I-D43)")
        if instance not in Q3COST_INSTANCES:
            raise ValueError(f"Q3COST: instance {instance!r} outside {Q3COST_INSTANCES} (I-D43, R3-Q3)")
        if seed not in Q3COST_SEEDS:
            raise ValueError(f"Q3COST: seed {seed} outside {Q3COST_SEEDS} (I-D43, R3-Q3)")
        if isinstance(budget, bool) or budget != Q3COST_BUDGET:
            raise ValueError(f"Q3COST: b = {budget}, I-D43: {Q3COST_BUDGET}")
        return item, None
    if item == "EX3":
        raise ValueError("EX3 has no runs of its own: Y is computed from the V0 runs of EX2 (R5-A)")
    if item not in RUN_ITEMS:
        raise ValueError(f"item {item!r} is not on the closed list A11a {RUN_ITEMS}")
    if method_config.get("method") in GATE_METHODS:
        raise ValueError(f"{item}: {method_config['method']!r} is not a track-G arm and not on A11a (R3-Q3, I-D43)")
    spec = ITEMS[item]
    if seed not in spec["seeds"]:
        raise ValueError(f"{item}: seed {seed} outside A11a {spec['seeds'][0]}-{spec['seeds'][-1]}")
    if int(budget) != spec["b"]:
        raise ValueError(f"{item}: b = {budget}, A11a: {spec['b']}")
    if instance not in spec["instances"]:
        raise ValueError(f"{item}: instance {instance!r} outside A11a")
    if v006:
        if params.get("arm") not in spec["arms"]:
            raise ValueError(f"{item}: arm {params.get('arm')!r} outside A11a {spec['arms']}")
        if "q" in params:  # §13.13, I2-23 (a)
            q = params["q"]
            if item not in Q_PARAM_ITEMS:
                raise ValueError(f"{item}: params.q only in {sorted(Q_PARAM_ITEMS)} (§13.13, I2-23)")
            if params.get("arm") not in Q_ARMS:
                raise ValueError(f"{item}: params.q only for {sorted(Q_ARMS)}, not {params.get('arm')!r} (§13.13)")
            if isinstance(q, bool) or not isinstance(q, int) or q not in Q_GRID_OF[item]:
                raise ValueError(f"{item}: q = {q!r} outside the grid {Q_GRID_OF[item]} (§13.13, D-G7, A11a)")
    if item != "EX1":
        if fold is not None:
            raise ValueError(f"{item}: fold only in selection runs (EX1) (Q3-29)")
        return item, None
    if not isinstance(fold, (list, tuple)) or len(fold) != 2:
        raise ValueError("EX1: selection run without fold [T, S] (Q3-29, I-D8)")
    fold = (str(fold[0]), str(fold[1]))
    if fold not in spec["folds"] or fold[1] != instance:
        raise ValueError(f"EX1: fold {fold!r} is not a fold (T, S) with S = run instance {instance!r} (A11a)")
    return item, fold


# -- runs (W-H1, W-H3, W-H4) ------------------------------------------------------------------------------

def _execute(make_method, search_space_config, budget: int, seed: int, substrate):
    """The loop of `run_experiment.run_single` (ResourceMeter, TimedSubstrate, Runner with
    BudgetOrExplorationCollapse, level 4, evaluation metrics), with the v006 builders. `make_method(search_space,
    validity, rng, cache, timed, objective_of)` builds the method; `objective_of(g)` = the true objectives of `g`
    read from this run's evaluations, else one substrate query outside the budget and the history (W-H4)."""
    search_space, validity = build_search_space_v006(search_space_config)
    if substrate is None:
        substrate = build_substrate_v006(search_space_config)
    timed = TimedSubstrate(substrate)
    rng = random.Random(seed)
    cache = EvaluationCache()
    evaluated: dict[Genotype, tuple[float, ...]] = {}
    shadow_queries = [0]

    def objective(g: Genotype):
        o = timed.objectives(g)
        evaluated[g] = tuple(o)
        return o

    def objective_of(g: Genotype):
        o = evaluated.get(g)
        if o is None:  # deterministic substrate (base.py: deterministic = True)
            shadow_queries[0] += 1
            o = tuple(substrate.objectives(g))
        return o

    with ResourceMeter(timed) as meter:
        method = make_method(search_space, validity, rng, cache, timed, objective_of)
        if getattr(method, "multi_fidelity", False):
            mf_runner = MultiFidelityRunner(substrate=timed, budget=budget)
            state = mf_runner.run(method)
            method.fidelity_queries = mf_runner.queries
            method.cost_used = mf_runner.cost_used
        else:
            state = Runner(objective=objective, budget=budget, stopping_rule=BudgetOrExplorationCollapse()).run(method)
    resources = meter.as_dict()
    resources["device"] = getattr(method, "device", "cpu")
    resources["simulated_training_seconds"] = simulated_training_seconds(substrate, state, method)
    resources["shadow_substrate_queries"] = shadow_queries[0]
    if hasattr(method, "v005_info"):  # level 4 and evaluation metrics, as run_single
        method.level4 = level4_checks(kind=method.kind, budget=budget, evaluations_used=state.evaluations_used,
                                      cost_used=getattr(method, "cost_used", None),
                                      multi_fidelity=getattr(method, "multi_fidelity", False),
                                      info=method.v005_info, resources=resources)
        method.evaluation_metrics = run_experiment._evaluation_metrics(substrate, state, method)
    return run_experiment.RunResult(state=state, cache=cache, method=method, resources=resources)


def _strengths_file(method_config: dict[str, Any], instance: str, base_dir: Path | None,
                    fold: tuple[str, str] | None = None, oracle_dir: Path | None = None) -> Path | None:
    """W-H3, W-D32 (I-D39, Q3-63): graph arms (and KG-f1 / KG-f2) read `base_strengths_path(instance, fold=fold)`,
    oracle-KG only `oracle_strengths_path(instance)`; V0 / V0-v005-order open neither. I-D2, Q3-28 (W-D2): the oracle
    flag of the file must match the arm."""
    arm = (method_config.get("params") or {}).get("arm")
    if arm not in STRENGTHS_ARMS:
        return None
    if arm == ORACLE_ARM:
        path = oracle_strengths_path(instance, root=ORACLE_DIR if oracle_dir is None else oracle_dir)
        if not path.is_file():
            raise ValueError(f"oracle-KG: no oracle file of p3net.v006.oracle for {instance}: {path} (I-D2, I-D39)")
        check_oracle_file(arm, path)
        return path
    path = base_strengths_path(instance, fold=fold, root=BASE_DIR if base_dir is None else base_dir)
    if not path.is_file():
        raise ValueError(f"base strengths file missing for {instance}: {path} (W-H3, Q3-11)")
    check_oracle_file(arm, path)
    return path


def run_single_v006(method_config: dict[str, Any], search_space_config: dict[str, Any], budget: int, seed: int, *,
                    substrate=None, base_dir: Path | None = None, oracle_dir: Path | None = None):
    """§12.1, §12.3 I-H3 (W-H1, W-H3, W-H4); `oracle_dir` (Q3-63): directory of the oracle files, None = `ORACLE_DIR`;
    G4d guards (`run_item`, `_strengths_file`) before the substrate is
    built. §13.13 (I2-24 (a)): an item with b < 350 (EX2, b = 100) builds the arm at b = 350 (G1-V3) and stops the
    run at b, i.e. the run is the b-prefix of the b = 350 run; `persist_run_v006` writes its file as
    `prefix_record`."""
    item, fold = run_item(method_config, search_space_config, budget, seed)
    kind = method_config["method"]
    if kind in GATE_METHODS:  # I-D41 (W-D34): every space of the Q-3 plans, at the requested budget

        def make_gate(search_space, validity, rng, cache, timed, objective_of):
            return build_gate_method(kind, method_config.get("params") or {}, search_space=search_space,
                                     budget=budget, seed=seed)

        return _execute(make_gate, search_space_config, budget, seed, substrate)
    if kind not in V006_METHODS:
        if not _is_v006_space(search_space_config):
            return run_experiment.run_single(method_config, search_space_config, budget, seed, substrate=substrate)
        # I2-17, §12.4 I-H6: e.g. MO-LS on II-Plus -- run_single does not know the II-Plus space; same method
        # construction (run_experiment.build_method), same loop.

        def make_v005(search_space, validity, rng, cache, timed, objective_of):
            return run_experiment.build_method(method_config, search_space=search_space, validity=validity, rng=rng,
                                               cache=cache, seed=seed, substrate=timed, budget=budget)

        return _execute(make_v005, search_space_config, budget, seed, substrate)

    instance = search_space_config["instance"]
    strengths = _strengths_file(method_config, instance, base_dir, fold, oracle_dir)
    arm_budget = BUDGET if item is not None and budget < BUDGET else budget  # §13.13, I2-24 (a)

    def make_v006(search_space, validity, rng, cache, timed, objective_of):
        return build_v006_method(kind, method_config.get("params", {}), search_space=search_space,
                                 budget=arm_budget, seed=seed, instance=instance, base_strengths_file=strengths,
                                 shadow_objective=objective_of, fold=fold)

    result = _execute(make_v006, search_space_config, budget, seed, substrate)
    result.method.prefix_of = arm_budget if arm_budget != budget else None  # I2-24: read by persist_run_v006
    return result


# -- run files (W-H2) -------------------------------------------------------------------------------------

def _plain(x):
    """JSON form of the v006 record: genotypes as value lists, graphs as sorted edge lists."""
    if isinstance(x, Genotype):
        return [_plain(v) for v in x.values]
    if isinstance(x, DomainGraph):
        return {"edges_f1": sorted(map(list, x.edges_f1)), "edges_f2": sorted(map(list, x.edges_f2)),
                "definition_edges": sorted(map(list, x.definition_edges))}
    if isinstance(x, dict):
        return {str(k): _plain(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_plain(v) for v in x]
    if isinstance(x, (set, frozenset)):
        return sorted(_plain(v) for v in x)
    if x is None or isinstance(x, (bool, int, float, str)):
        return x
    if hasattr(x, "item"):
        return x.item()
    return repr(x)


def v006_record(result) -> dict[str, Any]:
    """W-H2, W-H4: `run_record(config, method, state)` of the v006 method (history in value indices, as the
    method holds it); on II-Plus `functional_duplicates` from `nhb2plus.functional_key`; `shadow` always present;
    `shadow_evaluations` = substrate queries made by the shadow measurement (Q3-27 (a): one `shadow_check` needs
    f(x) and f(candidate); a value already known from this run's evaluations costs no query, so a check costs 0-2);
    `shadow_checks` = number of `shadow_check` events."""
    wrapper = result.method
    config = wrapper.config()
    state = RunState(history=[Observation(genotype=wrapper.codec.to_indices(o.genotype), objectives=o.objectives)
                              for o in result.state.history], evaluations_used=result.state.evaluations_used)
    fk = None
    if config.get("space") == IIPLUS_SPACE:
        from p3net.v006.benchmarks.nhb2plus import functional_key as fk
    rec = run_record(config, wrapper.method, state, functional_key=fk)
    rec["shadow"] = config.get("shadow")
    log = rec.get("mechanism_log") or []
    rec["shadow_evaluations"] = int((result.resources or {}).get("shadow_substrate_queries", 0))
    rec["shadow_checks"] = sum(1 for e in log if e.get("event") == "shadow_check")
    rec["q"] = getattr(wrapper, "q", None)  # §13.15 (I2-28 (c)): q used by the arm, None for arms without q
    return _plain(rec)


def persist_run_v006(result, **kw) -> Path:
    """§12.1, W-H2: `run_experiment.persist_run(result, **kw)`; for a v006 method the file also gets the key
    "v006" (rewritten atomically, as persist_run). §13.13 (I2-24 (a)), §13.14 (Q3-47): a run stopped below the
    arm budget (EX2) is written as `prefix_record(file, b=evaluations_used)`: `budget` = `evaluations_used` = b on
    both levels, `"v006"["prefix_of"]` = 350, every end-of-run field None (I1-13 (b)). A gate run (I-D44, W-D37):
    "v006" = `gate_record`, also when the run ended before b with `exploration_collapse`."""
    path = Path(run_experiment.persist_run(result, **kw))
    kind = getattr(result.method, "kind", None)
    if kind not in V006_METHODS and kind not in GATE_METHODS:
        return path
    payload = json.loads(path.read_text(encoding="utf-8"))
    if kind in GATE_METHODS:
        payload["v006"] = _plain(gate_record(result.method, result.state.evaluations_used))
    else:
        payload["v006"] = v006_record(result)
    if getattr(result.method, "prefix_of", None) is not None:  # §13.13, I2-24 (a)
        payload = prefix_record(payload, b=int(payload["v006"]["evaluations_used"]))
    tmp = path.with_name(path.name + ".tmp")
    with open(tmp, "w", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, indent=2))
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp, path)
    return path
