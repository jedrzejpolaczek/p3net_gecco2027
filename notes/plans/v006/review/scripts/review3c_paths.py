"""Review 3C (leak / order): which base-strengths file a run would open, by code path only.

No benchmark data is read. Checks:
1. selection fold (T, S): sources the fold needs (selection_config) vs sources of the file that
   run_single_v006 would open for the run instance S (base_strengths_path(S) = main base of S).
2. oracle-KG vs KG: same file path for the same instance?
3. load_base_strengths guard: does a main base of S (target = S) pass when the run is a selection run of fold T?
4. calibration_plan: entries per target (ambiguity of c_from for NHB / II-Plus).
Run: implementation/experiments/.venv/Scripts/python -I notes/plans/v006/review/scripts/review3c_paths.py
"""
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "implementation" / "lib" / "src"))
sys.path.insert(0, str(ROOT / "implementation" / "experiments"))

from p3net.v006.arms import base_sources, selection_config  # noqa: E402
from p3net.v006.graph import calibration_plan, load_base_strengths, save_base_strengths  # noqa: E402
from scripts.run_experiment_v006 import base_strengths_path  # noqa: E402

FOLDS = [("JAHS-Bench-201/cifar10", "JAHS-Bench-201/colorectal"),
         ("FCNet/protein", "FCNet/slice"),
         ("NB201/cifar10-valid", "NB201/cifar100")]

print("1-3. selection folds")
for t, s in FOLDS:
    cfg = selection_config((t, s), 10, "q_star")
    try:
        main_of_s = base_sources(s)
    except ValueError as e:
        main_of_s = f"(no main base: {e})"
    print(f"  fold T={t}, S={s}")
    print(f"    fold needs sources      : {cfg['sources']}")
    print(f"    run_single_v006 opens   : {base_strengths_path(s).name} -> sources of main base of S = {main_of_s}")
    if isinstance(main_of_s, tuple):
        print(f"    fold target T in file?  : {t in main_of_s}")
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.json"
            dummy = {0: {(0, 1): 0.5}, 1: {(0, 1): 0.0}}
            save_base_strengths(dummy, p, target=s, sources=list(main_of_s), q_star=10, q_r_star=10)
            try:
                load_base_strengths(p, target=s)
                print("    load_base_strengths(target=S) on main base of S: ACCEPTED (guard does not know T)")
            except ValueError as e:
                print(f"    load_base_strengths refused: {e}")

print("2. oracle-KG vs KG file path (same instance)")
inst = "FCNet/protein"
print(f"  KG        -> {base_strengths_path(inst)}")
print(f"  oracle-KG -> {base_strengths_path(inst)} (same function, no arm argument)")
with tempfile.TemporaryDirectory() as d:
    p = Path(d) / "o.json"
    try:
        save_base_strengths({0: {}, 1: {}}, p, target=inst, sources=[inst], q_star=10, q_r_star=10)
        print("  oracle base (source = target) saved")
    except ValueError as e:
        print(f"  oracle base (source = target) refused by save_base_strengths: {e}")

print("4. calibration_plan")
print(json.dumps(calibration_plan(), indent=1, default=str))
