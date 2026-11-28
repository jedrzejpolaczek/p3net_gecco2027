"""Arm configurations and guards of track G (card `elympus-domain-graph.md` §2, D-G5-D-G9, D-G11;
interfaces §3, §8, §10 I-S1, I-S2, I-S8, I-S10, I-S11).

An arm configuration is a plain dict. Graph arms differ from V0 only in "graph", V0-v005-order only in
"value_order" (W-G22). Graphs: KG / oracle-KG = top-q* pairs of the base per objective (D-G5); KG-random =
k(q_r*) edges per objective drawn from the stream seed + 10**6 (R2-D20), also when q_r* = q* (R2-D20a, I-D1);
weak / bad = KG with 10 % / 50 % swaps (G1-V7, R2-D12). Exploratory KG-f1 / KG-f2 (I-D7, R4 S22): the KG graph
of one objective, the other empty, only on NB201/cifar10-valid. `prefix_record` (I-D12): the b = 100 prefix
of a b = 350 run file. On II-Plus the ranking runs over the 28 pairs
shared with NAS-HPO-Bench-II and the momentum-optimizer pair is a definition edge outside P+, k and the
random draw (D-G9, R3-N6, W-G18). MO-LS is the v005 `MOLS` unchanged (W-G19, G2-D1).
"""

from __future__ import annotations

import copy
import logging
from collections.abc import Mapping

from p3net.harness.runner import RunState
from p3net.v005.baselines.mo_ls import MOLS
from p3net.v006.elympus import P3ELyMPuSV6
from p3net.v006.graph import (
    EMPTY_GRAPH,
    DomainGraph,
    Pair,
    all_pairs,
    arm_rng,
    graph_hash,
    k_edges,
    perturbed_graph,
    sample_graph,
    top_k_edges,
)

_LOG = logging.getLogger(__name__)

ARMS: tuple[str, ...] = ("V0", "V0-v005-order", "KG", "KG-random", "weak", "bad", "oracle-KG", "MO-LS")
SPACES: tuple[str, ...] = ("NB201", "JAHS-Bench-201", "FCNet", "NAS-HPO-Bench-II", "NAS-HPO-Bench-II-Plus")
IIPLUS = "NAS-HPO-Bench-II-Plus"
#: card §2: arms run on 9 spaces (without II-Plus); Q1-22
NOT_ON_IIPLUS: frozenset[str] = frozenset({"V0-v005-order", "weak", "bad"})
GRAPH_ARMS: frozenset[str] = frozenset({"KG", "KG-random", "weak", "bad", "oracle-KG"})
#: I-D7 (R4 S22; §13.8 Q1-47 (i) (b)): exploratory arms outside H1' / H2'; `ARMS` unchanged
EXPLORATORY_ARMS: tuple[str, ...] = ("KG-f1", "KG-f2")
#: I-D7 (Q1-47 (ii)): the only instance of the exploratory arms
EXPLORATORY_INSTANCE = "NB201/cifar10-valid"
#: I-D12 (G1-V3; §13.8 Q1-49 (b)): fields of the v006 record that depend on the end of the run
END_OF_RUN_FIELDS: tuple[str, ...] = ("final_vig", "stop_reason", "diagnostics", "shadow_evaluations", "shadow_checks")
#: §13.13 (I1-13 (b)): top-level fields that depend on the end of the run -> None in `prefix_record`
TOP_END_OF_RUN_FIELDS: tuple[str, ...] = ("diagnostics", "resources", "evaluation_metrics")
#: card §2, G1-V3: every arm at b = 350
BUDGET = 350
#: G1-V7, R2-D12: swap fractions of the broken graphs
SWAP_FRACTION: dict[str, float] = {"weak": 0.1, "bad": 0.5}
#: number of genotype coordinates per space (v005 genotypes): NB201 6 cell edges
#: (`experiments/search_spaces/nas_bench_201_genotype.py`), JAHS 6 + 4 (`nas_genotype.py:47-52`), FCNet 9
#: (`fcnet_genotype.py:41-51`), NAS-HPO-Bench-II 6 + 2 (`nas_hpo_bench_ii_genotype.py:58`); II-Plus from
#: `p3net.v006.benchmarks.nhb2plus.VARIABLES`
N_VARS: dict[str, int] = {"NB201": 6, "JAHS-Bench-201": 10, "FCNet": 9, "NAS-HPO-Bench-II": 8}
#: R2-D11 after b-1 / Q1-27: shadow measurement scope by space
SHADOW_BY_SPACE: dict[str, str] = {"JAHS-Bench-201": "first100"}
#: D-G8 / R2-D13: selection seeds and budget
SELECTION_SEEDS: tuple[int, ...] = tuple(range(1, 31))
#: D-G10: sources of the base per target instance (rotation G1-10; NHB / II-Plus <- G1-15 slice)
_NB201_SOURCES = ("NB201/cifar100", "NB201/ImageNet16-120")
_JAHS = ("JAHS-Bench-201/cifar10", "JAHS-Bench-201/colorectal", "JAHS-Bench-201/fashion")
_FCNET = ("FCNet/protein", "FCNet/slice", "FCNet/naval", "FCNet/parkinsons")
#: instances with an arm configuration: targets, plus NB201 sources for selection runs (D-G8)
RUN_INSTANCES: frozenset[str] = frozenset(
    {"NB201/cifar10-valid", *_NB201_SOURCES, *_JAHS, *_FCNET,
     "NAS-HPO-Bench-II/cifar10", "NAS-HPO-Bench-II-Plus/cifar10"})


