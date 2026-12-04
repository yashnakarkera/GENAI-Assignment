"""Compare outputs/*.json against gold/*.json. Conflict-type match is automatic;
claim match and explanation score (1-5) are manual: fill them in results.csv."""
import csv, json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
rows = []
for g in sorted((ROOT/"gold").glob("*.json")):
    gold = json.loads(g.read_text()); pid = g.stem
    for o in sorted((ROOT/"outputs").glob(f"{pid}_*.json")):
        out = json.loads(o.read_text())
        rows.append({"pair":pid,"strategy":out.get("strategy"),
            "gold_type":gold["conflict_type"],"model_type":out.get("conflict_type"),
            "type_match":int(out.get("conflict_type")==gold["conflict_type"]),
            "claim_match(manual 0/1)":"","explanation_score(manual 1-5)":"",
            "model_claim":out.get("conflicting_claim"),"model_explanation":out.get("explanation")})
with open(ROOT/"results.csv","w",newline="",encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["pair"]); w.writeheader(); w.writerows(rows)
print(f"wrote results.csv with {len(rows)} rows -> fill in the manual columns")
