"""Snowballing one level (protocol §3), targeted at gaps after full-text screening (2026-11-26):
P1 (cell operations), activation function, f2 (cost/energy/time).
For each included paper (fulltext/batch_*.json, decision include, minus no-access ids): OpenAlex lookup by title ->
backward = referenced_works (all), forward = works citing it (top 50 by citation count). Candidate titles kept only if
they match a gap filter and are not already in the candidate list. Output: snowball/raw/<id>.json, snowball/candidates.csv.
Deviation from protocol §3 (to report): gap-keyword filter on snowball titles instead of screening all references.
Usage: python -I snowball.py
"""
import csv, json, pathlib, re, time, urllib.error, urllib.parse, urllib.request

H = pathlib.Path(__file__).resolve().parent
OUT = H / "snowball"; RAW = OUT / "raw"
KEY = (H / ".openalex_key").read_text(encoding="utf-8").strip()
UA, PAUSE, OA = "lit-protocol-script/1.0", 0.6, "https://api.openalex.org/works"
NA = {"M55", "M78", "M81", "S018"}
GAPS = {
    "P1": re.compile(r"(cell|operation|operator|neural architecture search|\bnas\b|search space).*(interaction|epista|landscape|importance|dependenc|correlat|structure)"
                     r"|(interaction|epista|landscape|importance|dependenc).*(cell|operation|neural architecture search|\bnas\b)", re.I),
    "activation": re.compile(r"activation (function|choice)", re.I),
    "f2": re.compile(r"(energy|training time|runtime|training cost|carbon|latency|power consumption|compute cost).*(hyperparameter|batch size|learning rate|architecture)"
                     r"|(hyperparameter|batch size|learning rate|architecture).*(energy|training time|runtime|training cost|carbon|latency|power consumption)", re.I),
}


def get(params):
    params = dict(params, api_key=KEY)
    req = urllib.request.Request(OA + "?" + urllib.parse.urlencode(params), headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.loads(r.read().decode("utf-8"))


def norm(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    P = [p for k in range(10) for p in json.loads((H / "fulltext" / f"batch_{k}.json").read_text(encoding="utf-8"))]
    inc = [p for p in P if p["decision"] == "include" and p["id"] not in NA]
    known = {norm(r["query"]) for r in csv.DictReader(open(H / "abstract_queries.csv", encoding="utf-8"))}
    known |= {norm(p["title"]) for p in P}
    rows, seen = [], set()
    for p in inc:
        f = RAW / f"{p['id']}.json"
        if f.exists():
            d = json.loads(f.read_text(encoding="utf-8"))
        else:
            t = re.sub(r"[,:|]", " ", p["title"].split("[")[0])[:200]
            try:
                w = get({"filter": f"title.search:{t}", "per-page": 1, "select": "id,title,referenced_works"})["results"]
            except urllib.error.HTTPError:
                w = []
            d = {"id": p["id"], "title": p["title"], "oa": None, "back": [], "fwd": []}
            if w:
                d["oa"] = w[0]["id"].rsplit("/", 1)[-1]
                refs = [x.rsplit("/", 1)[-1] for x in w[0].get("referenced_works") or []]
                for i in range(0, len(refs), 50):
                    r = get({"filter": "openalex:" + "|".join(refs[i:i + 50]), "per-page": 50, "select": "id,title,publication_year"})
                    d["back"] += [{"id": x["id"].rsplit("/", 1)[-1], "title": x["title"], "year": x["publication_year"]} for x in r["results"]]
                    time.sleep(PAUSE)
                r = get({"filter": f"cites:{d['oa']}", "sort": "cited_by_count:desc", "per-page": 50, "select": "id,title,publication_year"})
                d["fwd"] = [{"id": x["id"].rsplit("/", 1)[-1], "title": x["title"], "year": x["publication_year"]} for x in r["results"]]
            f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
            time.sleep(PAUSE)
        for direction in ("back", "fwd"):
            for x in d[direction]:
                tt = x.get("title") or ""
                gaps = [g for g, rx in GAPS.items() if rx.search(tt)]
                if not gaps or norm(tt) in known:
                    continue
                key = (x["id"])
                if key in seen:
                    continue
                seen.add(key)
                rows.append([x["id"], tt, x.get("year"), "|".join(gaps), direction, p["id"]])
        print(p["id"], "oa" if d["oa"] else "no-oa", len(d["back"]), len(d["fwd"]), flush=True)
    with open(OUT / "candidates.csv", "w", newline="", encoding="utf-8") as fo:
        w = csv.writer(fo); w.writerow(["oa_id", "title", "year", "gaps", "direction", "seed"]); w.writerows(rows)
    print("candidates", len(rows))


if __name__ == "__main__":
    main()