def base_sources(target: str) -> tuple[str, ...]:
    """D-G10 (G1-10, G1-O6, G1-15): source instances of the base of a target instance."""
    if target == "NB201/cifar10-valid":
        return _NB201_SOURCES
    for family in (_JAHS, _FCNET):
        if target in family:
            return tuple(s for s in family if s != target)
    if target in ("NAS-HPO-Bench-II/cifar10", "NAS-HPO-Bench-II-Plus/cifar10"):
        return ("G1-15/cifar100",)
    raise ValueError(f"{target!r} is not a target instance of track G")


# ---------------------------------------------------------------------------
# Guards
# ---------------------------------------------------------------------------

def guard_no_nkg(config: dict) -> None:
    """W-G20 (Plan (b-1)): ValueError for an NKG arm, any spelling "NKG*"."""
    arm = str(config.get("arm", ""))
    if arm.strip().upper().startswith("NKG"):
        raise ValueError(f"NKG arms are not part of plan (b-1): {arm!r}")


# ---------------------------------------------------------------------------
# Graphs of the arms
# ---------------------------------------------------------------------------

def _layout(space_name: str) -> tuple[int, list[Pair], frozenset[Pair]]:
    """(n_vars, pairs eligible for P+ / the random draw, definition edges)."""
    if space_name != IIPLUS:
        n = N_VARS[space_name]
        return n, all_pairs(n), frozenset()
    from p3net.v006.benchmarks.nhb2plus import DEFINITION_PAIR, NHB2_SHARED_PAIRS, VARIABLES

    names = list(VARIABLES)
    shared = sorted((min(names.index(a), names.index(b)), max(names.index(a), names.index(b)))
                    for a, b in NHB2_SHARED_PAIRS)
    i, j = DEFINITION_PAIR
    return len(names), shared, frozenset({(min(i, j), max(i, j))})


def _eligible(strengths: Mapping[Pair, float], pairs: list[Pair]) -> dict[Pair, float]:
    allowed = set(pairs)
    out = {}
    for p, d in strengths.items():
        q = (min(p), max(p))
        if q in allowed:
            out[q] = float(d)
    return out


def _kg_graph(base: Mapping[int, Mapping[Pair, float]], q: int | None, pairs, definition) -> DomainGraph:
    if q is None:
        _LOG.warning("q is None (no pair with D > 0, D-G7 / A3): empty graph, arm = control q = 0")
        return DomainGraph(edges_f1=frozenset(), edges_f2=frozenset(), definition_edges=definition)
    e = [top_k_edges(_eligible(base[c], pairs), q) for c in (0, 1)]
    return DomainGraph(edges_f1=e[0], edges_f2=e[1], definition_edges=definition)


def _p_plus(base, c: int, pairs) -> int:
    return sum(1 for d in _eligible(base[c], pairs).values() if d > 0)


