"""Second round for unresolved (N) candidates with a known title or arXiv id (decision: author 2026-11-25).
Source: arXiv API only (id_list or exact-title search ti:"..."). Pause 3 s (arXiv guideline). No user data.
Output: abstracts/raw_r2/<id>.json (query + up to 3 hits with title, year, arXiv id, abstract), abstracts/log_r2.json.
IDs taken from DBLP screenshots (2026-11-25); titles from OpenAlex hits or DBLP. Remaining N -> author (Scholar).
Usage: python -I fetch_abstracts_r2.py
"""
import datetime, json, pathlib, time, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "abstracts" / "raw_r2"
AX, UA, PAUSE = "https://export.arxiv.org/api/query", "lit-protocol-script/1.0", 3.0
NS = {"a": "http://www.w3.org/2005/Atom"}

BY_ID = {
    "M05": "1708.03888", "M20": "2510.14717", "M84": "2403.05532",
    "S015": "2508.05302", "S021": "2508.03105", "S023": "2508.05297", "S055": "2508.01483", "S097": "2503.12811",
}
BY_TITLE = {
    "M06": "On the Computational Inefficiency of Large Batch Sizes for Stochastic Gradient Descent",
    "M10": "Three Factors Influencing Minima in SGD",
    "M57": "A thorough reproduction and evaluation of muP",
    "S016": "Achieving small-batch accuracy with large-batch scalability via Hessian-aware learning rate adjustment",
    "S119": "HPExplorer: XAI Method to Explore the Relationship Between Hyperparameters and Model Performance",
    "S125": "Energy-Based Hyperparameter Optimization for Joint-Embedding Predictive Architectures",
    "S126": "AutoEJS: Efficient and Effective Joint Hyperparameter and Architecture Search",
    "S127": "Population-based evolutionary search for joint hyperparameter and architecture optimization in brain-computer interface",
    "S128": "AutoCTS++: zero-shot joint neural architecture and hyperparameter search for correlated time series forecasting",
    "S131": "ST-NAS: Efficient Optimization of Joint Neural Architecture and Hyperparameter",
    "S165": "From Importance Shifts to Landscape Topology: Characterizing and Exploiting Hyperparameter Spaces in Parallel Reinforcement Learning",
}


def query(params):
    req = urllib.request.Request(AX + "?" + urllib.parse.urlencode(params), headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        root = ET.fromstring(r.read().decode("utf-8"))
    hits = []
    for e in root.findall("a:entry", NS)[:3]:
        g = lambda t: " ".join((e.findtext(f"a:{t}", "", NS) or "").split())
        hits.append({"title": g("title"), "year": g("published")[:4], "arxiv": g("id").rsplit("/", 1)[-1],
                     "abstract": g("summary")})
    return hits


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    log = []
    jobs = [(k, {"id_list": v}) for k, v in BY_ID.items()]
    jobs += [(k, {"search_query": f'ti:"{v}"', "max_results": 3}) for k, v in BY_TITLE.items()]
    for k, p in jobs:
        hits = query(p)
        (OUT / f"{k}.json").write_text(json.dumps({"id": k, "params": p, "hits": hits,
                                                   "utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")},
                                                  ensure_ascii=False, indent=1), encoding="utf-8")
        log.append({"id": k, "n_hits": len(hits)}); print(k, len(hits), flush=True)
        time.sleep(PAUSE)
    (HERE / "abstracts" / "log_r2.json").write_text(json.dumps(log, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
