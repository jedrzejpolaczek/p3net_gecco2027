"""Bridge server and query code of the NAS-HPO-Bench-II-Plus adapter (card `nashpobench2plus.md` D-N6, D-N7;
interfaces §5). Runs inside the II-Plus environment, either as a script (`python -I _nhb2plus_server.py`,
the bridge of `nhb2plus.NHB2PlusSubstrate`) or imported by the substrate with `bridge=False` (W-N9: both paths
use the same `load_api` and `query`). Standard library + `nashpobench2api` only; no p3net import.

Protocol: one JSON object per line. After loading: {"ready": true, "manifest": {...}}. Request
{"op": "query", "key": {...}} -> {"acc": hex, "cost": hex} (float.hex, bit-exact); errors -> {"error": "..."}.
Objective values travel only through the pipe; nothing is written to files or stderr (G1-T6).
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

#: D-N6: inference without the latency table, on CPU (U-4 (3)).
API_KWARGS = {"need_inference_time": False, "inference_device": "cpu"}
#: D-N2, D-N3, D-N6.
QUERY_KWARGS = {"epoch": 12, "mode": "valid", "enable_log": False}
#: W-N12, I2-10: model files read by `API._load_models` (`api.py:276-343`, read 2026-11-27): per epoch the MLP
#: config, the XGBoost config, the MLP weights of each target present in the MLP config, the XGBoost model.
#: The latency table `onnx_combined_data.parquet` is not read with `need_inference_time=False` (`api.py:120-121`).
EPOCHS = (12, 200)
TARGETS = ("valid_acc", "test_acc")


def model_files(api) -> list[Path]:
    """I2-10: the files `API._load_models` read, in its order, from `api.model_dir`."""
    d = Path(api.model_dir)
    out = []
    for e in EPOCHS:
        out += [d / f"mlp_config_epoch{e}.json", d / f"xgboost_total_time_epoch{e}_config.json"]
        out += [d / f"mlp_ranking_epoch{e}_{t}_weights.pt" for t in TARGETS if t in api.model_configs[e]]
        out.append(d / f"xgboost_total_time_epoch{e}.json")
    return out


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def _api_commit() -> str | None:
    """D-N7: commit of the installed API from its PEP 610 `direct_url.json` (None if not installed from VCS)."""
    from importlib import metadata

    for dist in metadata.packages_distributions().get("nashpobench2api", []):
        text = metadata.distribution(dist).read_text("direct_url.json")
        if text:
            return json.loads(text).get("vcs_info", {}).get("commit_id")
    return None


def load_api():
    """D-N6, D-N7, W-N12 (Q2-13 (b), Q2-27 (B), I2-10): construct the API (it loads its models in `__init__`,
    `api.py:118`) and hash the files it read (basename -> sha256). Returns (api, manifest)."""
    from nashpobench2api import API

    api = API(**API_KWARGS)
    manifest = {"api_commit": _api_commit(), "model_sha256": {p.name: _sha256(p) for p in model_files(api)}}
    return api, manifest


def query(api, key: dict) -> tuple[float, float]:
    """D-N2, D-N3, D-N6: (valid_acc of the MLP, XGBoost total_time), both at epoch 12."""
    acc, cost = api.query_by_key(**QUERY_KWARGS, **key)
    return float(acc), float(cost)


def _send(msg: dict) -> None:
    sys.stdout.write(json.dumps(msg) + "\n")
    sys.stdout.flush()


def main() -> None:
    real_stdout = sys.stdout
    sys.stdout = sys.stderr  # library prints go to stderr, not into the protocol
    try:
        api, manifest = load_api()
    except Exception as e:  # noqa: BLE001 - reported to the client as a bridge error
        sys.stdout = real_stdout
        _send({"error": f"load failed: {type(e).__name__}"})
        return
    sys.stdout = real_stdout
    _send({"ready": True, "manifest": manifest})
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
            if msg.get("op") != "query":
                raise ValueError("unknown op")
            sys.stdout = sys.stderr
            try:
                acc, cost = query(api, msg["key"])
            finally:
                sys.stdout = real_stdout
            _send({"acc": acc.hex(), "cost": cost.hex()})
        except Exception as e:  # noqa: BLE001
            _send({"error": f"query failed: {type(e).__name__}"})


if __name__ == "__main__":
    main()