def _arm_graph(arm: str, space_name: str, *, q_star, q_r_star, seed, base) -> DomainGraph:
    if arm in ("V0", "V0-v005-order", "MO-LS"):
        return EMPTY_GRAPH
    if base is None:
        raise ValueError(f"arm {arm!r} needs base_strengths")
    n, pairs, definition = _layout(space_name)
    kg = _kg_graph(base, q_star, pairs, definition)
    if arm in ("KG", "oracle-KG"):
        return kg
    if arm == "KG-f1":  # I-D7 (R4 S22): KG graph of f1 only, f2 empty
        return DomainGraph(edges_f1=kg.edges_f1, edges_f2=frozenset(), definition_edges=kg.definition_edges)
    if arm == "KG-f2":
        return DomainGraph(edges_f1=frozenset(), edges_f2=kg.edges_f2, definition_edges=kg.definition_edges)
    if arm == "KG-random":
        # I-D1 (R2-D20a, W-D1): always drawn, also when q_r* = q* (the rule "= KG" is removed)
        k = [0 if q_r_star is None else k_edges(q_r_star, _p_plus(base, c, pairs)) for c in (0, 1)]
        # I1-02 (a): II-Plus random draw over every pair except the definition edge (R2-D12)
        candidates = [p for p in all_pairs(n) if p not in definition]
        return sample_graph(candidates, k[0], k[1], arm_rng(seed), definition)
    return perturbed_graph(kg, SWAP_FRACTION[arm], n, arm_rng(seed))  # weak, bad


# ---------------------------------------------------------------------------
# Configuration and construction
# ---------------------------------------------------------------------------

def arm_config(arm: str, space_name: str, *, dataset: str, q_star: int | None, q_r_star: int | None,
               seed: int, base_strengths: Mapping[int, Mapping[Pair, float]] | None) -> dict:
    """Arm configuration (card §2; interfaces §3, §10 I-S1, I-S2, I-S8). W-G10, W-G11, W-G12, W-G18,
    W-G19, W-G20, W-G22: graph arms differ from V0 only in "graph", V0-v005-order only in "value_order";
    MO-LS = v005 MOLS (differs between runs only in seed / space / budget)."""
    guard_no_nkg({"arm": arm})
    if arm not in ARMS + EXPLORATORY_ARMS:
        raise ValueError(f"unknown arm {arm!r}; expected one of {ARMS + EXPLORATORY_ARMS}")
    if space_name not in SPACES:
        raise ValueError(f"unknown space {space_name!r}; expected one of {SPACES}")
    instance = f"{space_name}/{dataset}"
    if instance not in RUN_INSTANCES:
        raise ValueError(f"no arm configuration for instance {instance!r}")
    if arm in EXPLORATORY_ARMS and instance != EXPLORATORY_INSTANCE:
        raise ValueError(f"arm {arm!r} runs only on {EXPLORATORY_INSTANCE} (R4 S22, I-D7)")
    if space_name == IIPLUS and arm in NOT_ON_IIPLUS:
        raise ValueError(f"arm {arm!r} does not run on {IIPLUS} (card §2, Q1-22)")
    graph = _arm_graph(arm, space_name, q_star=q_star, q_r_star=q_r_star, seed=seed, base=base_strengths)
    mols = arm == "MO-LS"
    return {
        "arm": arm,
        "method": "MOLS" if mols else "P3ELyMPuSV6",
        "graph": graph,
        "value_order": None if mols else ("v005" if arm == "V0-v005-order" else "full"),
        "shadow": "off" if mols else SHADOW_BY_SPACE.get(space_name, "all"),
        "seed": seed,
        "space": space_name,
        "dataset": dataset,
        "budget": BUDGET,
    }


def build_method(config: dict, space, rng, *, shadow_objective=None):
    """Method of an arm configuration (interfaces §3, §10 I-S8; W-G19, W-G22). shadow != "off" needs
    `shadow_objective` (Q1-13: ValueError, also here)."""
    guard_no_nkg(config)
    if config["method"] == "MOLS":
        return MOLS(space, config["budget"], rng)
    if config["method"] != "P3ELyMPuSV6":
        raise ValueError(f"unknown method {config['method']!r}")
    graph = config["graph"]
    return P3ELyMPuSV6(space, config["budget"], rng, graph=None if graph is None or graph.is_empty() else graph,
                       value_order=config["value_order"], shadow=config["shadow"],
                       shadow_objective=shadow_objective)


def _functional_duplicates(state: RunState, functional_key) -> int:
    """R2-D14, I-L2 (Q1-40 (a)): evaluations whose functional key already occurred earlier in the history."""
    keys = [functional_key(o.genotype) for o in state.history]
    return len(keys) - len(set(keys))


