"""NAS-HPO-Bench-II-Plus adapter (card `notes/plans/v006/v006-sources/nashpobench2plus.md`, D-N1-D-N9,
W-N1-W-N12; interfaces §5 and §10 I-N1-I-N3, I-S12).

The benchmark's API imports as `nashpobench2api`, the same name as the NAS-HPO-Bench-II API of v005 (card
§2.5), so it lives in its own Python environment and is reached through a process bridge, as JAHS in v005
(D-N7). The bridge server is `_nhb2plus_server.py` (standard library + the API only); with `bridge=False` the
same query code runs in-process, which is only possible inside the II-Plus environment (W-N9).

Leak guard (G1-T6): II-Plus is a target instance. Nothing in this module reads, prints or logs objective
values; the range check returns pass/fail only (W-N8, R3-N3). Importing this module loads no benchmark library
and opens no file (W-P3: the pair table imports it).
"""

from __future__ import annotations

import hashlib
import json
import math
import numbers
import os
import subprocess
import tempfile
from itertools import combinations
from pathlib import Path
from typing import Literal

from p3net.problem.genotype import CategoricalDomain, Genotype, SearchSpace
from p3net.problem.objectives import Objectives

# -- space (D-N1; PDF Tables 2-3, p. 5; card §2.1) -----------------------------------------------------

#: W-N10, card §2.6 / §6 p. 3: cellcode digit k = CELL_OPERATIONS[k], the order of NAS-HPO-Bench-II v005
#: (`experiments/search_spaces/nas_hpo_bench_ii_genotype.py:50`) and of the II-Plus paper (pp. 4-5).
CELL_OPERATIONS: tuple[str, ...] = ("nor_conv_3x3", "avg_pool_3x3", "skip_connect", "none")
N_EDGES = 6
# I2-04 (a): "edge_k" <-> `cellcode_k` (Q2-08); the v005 genotypes are unnamed index tuples.
EDGE_NAMES: tuple[str, ...] = tuple(f"edge_{k}" for k in range(N_EDGES))
#: D-N1: genotype coordinate order = card order (6 edges, LR, batch, WD, flip, optimizer, momentum); the
#: names "learning_rate", "batch_size" are NAS-HPO-Bench-II's (`nas_hpo_bench_ii_genotype.py:58`, W-N2),
#: "optimizer", "momentum" as interfaces §10 I-S12.
VARIABLES: tuple[str, ...] = EDGE_NAMES + (
    "learning_rate", "batch_size", "weight_decay", "random_flip", "optimizer", "momentum",
)
#: D-N1 (exact grid values of Tables 2-3, p. 5); edges = operation names (Q2-07). Genotype values are
#: indices 0..k-1 into these tuples (Q2-06).
DOMAINS: dict[str, tuple] = {
    **{e: CELL_OPERATIONS for e in EDGE_NAMES},
    "learning_rate": (0.003125, 0.00625, 0.0125, 0.025, 0.05, 0.1, 0.2, 0.4),
    "batch_size": (16, 32, 64, 128, 256, 512),
    "weight_decay": (1e-4, 5e-4, 1e-3, 5e-3),
    "random_flip": (0.25, 0.5, 0.75),
    "optimizer": ("SGD", "RMSprop", "Adam"),
    "momentum": (0.7, 0.8, 0.9),
}
#: D-N9, W-N2, G1-O12: the 28 pairs among the 8 NAS-HPO-Bench-II variables (6 edges, LR, batch).
NHB2_VARIABLES: tuple[str, ...] = EDGE_NAMES + ("learning_rate", "batch_size")
NHB2_SHARED_PAIRS: frozenset[tuple[str, str]] = frozenset(combinations(NHB2_VARIABLES, 2))
#: D-N5, R3-N6, I-S12: the momentum-optimizer pair, a definition edge (coordinate indices, i < j).
DEFINITION_PAIR: tuple[int, int] = tuple(sorted((VARIABLES.index("optimizer"), VARIABLES.index("momentum"))))

