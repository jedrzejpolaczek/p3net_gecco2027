"""BibTeX for the included papers (full-text screening, 2026-11-26) -> refs_v006_lit.bib + bib_keys.json.
DOI from OpenAlex (author's key; title search) or arXiv id from fetch_pdfs_log.csv (DOI 10.48550/arXiv.<id>);
BibTeX via doi.org content negotiation (Crossref/DataCite). Keys: <firstauthor><year><firsttitleword>, made unique;
papers whose DOI or normalised title already exists in refs.bib are reported and skipped. Entry gets a
`note = {v006 lit review <ID>}` field. Usage: python -I make_bib.py
"""
import csv, json, pathlib, re, time, unicodedata, urllib.parse, urllib.request

H = pathlib.Path(__file__).resolve().parent
ROOT = H.parents[4]
KEY = (H / ".openalex_key").read_text(encoding="utf-8").strip()
UA = "lit-protocol-script/1.0"
NA = {"M55", "M78", "M81", "S018"}


def http(url, accept=None):
    h = {"User-Agent": UA}
    if accept:
        h["Accept"] = accept
    with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=60) as r:
        return r.read().decode("utf-8")


def norm(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def ascii_(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()


def main():
    P = [p for k in range(10) for p in json.loads((H / "fulltext" / f"batch_{k}.json").read_text(encoding="utf-8"))]
    inc = sorted((p for p in P if p["decision"] == "include" and p["id"] not in NA), key=lambda p: p["id"])
    arx = {}
    for r in csv.DictReader(open(H / "fetch_pdfs_log.csv", encoding="utf-8")):
        m = re.search(r"arxiv\.org/pdf/([\d.]+)", r["url"])
        if m:
            arx[r["id"]] = m.group(1)
    bib = (ROOT / "refs.bib").read_text(encoding="utf-8")
    have_doi = {d.lower() for d in re.findall(r"doi\s*=\s*[{\"]([^}\"]+)", bib, re.I)}
    have_title = {norm(t) for t in re.findall(r"\btitle\s*=\s*[{\"](.+?)[}\"],?\s*\n", bib, re.I)}
    have_keys = set(re.findall(r"^@\w+\{([^,]+),", bib, re.M))
    out, keys, report = [], {}, []
    for p in inc:
        title = p["title"].split("[")[0].strip()
        doi = None
        try:
            r = json.loads(http("https://api.openalex.org/works?" + urllib.parse.urlencode(
                {"filter": "title.search:" + re.sub(r"[,:|]", " ", title)[:200], "per-page": 1, "select": "doi,title", "api_key": KEY})))["results"]
            if r and r[0].get("doi") and norm(r[0]["title"])[:40] == norm(title)[:40]:
                doi = r[0]["doi"].replace("https://doi.org/", "")
        except Exception:
            pass
        if not doi and p["id"] in arx:
            doi = f"10.48550/arXiv.{arx[p['id']]}"
        if not doi:
            report.append((p["id"], "no DOI", title)); continue
        if doi.lower() in have_doi or norm(title) in have_title:
            report.append((p["id"], "already in refs.bib", title)); continue
        try:
            b = http("https://doi.org/" + urllib.parse.quote(doi), accept="application/x-bibtex").strip()
        except Exception as e:
            report.append((p["id"], f"bibtex fetch failed ({doi})", title)); continue
        au = re.search(r"author\s*=\s*\{([^}]*)", b)
        first = au.group(1).split(" and ")[0].split(",")[0].split() if au else []
        last = ascii_(first[-1]).lower() if first else "anon"
        yr = (re.search(r"year\s*=\s*\{?(\d{4})", b) or re.search(r"(\d{4})", doi) or [None, "nd"])[1]
        w = next((x for x in re.findall(r"[a-z]+", ascii_(title).lower()) if x not in {"a", "an", "the", "on", "of", "to", "in", "for"}), "x")
        k = re.sub(r"[^a-z0-9]", "", f"{last}{yr}{w}")
        base, n = k, 1
        while k in have_keys or k in keys.values():
            n += 1; k = f"{base}{chr(96 + n)}"
        b = re.sub(r"^@(\w+)\{[^,]*,", lambda m: f"@{m.group(1).lower()}{{{k},", b, count=1)
        b = b.rstrip().rstrip("}").rstrip().rstrip(",") + f",\n  note = {{v006 lit review {p['id']}}}\n}}"
        out.append(b); keys[p["id"]] = k
        time.sleep(0.5)
    (H / "refs_v006_lit.bib").write_text("\n\n".join(out) + "\n", encoding="utf-8")
    (H / "bib_keys.json").write_text(json.dumps({"keys": keys, "skipped": report}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("entries", len(out), "skipped", len(report))
    for r in report:
        print(*r, sep=" | ")


if __name__ == "__main__":
    main()