def run_record(config: dict, method, state: RunState, *, functional_key=None) -> dict:
    """§8 (Z-4), I-S10, I-L2: run record = v005 fields (class, config, diagnostics, stop_reason; v005 adapter
    `_info`) + arm, graph_hash, mechanism_log (None for MO-LS, Q1-33) and shadow when enabled. With
    `functional_key` (II-Plus: `nhb2plus.functional_key`) the `final_vig` entry of the copied log gets the
    number of functional duplicates; the method's own log stays None."""
    rec: dict = {"class": type(method).__name__}
    for name in ("config", "diagnostics"):
        fn = getattr(method, name, None)
        if callable(fn):
            rec[name] = fn()
    rec["stop_reason"] = getattr(method, "stop_reason", None)
    rec.update({"arm": config["arm"], "space": config.get("space"), "dataset": config.get("dataset"),
                "seed": config.get("seed"), "budget": config.get("budget"),
                "evaluations_used": state.evaluations_used, "graph_hash": graph_hash(config.get("graph")),
                "mechanism_log": method.mechanism_log if isinstance(method, P3ELyMPuSV6) else None})
    dup = None if functional_key is None else _functional_duplicates(state, functional_key)
    if rec["mechanism_log"] is not None:
        rec["mechanism_log"][-1]["functional_duplicates"] = dup
        rec["final_vig"] = dict(rec["mechanism_log"][-1])  # Q1-40, §11.5 I-L2: top-level key
    else:
        # I1-11 (accepted, g4/v006-g4-answers.md round 5): MO-LS has no VIG; one record schema for every
        # method, "final_vig" keeps only the duplicate counter (R2-D14: share per method)
        rec["final_vig"] = {"functional_duplicates": dup}
    shadow = getattr(method, "shadow", "off")
    if shadow != "off":
        rec["shadow"] = shadow
    return rec


def prefix_record(run_file: Mapping, *, b: int = 100) -> dict:
    """W-D12 (I-D12, G1-V3; §13.8 Q1-49 (b), §13.9 Q1-56 (b), §13.10 Q1-60): the run file `{"history", "v006",
    ...}` of a b = 350 run cut to its first `b` evaluations -- the run at budget b (prefix property G1-V3).

    `"history"[:b]`; top-level and v006 `budget` = `evaluations_used` = b; `mechanism_log` up to (excluding)
    the (b + 1)-th `"evaluation"` event; every end-of-run field = None (§13.13, I1-13 (b)): top level
    `TOP_END_OF_RUN_FIELDS`, in `"v006"` `END_OF_RUN_FIELDS`;
    `v006["prefix_of"]` = the budget of the input run. The input is not changed. ValueError when the run has
    fewer than b evaluations or when the number of `"evaluation"` events != `evaluations_used` (§13.9)."""
    out = copy.deepcopy(dict(run_file))
    rec = out["v006"]
    log = rec.get("mechanism_log")
    if log is None:
        raise ValueError("prefix_record needs a mechanism_log (P3ELyMPuSV6 run)")
    used = rec.get("evaluations_used")
    marks = [n for n, e in enumerate(log) if e.get("event") == "evaluation"]
    if len(marks) != used:
        raise ValueError(f"{len(marks)} 'evaluation' events != evaluations_used = {used} (§13.9)")
    if used < b or len(out["history"]) < b:
        raise ValueError(f"run has {used} evaluations, fewer than b = {b}")
    cut = marks[b] if len(marks) > b else len(log)
    out["history"] = out["history"][:b]
    out["budget"] = b
    out["evaluations_used"] = b
    rec["prefix_of"] = rec.get("budget")
    rec["mechanism_log"] = log[:cut]
    rec["budget"] = b
    rec["evaluations_used"] = b
    for key in TOP_END_OF_RUN_FIELDS:
        out[key] = None
    for key in END_OF_RUN_FIELDS:
        rec[key] = None
    return out


def selection_config(fold: tuple[str, str], q: int, which: str) -> dict:
    """W-G10 (D-G8, G1-V5, R2-D13; I-S11): selection of q* on KG ("q_star") or q_r* on KG-random
    ("q_r_star") at b = 350, seeds 1-30; fold = (T, S): base sources = sources(T) \\ {S}, never T."""
    arms = {"q_star": "KG", "q_r_star": "KG-random"}
    if which not in arms:
        raise ValueError(f"which must be one of {tuple(arms)}")
    target, held_out = fold
    sources = base_sources(target)
    if held_out not in sources:
        raise ValueError(f"{held_out!r} is not a source of {target!r}")
    if target in ("NAS-HPO-Bench-II/cifar10", "NAS-HPO-Bench-II-Plus/cifar10"):
        raise ValueError("NHB / II-Plus take q by transfer_q from NB201 (D-G9), no selection")
    return {"arm": arms[which], "fold": (target, held_out), "q": q, "budget": BUDGET,
            "seeds": SELECTION_SEEDS, "sources": [s for s in sources if s != held_out]}