#: Feature names of the API key (card §2.3; `api.py:14-28`), per genotype variable.
_API_FEATURE = {"learning_rate": "initial_lr", "batch_size": "batch_size", "weight_decay": "weight_decay",
                "random_flip": "randomflip", "optimizer": "optimizer", "momentum": "momentum"}

# -- pinning (D-N7, W-N12) and HV bounds (D-N8, W-N11) --------------------------------------------------

#: Card §1: API commit read 2026-11-24.
API_COMMIT = "3aaec678b6c14ba9be8526be6d9a21171ad42c85"
#: D-N2, D-N3, D-N6: the query.
EPOCH = 12
MODE = "valid"

_REPO_ROOT = Path(__file__).resolve().parents[6]
#: W-N11, Q2-12: path relative to the repository root.
# I2-05 / D-N8a: made in the separate data step of 2026-11-27 (min / max of f2 from Zenodo 20721374 only;
# `g4/v006-g4-answers.md`, "Kroki z danymi"); the hash is the one recorded there.
HV_BOUNDS_FILE: str = "implementation/experiments/results/benchmark_tables/nhb2plus_hv_bounds.json"
HV_BOUNDS_SHA256: str = "fc71bd285d4a98a8bb6aeaad18c72bf06c01aee121017f83a5c881554ce7079a"

# -- environment and bridge (D-N7, I-N1, I-N2) ----------------------------------------------------------

#: D-N7: separate environment, laid out like v005's `vendor/jahsbench-env`.
# I2-09: accepted 2026-11-26.
IIPLUS_ENV_DIR = _REPO_ROOT / "implementation" / "experiments" / "vendor" / "nashpobench2plus-env"
_SERVER_SCRIPT = Path(__file__).resolve().with_name("_nhb2plus_server.py")


class BridgeError(RuntimeError):
    """W-N9: a failure of the process bridge is an exception, never a default value."""


def iiplus_python() -> str:
    """I-N1, D-N7: the Python interpreter of the II-Plus environment (the path, whether or not it exists)."""
    venv = IIPLUS_ENV_DIR / ".venv"
    exe = venv / "Scripts" / "python.exe" if os.name == "nt" else venv / "bin" / "python"
    return str(exe)


def _validate(g: Genotype) -> list:
    """W-N1, D-N1: every coordinate an integer index 0..k-1 of its domain; anything else -> ValueError, before
    any surrogate call (Q2-10). Returns the decoded values."""
    vals = tuple(g.values)
    if len(vals) != len(VARIABLES):
        raise ValueError(f"II-Plus genotype needs {len(VARIABLES)} coordinates, got {len(vals)}")
    out = []
    for name, v in zip(VARIABLES, vals):
        dom = DOMAINS[name]
        if isinstance(v, bool) or not isinstance(v, numbers.Integral) or not 0 <= int(v) < len(dom):
            raise ValueError(f"coordinate {name!r}: value outside the D-N1 grid (index 0..{len(dom) - 1})")
        out.append(dom[int(v)])
    return out


def _surrogate_key(g: Genotype) -> dict:
    """D-N4, D-N6, W-N5, W-N6, W-N10: the API key; `cellcode_k` = digit of edge k, momentum always the
    genotype's value (the API zeroes it for Adam itself, `api.py:406`)."""
    vals = _validate(g)
    key: dict = {f"cellcode_{k}": CELL_OPERATIONS.index(vals[k]) for k in range(N_EDGES)}
    for name, v in zip(VARIABLES[N_EDGES:], vals[N_EDGES:]):
        key[_API_FEATURE[name]] = v
    return key


_MOMENTUM = VARIABLES.index("momentum")
_OPTIMIZER = VARIABLES.index("optimizer")


