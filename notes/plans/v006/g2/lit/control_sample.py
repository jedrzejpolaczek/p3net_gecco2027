"""Screening control: stratified 20 % sample (PT/W) of abstract-screening decisions for independent author coding.
Decisions: screening_abstracts.md (state 2026-11-25: PT 124, W 142). Pool = decisions with an abstract saved on disk
(excluded: 19 unidentified, R4 items whose abstracts were pasted in chat only, records without abstract).
Seed 20261125. Output: control_sample.md (titles + abstracts, no decisions), control_key.csv (decisions; author must
not open before coding). Usage: python -I control_sample.py
"""
import csv, json, pathlib, random, difflib, re

H = pathlib.Path(__file__).resolve().parent
A = H / "abstracts"
SEED, FRAC = 20261125, 0.20

M_W = {"M21", "M41", "M42", "M58", "M69", "M84", "M13", "M71", "M77"}
S_PT = set("""S002 S003 S005 S011 S013 S014 S018 S022 S025 S042 S045 S049 S050 S059 S067 S069 S070 S073 S083 S088 S092
S093 S094 S095 S101 S103 S107 S108 S130 S149 S178 S015 S021 S023 S055 S001 S009 S020 S028 S043 S044 S076 S081 S086
S152 S016 S054 S153 S158""".split())
UNIDENT = set("""M13 M71 M77 S008 S010 S012 S033 S036 S057 S071 S085 S087 S141 S154 S155 S157 S160 S162 S169""".split())
R4 = set("M55 M57 M59 M72 S016 S054 S153 S158 S019 S061 S119 S125 S126 S127 S128 S131 S159 S165 S166 S167".split())
R2 = set("M05 M06 M10 M20 M84 S015 S021 S023 S055 S097".split())
R3 = {"M18": 0, "M36": 0, "M40": 0, "M49": 0, "M75": 0, "S001": 0, "S009": 0, "S020": 0, "S028": 0, "S043": 1,
      "S044": 0, "S076": 0, "S081": 1, "S086": 0, "S152": 1, "S029": 0, "S035": 0, "S051": 0, "S056": 0, "S058": 1,
      "S066": 2, "S072": 0, "S074": 0, "S098": 1, "S099": 0, "S116": 0, "S118": 0, "S137": 0, "S143": 0, "S146": 0,
      "S161": 0, "S163": 0, "S164": 0, "S168": 0, "S171": 2}
OVR = {"M80": ("raw", "M80", 0), "M14": ("raw", "S010", 0)}


def norm(s):
    return re.sub(r"[^a-z0-9 ]", "", (s or "").lower())


def pick(i):
    if i in OVR:
        d, f, k = OVR[i]; return json.loads((A / d / f"{f}.json").read_text(encoding="utf-8"))["hits"][k]
    if i in R2:
        return json.loads((A / "raw_r2" / f"{i}.json").read_text(encoding="utf-8"))["hits"][0]
    if i in R3:
        return json.loads((A / "raw_r3" / f"{i}.json").read_text(encoding="utf-8"))["hits"][R3[i]]
    d = json.loads((A / "raw" / f"{i}.json").read_text(encoding="utf-8")); hs = d["hits"]
    if not hs:
        return None
    q = d["query"]["query"]
    return max(hs, key=lambda h: difflib.SequenceMatcher(None, norm(q), norm(h["title"])).ratio())


rows = list(csv.DictReader(open(H / "abstract_queries.csv", encoding="utf-8")))
pool = {"PT": [], "W": []}
for r in rows:
    i = r["id"]
    if i in UNIDENT or i in R4:
        continue
    dec = ("W" if i in M_W else "PT") if i.startswith("M") else ("PT" if i in S_PT else "W")
    h = pick(i)
    if not h or not h.get("abstract"):
        continue
    pool[dec].append((i, dec, h["title"], h["abstract"]))
rng = random.Random(SEED)
n_total = round(FRAC * 266)
n_pt = round(n_total * len(pool["PT"]) / (len(pool["PT"]) + len(pool["W"])))
sample = rng.sample(pool["PT"], n_pt) + rng.sample(pool["W"], n_total - n_pt)
rng.shuffle(sample)
with open(H / "control_key.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["nr", "id", "claude"])
    for k, s in enumerate(sample, 1):
        w.writerow([k, s[0], s[1]])
out = ["# Kontrola przesiewu — próbka do niezależnej oceny autora", "",
       f"Seed {SEED}; {len(sample)} pozycji (PT {n_pt}, W {n_total - n_pt}; pula z zapisanym streszczeniem: "
       f"PT {len(pool['PT'])}, W {len(pool['W'])}). **Nie otwieraj `control_key.csv` przed oceną.**", "",
       "Kryterium (G2-D7): **PT**, jeśli streszczenie wskazuje pomiar interakcji albo regułę dla pary naszych "
       "zmiennych (LR, batch size, weight decay, momentum, optymalizator, dropout, szerokość, augmentacja, harmonogram "
       "LR, operacje komórki, aktywacja; f2: czas/energia) i nie jest to pewny pomiar na instancji docelowej; inaczej "
       "**W**. Prace tylko o transformerach/LLM dopuszczalne. Wpisz PT albo W w nawias [ ].", ""]
for k, s in enumerate(sample, 1):
    out += [f"## {k}. [ ] {s[2]}", "", s[3], ""]
(H / "control_sample.md").write_text("\n".join(out), encoding="utf-8")
print("pool", len(pool["PT"]), len(pool["W"]), "sample", n_pt, n_total - n_pt)
