"""Abstracts for screening (domain-graph-lit-protocol.md, stage 2). Source: OpenAlex (top-3 hits), fallback arXiv.
Input: abstract_queries.csv (id, cls, q, query). Output: abstracts/raw/<id>.json, abstracts/abstracts.csv, log.json.
No API key, no user data. Stops cleanly on HTTP 429 (budget) and resumes skipping finished ids.
Decisions: author 2026-11-25 (scope: all M and S; source: script via API; screening: Claude + author's 20% sample).
Usage: python -I fetch_abstracts.py
"""
import csv, datetime, json, pathlib, re, time, urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

HERE = pathlib.Path(__file__).resolve().parent
OUT, RAW = HERE / "abstracts", HERE / "abstracts" / "raw"
UA, PAUSE = "lit-protocol-script/1.0", 1.5
OA = "https://api.openalex.org/works"
AX = "https://export.arxiv.org/api/query"
_KF = HERE / ".openalex_key"  # optional author's key (git-ignored); added 2026-11-25 after the free budget ran out
KEY = _KF.read_text(encoding="utf-8").strip() if _KF.exists() else ""


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8")


def inv2text(inv):
    if not inv:
        return ""
    pos = {p: w for w, ps in inv.items() for p in ps}
    return " ".join(pos[i] for i in sorted(pos))


def arxiv_id(w):
    for loc in w.get("locations") or []:
        m = re.search(r"arxiv\.org/(?:abs|pdf)/([\d.]+)", (loc.get("landing_page_url") or "") + " " + (loc.get("pdf_url") or ""))
        if m:
            return m.group(1)
    return ""


def arxiv_abstract(aid):
    root = ET.fromstring(get(AX + "?" + urllib.parse.urlencode({"id_list": aid})))
    s = root.find("{http://www.w3.org/2005/Atom}entry/{http://www.w3.org/2005/Atom}summary")
    return " ".join(s.text.split()) if s is not None and s.text else ""


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader(open(HERE / "abstract_queries.csv", encoding="utf-8")))
    log = []
    sel = "id,title,publication_year,authorships,doi,locations,abstract_inverted_index"
    for r in rows:
        f = RAW / f"{r['id']}.json"
        if f.exists():
            continue
        params = {"search": r["query"], "per-page": 3, "select": sel}
        if KEY:
            params["api_key"] = KEY
        url = OA + "?" + urllib.parse.urlencode(params)
        try:
            res = json.loads(get(url))["results"]
        except urllib.error.HTTPError as e:
            log.append({"id": r["id"], "error": e.code}); print("stop", r["id"], e.code); break
        hits = []
        for w in res:
            ab, src, aid = inv2text(w.get("abstract_inverted_index")), "openalex", arxiv_id(w)
            if not ab and aid:
                time.sleep(PAUSE); ab, src = arxiv_abstract(aid), "arxiv"
            hits.append({"title": w.get("title"), "year": w.get("publication_year"), "doi": w.get("doi"),
                         "arxiv": aid, "authors": [a["author"]["display_name"] for a in w.get("authorships", [])][:6],
                         "abstract": ab, "abstract_src": src if ab else ""})
        f.write_text(json.dumps({"query": r, "utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                                 "hits": hits}, ensure_ascii=False, indent=1), encoding="utf-8")
        log.append({"id": r["id"], "n_hits": len(hits)}); print(r["id"], len(hits), flush=True)
        time.sleep(PAUSE)
    with open(OUT / "abstracts.csv", "w", newline="", encoding="utf-8") as fo:
        w = csv.writer(fo); w.writerow(["id", "cls", "q", "query", "rank", "title", "year", "doi", "arxiv", "abstract_src", "abstract"])
        for f in sorted(RAW.glob("*.json")):
            d = json.loads(f.read_text(encoding="utf-8"))
            for k, h in enumerate(d["hits"], 1):
                q = d["query"]; w.writerow([q["id"], q["cls"], q["q"], q["query"], k, h["title"], h["year"], h["doi"], h["arxiv"], h["abstract_src"], h["abstract"]])
    (OUT / "log.json").write_text(json.dumps(log, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
