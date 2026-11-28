"""Full texts for the 125 PT papers (screening_abstracts.md, state after control 2026-11-25).
For each PT id: OpenAlex (author's key) by DOI or title -> best open-access PDF url / arXiv id; download only if the
response starts with %PDF. Saves to notes/articles/HPO/hyperparameter interactions/v006-fulltext/<ID> <title>.pdf.
Writes fetch_pdfs_log.csv (id, title, source, url, status). Missing ones -> list for the author.
Downloaded files are data only (never executed). Usage: python -I fetch_pdfs.py
"""
import csv, json, pathlib, re, time, urllib.error, urllib.parse, urllib.request
import importlib.util

H = pathlib.Path(__file__).resolve().parent
OUT = H.parents[3] / "articles" / "HPO" / "hyperparameter interactions" / "v006-fulltext"
KEY = (H / ".openalex_key").read_text(encoding="utf-8").strip()
UA, PAUSE = "lit-protocol-script/1.0", 1.5

# reuse decision sets and pick() from control_sample.py (definitions only, no sampling)
src = (H / "control_sample.py").read_text(encoding="utf-8").split("rows = list(")[0]
cs = {"__file__": str(H / "control_sample.py")}
exec(compile(src, "control_sample_defs", "exec"), cs)

S_PT = cs["S_PT"] | {"S056"}  # control 2026-11-25: S056 W -> PT
R4_TITLES = {
    "M55": "On fast hyperparameter transfer across width and training horizon",
    "M57": "A thorough reproduction and evaluation of muP",
    "M59": "Scaling with Collapse: Efficient and Predictable Training of LLM Families",
    "M72": "Hafif evrişimli sinir ağlarında hiperparametre etkileşimlerinin ampirik analizi",
    "S016": "Achieving small-batch accuracy with large-batch scalability via Hessian-aware learning rate adjustment",
    "S054": "Spherical perspective on learning with normalization layers",
    "S153": "Systematic investigation of hyperparameters on performance of deep neural networks",
    "S158": "Hyperparameter Landscape Geometry",
}


def get(url, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=90) as r:
        return r.read() if binary else r.read().decode("utf-8")


def oa_lookup(title, doi):
    sel = "title,doi,best_oa_location,locations,open_access"
    flt = f"doi:{doi}" if doi else "title.search:" + re.sub(r"[,:]", " ", title)
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode({"filter": flt, "per-page": 1, "select": sel, "api_key": KEY})
    res = json.loads(get(url))["results"]
    return res[0] if res else None


def candidates(w, arxiv):
    urls = []
    if arxiv:
        urls.append(("arxiv", f"https://arxiv.org/pdf/{arxiv}"))
    if w:
        b = w.get("best_oa_location") or {}
        if b.get("pdf_url"):
            urls.append(("openalex_best", b["pdf_url"]))
        for loc in w.get("locations") or []:
            u = loc.get("pdf_url")
            if u and u not in [x[1] for x in urls]:
                urls.append(("openalex_loc", u))
            m = re.search(r"arxiv\.org/(?:abs|pdf)/([\d.]+)", (loc.get("landing_page_url") or "") + " " + (u or ""))
            if m and not arxiv:
                urls.insert(0, ("arxiv", f"https://arxiv.org/pdf/{m.group(1)}")); arxiv = m.group(1)
    return urls


def safe(s):
    return re.sub(r'[\\/:*?"<>|]', " ", s)[:120].strip()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader(open(H / "abstract_queries.csv", encoding="utf-8")))
    log = []
    for r in rows:
        i = r["id"]
        pt = (i not in cs["M_W"]) if i.startswith("M") else (i in S_PT)
        if not pt:
            continue
        if i in R4_TITLES:
            title, doi, arxiv = R4_TITLES[i], None, ""
        else:
            h = cs["pick"](i)
            title, doi, arxiv = h["title"], (h.get("doi") or "").replace("https://doi.org/", "") or None, h.get("arxiv", "")
        try:
            w = oa_lookup(title, doi)
        except urllib.error.HTTPError as e:
            w = None
        status, source, used = "missing", "", ""
        for source, u in candidates(w, arxiv):
            try:
                data = get(u, binary=True)
                if data[:4] == b"%PDF":
                    (OUT / f"{i} {safe(title)}.pdf").write_bytes(data)
                    status, used = "ok", u
                    break
            except Exception:
                pass
            time.sleep(PAUSE)
        log.append([i, title, source if status == "ok" else "", used, status])
        print(i, status, flush=True)
        time.sleep(PAUSE)
    with open(H / "fetch_pdfs_log.csv", "w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f); wr.writerow(["id", "title", "source", "url", "status"]); wr.writerows(log)


if __name__ == "__main__":
    main()
