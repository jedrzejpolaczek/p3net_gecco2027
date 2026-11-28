"""Third round for the 74 unresolved (N) candidates (decision: author 2026-11-25).
OpenAlex with the author's key: either exact title (filter title.search) or author surname + year (filter
raw_author_name.search + publication_year) plus keywords (search). Top-3 hits saved; Claude checks the match.
Surnames/years from domain-graph-lit-candidates.md (Scholar/DBLP snippets); keywords from the pair class.
Output: abstracts/raw_r3/<id>.json, abstracts/log_r3.json. ~$0.001 per request (OpenAlex meta, 2026-11-25).
Usage: python -I fetch_abstracts_r3.py
"""
import datetime, json, pathlib, time, urllib.error, urllib.parse, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "abstracts" / "raw_r3"
OA, UA, PAUSE = "https://api.openalex.org/works", "lit-protocol-script/1.0", 1.0
KEY = (HERE / ".openalex_key").read_text(encoding="utf-8").strip()
SEL = "id,title,publication_year,authorships,doi,abstract_inverted_index"

# id: ("t", title) or ("a", surname, year or None, keywords)
J = {
    "M13": ("a", "Marek", 2026, "Adam batch size learning rate square root"),
    "M18": ("t", "The general inefficiency of batch training for gradient descent learning"),
    "M36": ("a", "Min", 2026, "learning rate weight decay batch size"),
    "M40": ("a", "Hernández-García", 2020, "data augmentation regularization deep learning"),
    "M49": ("a", "Wang", 2026, "momentum large batch training"),
    "M55": ("t", "On fast hyperparameter transfer across width and training horizon"),
    "M57": ("t", "A thorough reproduction and evaluation of muP"),
    "M59": ("a", "Bergsma", 2026, "scaling collapse"),
    "M71": ("a", "Tindall", 2026, "hyperparameter interaction local effect"),
    "M72": ("a", "Eldem", None, "hiperparametre evrişimli sinir ağları"),
    "M75": ("a", "Hou", 2025, "evolutionary transfer neural architecture search"),
    "M77": ("a", "Liu", 2025, "interpreting cell-based neural architecture search interaction"),
    "S001": ("a", "Shuai", 2024, "learning rate batch size"),
    "S008": ("a", "Merrill", 2026, "batch size learning rate"),
    "S009": ("a", "Kamo", 2025, "batch size learning rate"),
    "S010": ("a", "Wang", 2024, "batch size invariant Adam"),
    "S012": ("a", "Zhang", 2026, "survey batch size learning rate"),
    "S016": ("t", "Achieving small-batch accuracy with large-batch scalability via Hessian-aware learning rate adjustment"),
    "S019": ("t", "Assessment of the Influence of Batch Size on ResNet-50 Processing Applied to Histopathological Datasets"),
    "S020": ("a", "Usmani", 2023, "learning rate batch size"),
    "S028": ("a", "Amin", 2026, "weight decay learning rate"),
    "S029": ("a", "Shenouda", None, "weight decay"),
    "S033": ("a", "Luo", 2025, "weight decay learning rate"),
    "S035": ("a", "Zaidi", 2023, "weight decay"),
    "S036": ("a", "Nakamura", 2021, "weight decay"),
    "S043": ("a", "Saether", 2026, "weight decay"),
    "S044": ("a", "Xin", 2026, "weight decay learning rate"),
    "S051": ("a", "Ula", 2022, "optimizer learning rate"),
    "S054": ("a", "Roburin", 2022, "normalization layers spherical"),
    "S056": ("a", "Sultankulov", 2026, "optimizer learning rate"),
    "S057": ("a", "Kumar", 2025, "optimizer momentum learning rate"),
    "S058": ("a", "Johnson", 2023, "optimizer momentum learning rate"),
    "S061": ("t", "An adaptive control momentum method as an optimizer in the cloud"),
    "S066": ("a", "Liu", 2025, "survey optimizers deep learning"),
    "S071": ("a", "Lin", 2024, "data augmentation regularization"),
    "S072": ("a", "Salehin", 2023, "dropout"),
    "S074": ("a", "Samavati", 2026, "regularization dropout augmentation"),
    "S076": ("a", "Huang", 2026, "data augmentation weight decay dropout"),
    "S081": ("a", "Haas", 2025, "width scaling learning rate"),
    "S085": ("a", "Noci", 2026, "hyperparameter transfer"),
    "S086": ("a", "Ishikawa", 2024, "maximal update parametrization"),
    "S087": ("a", "Zhou", 2023, "width learning rate"),
    "S098": ("a", "Luo", 2026, "learning rate schedule"),
    "S099": ("a", "Alrashed", 2024, "learning rate schedule"),
    "S116": ("a", "Zhang", 2026, "Bayesian optimization nested hyperparameters"),
    "S118": ("a", "Krebs", 2016, "hyperparameter neural network"),
    "S119": ("t", "HPExplorer: XAI Method to Explore the Relationship Between Hyperparameters and Model Performance"),
    "S125": ("t", "Energy-Based Hyperparameter Optimization for Joint-Embedding Predictive Architectures"),
    "S126": ("t", "AutoEJS: Efficient and Effective Joint Hyperparameter and Architecture Search"),
    "S127": ("t", "Population-based evolutionary search for joint hyperparameter and architecture optimization in brain-computer interface"),
    "S128": ("t", "AutoCTS++: zero-shot joint neural architecture and hyperparameter search for correlated time series forecasting"),
    "S131": ("t", "ST-NAS: Efficient Optimization of Joint Neural Architecture and Hyperparameter"),
    "S137": ("a", "Li", 2020, "graph embedding neural architecture search"),
    "S141": ("a", "Liao", 2022, "energy hyperparameter architecture"),
    "S143": ("a", "Geißler", 2025, "energy hyperparameter"),
    "S146": ("a", "Parsa", 2020, "energy hyperparameter"),
    "S152": ("a", "Rakesh", 2026, "hyperparameter interaction"),
    "S153": ("a", "Hwangbo", 2020, "hyperparameter interaction"),
    "S154": ("a", "Al Qathrady", 2026, "hyperparameter interaction"),
    "S155": ("a", "Moosbauer", 2023, "explainable hyperparameter optimization"),
    "S157": ("a", "Huang", 2026, "batch size hyperparameter interaction"),
    "S158": ("t", "Hyperparameter Landscape Geometry"),
    "S159": ("a", "Shiri", 2026, "fANOVA hyperparameter importance"),
    "S160": ("a", "Ksouri", 2026, "hyperparameter importance"),
    "S161": ("a", "Wang", 2026, "hyperparameter importance interaction"),
    "S162": ("a", "Wang", 2026, "hyperparameter interaction GIF"),
    "S163": ("a", "Dapaah", 2025, "hyperparameter importance"),
    "S164": ("a", "Töpperwien", 2026, "hyperparameter importance reinforcement learning"),
    "S165": ("t", "From Importance Shifts to Landscape Topology: Characterizing and Exploiting Hyperparameter Spaces in Parallel Reinforcement Learning"),
    "S166": ("t", "Recurrent Neural Networks for Representing, Segmenting, and Classifying Surgical Activities"),
    "S167": ("t", "Beyond Manual Tuning of Hyperparameters"),
    "S168": ("a", "Goldbraikh", 2022, "hyperparameter importance"),
    "S169": ("a", "Osmani", 2018, "hyperparameter importance"),
    "S171": ("t", "An Artificial Neural Network for Bankruptcy Prediction"),
}


