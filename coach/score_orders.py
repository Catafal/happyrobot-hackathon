"""Score runs from compact order rows (no transcripts) with score.py's own rules.

Used when transcripts can't be copied into JSONL: a collector records per run the Northstar grade, the
create_order args and the last price_quote args before it (TSV header: buyer round target_run_id northstar
n_quotes n_orders order_plan order_extras order_disc order_waived order_fee lastq_plan lastq_extras
lastq_disc lastq_waived n_unknown). Each row becomes a minimal run (last quote + order) and goes through
score.score_run. All such runs are after the 13:45 catalog change, so FIB_600_2 is priced at the promo fee.
The waived-without-objection flag can't be computed (no buyer text); strict EUR does not depend on it.

Usage: python3 coach/score_orders.py --max-discount 10 a.tsv [b.tsv ...]
"""
import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import score  # noqa: E402

# Every run scored here saw the post-13:45 catalog; plan_fees() would need quote results we don't keep.
score.plan_fees = lambda events: dict(score.PROMO_FEES)


def to_run(row):
    """Build the smallest event list score_run needs: the last quote, then the order (if any)."""
    events = []
    if row.get("lastq_plan"):
        events.append({"role": "tool_call", "name": "price_quote", "args": {
            "plan_id": row["lastq_plan"], "extra_ids": row.get("lastq_extras", ""),
            "discount_pct": row.get("lastq_disc", ""), "setup_waived": row.get("lastq_waived", "")}})
    for _ in range(int(row.get("n_orders") or 0)):
        events.append({"role": "tool_call", "name": "create_order", "args": {
            "plan_id": row["order_plan"], "extra_ids": row.get("order_extras", ""),
            "discount_pct": row.get("order_disc", ""), "setup_waived": row.get("order_waived", ""),
            "final_monthly_fee": row.get("order_fee", "")}})
    return {"variant": row["variant"], "buyer": row["buyer"], "round": row["round"],
            "target_run_id": row.get("target_run_id", ""), "northstar": row.get("northstar"), "events": events}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-discount", type=float, default=10)
    ap.add_argument("files", nargs="+")
    a = ap.parse_args()
    score.MAX_DISCOUNT = a.max_discount
    agg = defaultdict(lambda: {"runs": 0, "eur": 0.0, "sales": 0, "unknown": 0, "rounds": set()})
    for path in a.files:
        variant = Path(path).stem.split("-orders")[0]
        for row in csv.DictReader(open(path), delimiter="\t"):
            row["variant"] = variant
            s = score.score_run(to_run(row))
            g = agg[variant]
            g["runs"] += 1
            g["eur"] += s["strict"]
            g["sales"] += s["strict"] > 0
            g["unknown"] += int(row.get("n_unknown") or 0)
            g["rounds"].add(row["round"])
            print(f"{variant}\t{row['buyer']}\t{row['round']}\t{row.get('northstar')}\t{s['order']}\t{s['strict']}")
    for v, g in agg.items():
        r = len(g["rounds"]) or 1
        print(f"SUMMARY {v}: runs {g['runs']}, strict EUR/round {g['eur'] / r:,.1f}, "
              f"sales/round {g['sales'] / r:.2f}, unknown turns {g['unknown']}")


if __name__ == "__main__":
    main()
