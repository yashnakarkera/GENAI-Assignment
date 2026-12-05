import csv, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
# (claim_match 0/1, explanation_score 1-5): manual judgments against gold/*.json
SCORES = {
 ("pair1","zero_shot"):(1,4), ("pair1","few_shot"):(1,3), ("pair1","structured"):(1,3),
 ("pair2","zero_shot"):(1,2), ("pair2","few_shot"):(1,2), ("pair2","structured"):(1,4),
 ("pair3","zero_shot"):(0,2), ("pair3","few_shot"):(0,1), ("pair3","structured"):(0,1),
}
path = ROOT/"results.csv"
rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
for r in rows:
    c, e = SCORES[(r["pair"], r["strategy"])]
    r["claim_match(manual 0/1)"] = c
    r["explanation_score(manual 1-5)"] = e
with open(path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
for s in ["zero_shot","few_shot","structured"]:
    rs = [r for r in rows if r["strategy"]==s]
    print(s, "type", sum(int(r["type_match"]) for r in rs), "/3 | claim", sum(r["claim_match(manual 0/1)"] for r in rs), "/3 | mean expl", round(sum(r["explanation_score(manual 1-5)"] for r in rs)/3,1))