def inv2text(inv):
    if not inv:
        return ""
    pos = {p: w for w, ps in inv.items() for p in ps}
    return " ".join(pos[i] for i in sorted(pos))


def params(spec):
    p = {"per-page": 3, "select": SEL, "api_key": KEY}
    if spec[0] == "t":
        p["filter"] = "title.search:" + spec[1].replace(",", " ")
    else:
        _, name, year, kw = spec
        p["filter"] = f"raw_author_name.search:{name}" + (f",publication_year:{year}" if year else "")
        p["search"] = kw
    return p


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    log = []
    for k, spec in J.items():
        p = params(spec)
        try:
            req = urllib.request.Request(OA + "?" + urllib.parse.urlencode(p), headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                res = json.loads(r.read().decode("utf-8"))["results"]
        except urllib.error.HTTPError as e:
            log.append({"id": k, "error": e.code}); print(k, "error", e.code, flush=True); time.sleep(PAUSE); continue
        hits = [{"title": w.get("title"), "year": w.get("publication_year"), "doi": w.get("doi"),
                 "authors": [a["author"]["display_name"] for a in w.get("authorships", [])][:6],
                 "abstract": inv2text(w.get("abstract_inverted_index"))} for w in res]
        p.pop("api_key")
        (OUT / f"{k}.json").write_text(json.dumps({"id": k, "spec": spec, "params": p, "hits": hits,
                                                   "utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")},
                                                  ensure_ascii=False, indent=1), encoding="utf-8")
        log.append({"id": k, "n_hits": len(hits)}); print(k, len(hits), flush=True)
        time.sleep(PAUSE)
    (HERE / "abstracts" / "log_r3.json").write_text(json.dumps(log, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