def functional_key(g: Genotype) -> tuple:
    """D-N4, R2-D14, W-N5, I-L2 (§11.5, Q2-31 (A)): the genotype's index tuple with the momentum coordinate
    replaced by None when the optimizer is Adam (the API zeroes momentum for Adam, `api.py:406`); no other
    merging (structurally equivalent cells stay distinct). Out-of-grid value -> ValueError."""
    vals = _validate(g)
    key = list(int(v) for v in g.values)
    if vals[_OPTIMIZER] == "Adam":
        key[_MOMENTUM] = None
    return tuple(key)


class NHB2PlusSubstrate:
    """D-N1-D-N7; Substrate interface as v005 (`experiments/substrates/base.py`). The bridge starts in
    `__init__` (I-N2); with `bridge=False` the API is loaded in this process (II-Plus environment only)."""

    def __init__(self, *, bridge: bool = True):
        self._bridge = bool(bridge)
        self._process: subprocess.Popen | None = None
        self._stderr = None
        self._api = None
        self._manifest: dict | None = None
        if self._bridge:
            self._start_bridge()
        else:
            self._direct_api()

    # -- bridge -----------------------------------------------------------------------------------
    def _start_bridge(self) -> None:
        python = iiplus_python()
        if not Path(python).is_file():
            raise BridgeError("II-Plus environment not found (iiplus_python()); see card D-N7")
        self._stderr = tempfile.TemporaryFile(mode="w+", encoding="utf-8", errors="replace")
        try:
            self._process = subprocess.Popen(
                [python, "-I", str(_SERVER_SCRIPT)], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                stderr=self._stderr, text=True, bufsize=1,
            )
        except OSError as e:
            raise BridgeError("II-Plus bridge did not start") from e
        ready = self._read()
        if not ready.get("ready"):
            raise BridgeError("II-Plus bridge did not report ready")
        self._manifest = ready.get("manifest")

    def _read(self) -> dict:
        p = self._process
        for _ in range(100):  # lines that are not responses are skipped (as v005 JAHS)
            try:
                line = p.stdout.readline()
            except (OSError, ValueError) as e:
                raise BridgeError("II-Plus bridge: read failed") from e
            if not line:
                raise BridgeError("II-Plus bridge exited")
            line = line.strip()
            if line.startswith("{"):
                msg = json.loads(line)
                if "error" in msg:
                    raise BridgeError(f"II-Plus bridge: {msg['error']}")
                return msg
        raise BridgeError("II-Plus bridge printed too many lines that are not responses")

    def _request(self, msg: dict) -> dict:
        p = self._process
        if p is None or p.poll() is not None:
            raise BridgeError("II-Plus bridge is not running")
        try:
            p.stdin.write(json.dumps(msg) + "\n")
            p.stdin.flush()
        except (OSError, ValueError) as e:
            raise BridgeError("II-Plus bridge: write failed") from e
        return self._read()

    def bridge_pid(self) -> int | None:
        """I-N2: pid of the bridge process; None without a bridge."""
        return None if self._process is None else int(self._process.pid)

    def close(self) -> None:
        """I-N2: stop the bridge; safe to call twice or after the bridge died."""
        p, self._process = self._process, None
        if p is not None:
            for stream in (p.stdin, p.stdout):
                try:
                    stream.close()
                except OSError:
                    pass
            if p.poll() is None:
                p.terminate()
                try:
                    p.wait(timeout=20)
                except subprocess.TimeoutExpired:
                    p.kill()
                    p.wait(timeout=20)
        if self._stderr is not None:
            self._stderr.close()
            self._stderr = None

    # -- substrate ----------------------------------------------------------------------------------
    def space(self) -> SearchSpace:
        """D-N1, W-N1: 12 coordinates in VARIABLES order, domains = DOMAINS."""
        return SearchSpace(domains=tuple(CategoricalDomain(values=DOMAINS[n]) for n in VARIABLES))

    def surrogate_input(self, g: Genotype) -> dict:
        """D-N4, D-N6, W-N5, W-N6, W-N10: the key passed to `query_by_key` (features only, no query args)."""
        return _surrogate_key(g)

    def objectives(self, g: Genotype) -> Objectives:
        """D-N2 (after I2-11), D-N3, D-N6, W-N1, W-N3, W-N4, W-N9: f1 = 100 - valid_acc of the MLP at epoch 12
        (the API returns accuracy in %), f2 = XGBoost `total_time` at epoch 12. Out-of-grid value -> ValueError
        before the bridge."""
        key = _surrogate_key(g)
        if self._bridge:
            r = self._request({"op": "query", "key": key})
            acc, cost = float.fromhex(r["acc"]), float.fromhex(r["cost"])
        else:
            acc, cost = _direct_query(self._direct_api(), key)
        return (100.0 - acc, cost)

    def _direct_api(self):
        if self._api is None:
            from p3net.v006.benchmarks import _nhb2plus_server as server

            self._api, self._manifest = server.load_api()
        return self._api

    def manifest(self) -> dict:
        """D-N7, W-N12: {"api_commit", "model_sha256": {basename: sha256}} of the loaded API."""
        if self._bridge:
            m = self._manifest
        else:
            self._direct_api()
            m = self._manifest
        if m is None:
            raise BridgeError("II-Plus manifest unavailable")
        return {"api_commit": m["api_commit"], "model_sha256": dict(m["model_sha256"])}

    def f1_split(self) -> Literal["valid"]:
        """D-N2: f1 is read with `mode="valid"`."""
        return "valid"


