"""Check every agent quote against the PDF text (exact substring after whitespace normalisation).
For each claim (and exclude_quote): found on the stated page / found on another page / not found.
Input: batches.json, batch_*.json. Output: verify_report.json + summary on stdout.
Usage: python -I verify_quotes.py
"""
import json, pathlib, re, subprocess

H = pathlib.Path(__file__).resolve().parent


def norm(s):
    s = s.replace("­", "").replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff")
    s = re.sub(r"-\s*\n\s*", "", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def pages(pdf):
    import shutil, tempfile
    tmp = pathlib.Path(tempfile.gettempdir()) / "vq_tmp.pdf"  # ASCII path: pdftotext fails on non-ASCII names (M72)
    shutil.copy2(pdf, tmp)
    txt = subprocess.run(["pdftotext", "-enc", "UTF-8", "-q", str(tmp), "-"], capture_output=True).stdout.decode("utf-8", "replace")
    return [norm(p) for p in txt.split("\f")]


def main():
    pdfs = {it["id"]: it["pdf"] for b in json.loads((H / "batches.json").read_text(encoding="utf-8")) for it in b}
    rep, stats = [], {"on_page": 0, "other_page": 0, "not_found": 0, "papers": 0, "missing_batches": []}
    cache = {}
    for k in range(10):
        f = H / f"batch_{k}.json"
        if not f.exists():
            stats["missing_batches"].append(k); continue
        for p in json.loads(f.read_text(encoding="utf-8")):
            stats["papers"] += 1
            pid = p["id"]
            pg = cache.setdefault(pid, pages(pdfs[pid]))
            qs = [(c.get("page"), c.get("quote", "")) for c in p.get("claims", [])]
            if p.get("exclude_quote"):
                qs.append((p.get("exclude_page"), p["exclude_quote"]))
            for page, q in qs:
                nq = norm(q)
                hits = [i + 1 for i, t in enumerate(pg) if nq and nq in t]
                status = "on_page" if page in hits else ("other_page" if hits else "not_found")
                stats[status] += 1
                rep.append({"id": pid, "page": page, "found_on": hits, "status": status, "quote": q[:200]})
    (H / "verify_report.json").write_text(json.dumps({"stats": stats, "items": rep}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(stats))


if __name__ == "__main__":
    main()
