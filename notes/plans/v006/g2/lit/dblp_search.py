"""DBLP search, domain-graph-lit-protocol.md §3 (DBLP column, Q1-Q12).
DBLP searches titles only; protocol: all hits. Raw JSON per query + CSV + log (UTC date, query, total, fetched).
Decision: v006-g2-decisions.md G2-D6, change 2026-11-25.
Known issue (checked 2026-11-25): the API answers with an Anubis anti-bot HTML page (HTTP 202) instead of JSON,
so this script does not work as is; it is kept as the agreed specification.
Usage: python -I dblp_search.py
"""
import csv, datetime, json, pathlib, time, urllib.parse, urllib.request

Q = {
    "Q1": "hyperparameter interaction",
    "Q2": "fanova hyperparameter importance",
    "Q3": "learning rate batch size",
    "Q4": "weight decay learning rate",
    "Q5": "momentum learning rate tuning",
    "Q6": "augmentation regularization weight decay",
    "Q7": "joint architecture hyperparameter",
    "Q8": "NAS cell operations interaction",
    "Q9": "width hyperparameter transfer",
    "Q10": "learning rate schedule",
    "Q11": "training cost hyperparameters",
    "Q12": "hyperparameter landscape",
}
API = "https://dblp.org/search/publ/api"
UA = "lit-protocol-script/1.0"
OUT = pathlib.Path(__file__).resolve().parent / "dblp"
PAGE, PAUSE = 1000, 2.0


def fetch(q, first):
    url = API + "?" + urllib.parse.urlencode({"q": q, "format": "json", "h": PAGE, "f": first})
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def as_list(x):
    return x if isinstance(x, list) else ([] if x is None else [x])


def main():
    OUT.mkdir(exist_ok=True)
    rows, log = [], []
    for qid, q in Q.items():
        stamp = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
        hits, first, total = [], 0, 0
        while True:
            res = fetch(q, first)["result"]["hits"]
            total = int(res["@total"])
            batch = as_list(res.get("hit"))
            hits += batch
            first += len(batch)
            if not batch or first >= total:
                break
            time.sleep(PAUSE)
        (OUT / f"{qid}.json").write_text(json.dumps(hits, ensure_ascii=False, indent=1), encoding="utf-8")
        for i, h in enumerate(hits, 1):
            info = h.get("info", {})
            authors = as_list(info.get("authors", {}).get("author"))
            rows.append([qid, i, info.get("title", ""),
                         "; ".join(a.get("text", "") if isinstance(a, dict) else str(a) for a in authors),
                         info.get("year", ""), "; ".join(map(str, as_list(info.get("venue")))),
                         info.get("doi", ""), "; ".join(map(str, as_list(info.get("ee")))), info.get("type", "")])
        log.append({"qid": qid, "query": q, "utc": stamp, "total": total, "fetched": len(hits)})
        print(qid, total, len(hits), flush=True)
        time.sleep(PAUSE)
    with open(OUT / "dblp_hits.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["qid", "rank", "title", "authors", "year", "venue", "doi", "ee", "type"])
        w.writerows(rows)
    (OUT / "dblp_log.json").write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