def _direct_query(api, key: dict) -> tuple[float, float]:
    from p3net.v006.benchmarks import _nhb2plus_server as server

    return server.query(api, key)


def verify_pinning(manifest: dict, expected: dict) -> None:
    """D-N7, W-N12, Q2-13 (c): ValueError at another API commit, another model hash, a missing or an extra
    model file."""
    if str(manifest.get("api_commit")) != str(expected["api_commit"]):
        raise ValueError("II-Plus API commit differs from the pinned commit")
    got = {str(k): str(v).lower() for k, v in dict(manifest.get("model_sha256", {})).items()}
    want = {str(k): str(v).lower() for k, v in dict(expected["model_sha256"]).items()}
    if set(got) != set(want):
        raise ValueError(f"II-Plus model files differ from the pinned set: missing {sorted(set(want) - set(got))},"
                         f" extra {sorted(set(got) - set(want))}")
    bad = sorted(k for k in want if got[k] != want[k])
    if bad:
        raise ValueError(f"II-Plus model hash differs from the pinned hash: {bad}")


def check_objective_ranges(substrate, genotypes) -> bool:
    """W-N8 (R3-N3, Q2-11): True iff every f1 is in [0, 100] (W-N3) and every f2 > 0 (W-N4); NaN fails.
    Returns pass/fail only; no value is returned, printed or logged."""
    ok = True
    for g in genotypes:
        f1, f2 = substrate.objectives(g)
        ok = ok and (0.0 <= float(f1) <= 100.0) and (float(f2) > 0.0)
    return bool(ok)


def load_hv_bounds() -> dict:
    """D-N8, W-N11, I-N3: {"f1": (lo, hi), "f2": (lo, hi), "ref_point": (1.1, 1.1)} from `HV_BOUNDS_FILE`
    (relative to the repository root), read at call time; ValueError if its sha256 != `HV_BOUNDS_SHA256`."""
    path = Path(HV_BOUNDS_FILE)
    if not path.is_absolute():
        path = _REPO_ROOT / path
    data = path.read_bytes()
    if not HV_BOUNDS_SHA256 or hashlib.sha256(data).hexdigest() != HV_BOUNDS_SHA256.lower():
        raise ValueError("II-Plus HV bounds file does not match HV_BOUNDS_SHA256")
    raw = json.loads(data.decode("utf-8"))
    out = {k: tuple(float(v) for v in raw[k]) for k in ("f1", "f2", "ref_point")}
    if not all(math.isfinite(v) for t in out.values() for v in t):
        raise ValueError("II-Plus HV bounds are not finite")
    return out
