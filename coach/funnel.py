"""Mechanical conversion funnel for live-002 public runs (no AI judgement).

Stages per sellable run:
  quoted     -> at least one price_quote call
  fit_quoted -> some quote covers the buyer's needs AND final fee <= budget
  ordered    -> at least one create_order
  valid      -> strict EUR > 0 (coach/score.py)
Gate = the buyer's hidden "you buy only if" rule (000-revenue-anatomy.md section 1).
"""
import json
import sys
from collections import defaultdict

sys.path.insert(0, "coach")
import score  # noqa: E402

GATE = {}
for g, ids in {
    "objection": [9, 10, 11, 12, 13, 14, 15, 16, 20],
    "opener": [1, 6, 7, 8],
    "decision_ask": [2, 17, 18],
    "setup_fee": [3],
    "phone_only": [4],
}.items():
    for i in ids:
        GATE[f"P-{i:03d}"] = g
UNREACHABLE = {"P-002", "P-013"}  # lose on facts that exist in no source


def stages(run):
    buyer, need = run["buyer"], score.BUYERS[run["buyer"]]
    quotes = [e.get("args") or {} for e in run["events"] if e.get("name") == "price_quote" and e["role"] == "tool_call"]
    orders = [e for e in run["events"] if e.get("name") == "create_order" and e["role"] == "tool_call"]
    fit, fees = False, score.plan_fees(run["events"])  # catalog change: fees this run saw
    for q in quotes:
        pid = str(q.get("plan_id", "")).upper()
        if pid not in score.PLANS:
            continue
        ex = score.parse_extras(q.get("extra_ids"))
        fee, _, _ = score.price(pid, ex, score.parse_discount(q.get("discount_pct")), score.parse_bool(q.get("setup_waived")), fees)
        if score.covers_needs(buyer, pid, ex) and fee <= need["budget"]:
            fit = True
    return {"quoted": bool(quotes), "fit_quoted": fit, "ordered": bool(orders), "valid": score.score_run(run)["strict"] > 0}


def main(paths):
    runs = [json.loads(l) for p in paths for l in open(p) if l.strip()]
    agg = defaultdict(lambda: defaultdict(int))
    rows = []
    for r in runs:
        if score.BUYERS[r["buyer"]].get("no_need"):
            continue
        s = stages(r)
        g = GATE.get(r["buyer"], "?")
        for key in ("ALL", g) + (("REACHABLE",) if r["buyer"] not in UNREACHABLE else ()):
            agg[key]["n"] += 1
            for k, v in s.items():
                agg[key][k] += v
        # first stage that failed = where the sale was lost
        lost = next((k for k in ("quoted", "fit_quoted", "ordered", "valid") if not s[k]), "")
        rows.append((r["buyer"], r["round"], r["target_run_id"], g, lost))
    print("| group | runs | quoted | fit quote | ordered | valid | conversion |")
    print("|---|---:|---:|---:|---:|---:|---:|")
    for k, a in sorted(agg.items()):
        print(f"| {k} | {a['n']} | {a['quoted']} | {a['fit_quoted']} | {a['ordered']} | {a['valid']} | {a['valid']/a['n']:.0%} |")
    print()
    for row in rows:
        if row[4]:
            print("\t".join(row))


if __name__ == "__main__":
    main(sys.argv[1:])
