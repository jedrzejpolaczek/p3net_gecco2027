"""Literature column of the pair table (domain-graph-pairs.md §3) from full-text claims.
Rules: G2-D8 (R-1..R-5) + G2-D14 (majority over papers, conflict flag, tie -> no source; R-6 indirect translation
excluded from the state; analytic independence -> independent; LLM-only counted with flag + sensitivity without LLM).
Input: fulltext/batch_*.json (minus no-access ids), r6_overrides.json (manual R-6 review). Output: pairs_literature.csv,
pairs_literature.md, r6_candidates.txt (auto-flagged for review). Usage: python -I map_pairs.py [--candidates]
"""
import csv, collections, itertools, json, pathlib, re, sys

H = pathlib.Path(__file__).resolve().parent
NA = {"M55", "M78", "M81", "S018"}
CANON = [
    (r"^(initial )?learning rate$|^lr$|^init_lr$", "LR"), (r"batch", "BS"), (r"weight decay|^l2", "WD"), (r"momentum", "MOM"),
    (r"optimi[sz]er", "OPT"), (r"dropout", "DO"), (r"width|units|channels", "W"), (r"augment", "AUG"),
    (r"schedule", "SCHED"), (r"activation", "ACT"), (r"operation|cell", "OPS"),
]
SPACES = {  # protocol §2 / domain-graph-pairs.md §2 (canonical classes present in the space)
    "NB201": {"OPS"},
    "JAHS-Bench-201": {"OPS", "LR", "WD", "ACT", "AUG"},
    "FCNet": {"W", "ACT", "DO", "LR", "SCHED", "BS"},
    "NAS-HPO-Bench-II": {"OPS", "LR", "BS"},
    "NAS-HPO-Bench-II-Plus": {"OPS", "LR", "BS", "WD", "AUG", "OPT", "MOM"},
}
R6_AUTO = re.compile(r"batch[- ]size schedul|batch ramp|increasing (the )?batch|growth schedul|µP|μP|\bmuP\b|maximal update|parameteri[sz]ation|input noise|gaussian noise|weight decay schedul", re.I)


def canon(v):
    v = v.strip().lower()
    for rx, c in CANON:
        if re.search(rx, v):
            return "SCHED" if c == "LR" and "schedule" in v else c
    return None


def r_state(c):
    if c["state"] == "unclear":
        return None
    if c["state"] == "independent":
        return "independent"
    return "dependent_nonlinear" if c["type"] in ("measurement", "both") else "dependent"


def main():
    P = [p for k in range(10) for p in json.loads((H / "fulltext" / f"batch_{k}.json").read_text(encoding="utf-8"))]
    ov = json.loads((H / "r6_overrides.json").read_text(encoding="utf-8")) if (H / "r6_overrides.json").exists() else {}
    recs, cands = [], []
    for p in P:
        if p["id"] in NA or p["decision"] != "include":
            continue
        for j, c in enumerate(p["claims"]):
            if c.get("target_instance"):
                continue
            a, b = (canon(x) for x in c["pair"])
            if not a or not b or a == b:
                continue
            key = f"{p['id']}#{j}"
            auto = bool(R6_AUTO.search(c["statement"] + " " + c["quote"]))
            if auto:
                cands.append(f"{key} | {c['pair']} | {c['state']} | {c['statement'][:200]}")
            r6 = ov.get(key, auto)
            for obj in (["f1", "f2"] if c["objective"] == "both" else [c["objective"]]):
                recs.append(dict(paper=p["id"], key=key, pair=tuple(sorted((a, b))), obj=obj, st=r_state(c),
                                 llm=bool(c.get("only_transformers_llm")), r6=r6))
    if "--candidates" in sys.argv:
        (H / "r6_candidates.txt").write_text("\n".join(cands), encoding="utf-8"); print(len(cands)); return

    def aggregate(rs):
        per = collections.defaultdict(collections.Counter)
        for r in rs:
            if r["st"] and not r["r6"]:
                per[r["paper"]]["indep" if r["st"] == "independent" else ("nl" if r["st"] == "dependent_nonlinear" else "dep")] += 1
        votes = collections.Counter()
        for pid, c in per.items():
            dep = c["nl"] + c["dep"]
            if dep == c["indep"]:
                continue  # within-paper tie -> paper abstains (author decision 2026-11-26, Q2-18 (b); G2-D5)
            votes["indep" if c["indep"] > dep else ("dep_nl" if c["nl"] >= c["dep"] else "dep")] += 1
        nd, ni = votes["dep_nl"] + votes["dep"], votes["indep"]
        if nd == 0 and ni == 0:
            return "brak źródła", 0, 0, per
        if nd == ni:
            return "brak źródła (remis)", nd, ni, per
        if nd > ni:
            return ("zależna (nieliniowo)" if votes["dep_nl"] >= votes["dep"] else "zależna"), nd, ni, per
        return "niezależna", nd, ni, per

    rows = []
    for sp, vs in SPACES.items():
        for a, b in itertools.combinations(sorted(vs | ({"OPS"} if "OPS" in vs else set())), 2):
            for obj in ("f1", "f2"):
                rs = [r for r in recs if r["pair"] == (a, b) and r["obj"] == obj]
                st, nd, ni, per = aggregate(rs)
                st_nollm, *_ = aggregate([r for r in rs if not r["llm"]])
                papers = sorted({r["paper"] for r in rs if not r["r6"] and r["st"]})
                r6p = sorted({r["paper"] for r in rs if r["r6"]})
                llm = len({r["paper"] for r in rs if r["llm"] and not r["r6"] and r["st"]})
                flag = f"źródła sprzeczne ({min(nd, ni)} z {nd + ni})" if nd and ni else ""
                rows.append([sp, f"{a}×{b}", obj, st, nd, ni, flag, llm, st_nollm, " ".join(papers), " ".join(r6p)])
    hdr = ["przestrzeń", "para (klasy)", "cel", "stan literatury", "prace zależna", "prace niezależna", "flaga",
           "w tym tylko LLM", "stan bez LLM", "prace", "R-6 (tylko kontekst)"]
    with open(H / "pairs_literature.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(hdr); w.writerows(rows)
    md = ["| " + " | ".join(hdr[:9]) + " |", "|" + "---|" * 9]
    md += ["| " + " | ".join(str(x) for x in r[:9]) + " |" for r in rows if r[3] != "brak źródła"]
    (H / "pairs_literature.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(len(rows), collections.Counter(r[3] for r in rows))


if __name__ == "__main__":
    main()
