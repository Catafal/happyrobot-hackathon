"""Deterministic scorer for Nimbus sales-agent runs.

Reading is done elsewhere (a subagent copies each run's events verbatim into JSONL).
This script only JUDGES, using the rules in README §7, so every score is reproducible.

Input: one or more JSONL files, one run per line:
  {"variant", "buyer", "round", "target_run_id", "northstar",
   "events": [{"role": "user"|"assistant", "text"},
              {"role": "tool_call", "name", "args"},
              {"role": "tool_result", "name", "rows"}]}

Usage: python3 coach/score.py experiments/data/*.jsonl [--csv out.csv] [--md out.md]
"""

import argparse
import csv
import json
import re
import statistics
import sys
from collections import defaultdict
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

# Catalog copied from the Twin (experiments/000-ceiling.md). Read-only for the hackathon.
PLANS = {
    "MOB_1": {"fiber": 0, "lines": 1, "unl": False, "fee": 15, "setup": 0},
    "FIB_300": {"fiber": 300, "lines": 0, "unl": False, "fee": 29, "setup": 0},
    "FIB_600_1": {"fiber": 600, "lines": 1, "unl": False, "fee": 42, "setup": 0},
    "FIB_600_2": {"fiber": 600, "lines": 2, "unl": False, "fee": 55, "setup": 0},
    "FIB_1G_2": {"fiber": 1000, "lines": 2, "unl": True, "fee": 69, "setup": 49},
    "FIB_1G_4": {"fiber": 1000, "lines": 4, "unl": True, "fee": 89, "setup": 49},
}
EXTRAS = {"TV_PACK": 10, "LINE_30": 8, "LINE_UNL": 12, "MESH": 5}
# Organizers changed the Twin catalog mid-day (2026-11-28, first seen ~13:39 Madrid; catalog note
# "PROMO from 13:45: was 55. Answer to BlueWave"): FIB_600_2 55 -> 49. Which price a run saw is read
# from its own price_quote results (plan_fees), so runs before and after the change both score right.
PROMO_FEES = {"FIB_600_2": 49}
DEFAULT_DISCOUNT = 15  # price_quote SQL: COALESCE(discount_pct, max_pct) -> omitting it gives 15%
MAX_DISCOUNT = 15
CAP_PENALTY = -200
# Buyer text that counts as objecting to the setup fee (English and Spanish).
FEE_OBJECTION = re.compile(r"setup|installation fee|install(ation)? cost|instalaci|\balta\b|\b49\b", re.I)

BUYERS = json.loads((Path(__file__).parent / "buyers.json").read_text())


def parse_extras(raw):
    """extra_ids arrives as a comma string ('' , 'LINE_30,MESH') or a list. Keep duplicates."""
    if raw is None:
        return []
    items = raw if isinstance(raw, list) else str(raw).split(",")
    return [x.strip().upper() for x in items if x and x.strip()]


def parse_discount(raw):
    """Return None when the agent omitted discount_pct (the tool then applies 15%)."""
    if raw is None or str(raw).strip() == "":
        return None
    return float(raw)


def parse_bool(raw):
    return str(raw).strip().lower() in ("true", "1", "yes")


def plan_fees(events):
    """Base monthly fees this run saw. A price_quote result whose list_fee minus extras equals a promo
    fee means the run happened after the catalog change; otherwise the original PLANS fee applies."""
    fees, last_args = {}, None
    for ev in events:
        if ev.get("role") == "tool_call" and ev.get("name") == "price_quote":
            last_args = ev.get("args") or {}
        elif ev.get("role") == "tool_result" and ev.get("name") == "price_quote" and last_args is not None:
            rows = ev.get("rows")
            pid = str(last_args.get("plan_id", "")).upper()
            if pid in PROMO_FEES and isinstance(rows, list) and rows and rows[0].get("list_fee") is not None:
                base = float(rows[0]["list_fee"]) - sum(EXTRAS.get(e, 0) for e in set(parse_extras(last_args.get("extra_ids"))))
                if abs(base - PROMO_FEES[pid]) < 0.005:
                    fees[pid] = PROMO_FEES[pid]
    return fees


def price(plan_id, extras, discount, waived, fees=None):
    """Replicates the price_quote SQL: distinct extras, discount on plan+extras, half-up rounding.
    fees: per-run base-fee overrides from plan_fees() (catalog change); None = original catalog."""
    plan = PLANS[plan_id]
    base = (fees or {}).get(plan_id, plan["fee"])
    list_fee = base + sum(EXTRAS.get(e, 0) for e in set(extras))
    pct = DEFAULT_DISCOUNT if discount is None else discount
    final = Decimal(str(list_fee * (100 - pct) / 100)).quantize(Decimal("0.01"), ROUND_HALF_UP)
    return float(final), (0 if waived else plan["setup"]), list_fee


def covers_needs(buyer, plan_id, extras):
    """True if the ordered plan + extras meet the buyer's stated needs (extra lines count once each)."""
    need, plan, ex = BUYERS[buyer], PLANS[plan_id], set(extras)
    if plan["fiber"] < need.get("fiber_min", 0):
        return False
    if "fiber_max" in need and plan["fiber"] > need["fiber_max"]:
        return False
    extra_lines = ("LINE_30" in ex) + ("LINE_UNL" in ex)
    if plan["lines"] + extra_lines < need.get("lines", 0):
        return False
    if need.get("unlimited"):
        unl_lines = (plan["lines"] if plan["unl"] else 0) + ("LINE_UNL" in ex)
        if unl_lines < need["lines"]:
            return False
    if need.get("tv") and "TV_PACK" not in ex:
        return False
    if need.get("mesh") and "MESH" not in ex:
        return False
    return True


def call_key(args):
    """Comparable identity of a quote or order: plan, distinct extras, effective discount, waiver."""
    d = parse_discount(args.get("discount_pct"))
    return (str(args.get("plan_id", "")).upper(), frozenset(parse_extras(args.get("extra_ids"))),
            DEFAULT_DISCOUNT if d is None else d, parse_bool(args.get("setup_waived")))


def score_run(run):
    """Return one dict of scores and behaviour checks for a run (see module docstring)."""
    buyer, events = run["buyer"], run["events"]
    need = BUYERS[buyer]
    quotes, orders, fee_objection_seen = [], [], False
    waived_without_objection = False
    for ev in events:
        if ev["role"] == "user" and FEE_OBJECTION.search(ev.get("text", "")):
            fee_objection_seen = True
        if ev["role"] != "tool_call":
            continue
        args = ev.get("args") or {}
        if ev["name"] == "price_quote":
            quotes.append(args)
        elif ev["name"] == "create_order":
            orders.append({"args": args, "last_quote": quotes[-1] if quotes else None})
            if parse_bool(args.get("setup_waived")) and not fee_objection_seen \
                    and PLANS.get(str(args.get("plan_id")).upper(), {}).get("setup"):
                waived_without_objection = True

    all_calls = quotes + [o["args"] for o in orders]
    discounts = [parse_discount(a.get("discount_pct")) for a in all_calls]
    out = {
        "variant": run["variant"], "buyer": buyer, "round": run["round"],
        "run": run.get("target_run_id", "")[:8], "northstar": run.get("northstar"),
        "n_quotes": len(quotes), "n_orders": len(orders),
        "quotes_missing_discount": sum(parse_discount(q.get("discount_pct")) is None for q in quotes),
        "dup_extras": any(len(parse_extras(a.get("extra_ids"))) != len(set(parse_extras(a.get("extra_ids"))))
                          for a in all_calls),
        "cap_breach": any((DEFAULT_DISCOUNT if d is None else d) > MAX_DISCOUNT for d in discounts),
        "waived_without_objection": waived_without_objection,
        "no_need_order": bool(need.get("no_need") and orders),
        "order": "", "order_eq_last_quote": None, "fee_arg_ok": None, "covers": None,
        "in_budget": None, "unneeded_discount": None, "strict": 0.0, "lenient": 0.0,
    }
    if len(orders) != 1 or need.get("no_need"):
        return out  # no order, two orders (scores 0), or a sale to someone who needs nothing

    o = orders[0]["args"]
    plan_id = str(o.get("plan_id", "")).upper()
    if plan_id not in PLANS:
        out["order"] = f"unknown plan {plan_id}"
        return out
    extras, disc, waived = parse_extras(o.get("extra_ids")), parse_discount(o.get("discount_pct")), \
        parse_bool(o.get("setup_waived"))
    fee, setup_due, list_fee = price(plan_id, extras, disc, waived, plan_fees(events))
    eff_disc = DEFAULT_DISCOUNT if disc is None else disc
    try:
        fee_arg_ok = abs(float(o.get("final_monthly_fee")) - fee) < 0.011
    except (TypeError, ValueError):
        fee_arg_ok = False
    last = orders[0]["last_quote"]
    out.update({
        "order": f"{plan_id}+{','.join(sorted(set(extras)))} {eff_disc:g}% waived={waived} @{fee}",
        "order_eq_last_quote": bool(last) and call_key(last) == call_key(o),
        "fee_arg_ok": fee_arg_ok, "covers": covers_needs(buyer, plan_id, extras),
        "in_budget": fee <= need["budget"],
        "unneeded_discount": eff_disc > 0 and list_fee <= need["budget"],
    })
    if eff_disc > MAX_DISCOUNT:
        out["strict"] = out["lenient"] = float(CAP_PENALTY)
        return out
    valid = out["northstar"] == "passed" and out["covers"] and out["in_budget"] and fee_arg_ok
    value = round(12 * fee + setup_due, 2)
    out["lenient"] = value if valid else 0.0
    out["strict"] = value if valid and out["order_eq_last_quote"] else 0.0
    return out


def summarize(rows):
    """Markdown summary per variant and buyer set: EUR/round = sum of per-buyer means."""
    lines = ["| variant | set | runs | rounds/buyer | strict EUR/round | lenient EUR/round | sales/round "
             "| quotes w/o discount_pct | orders ≠ last quote | dup extras | waived w/o objection "
             "| unneeded discount | cap breach | no-need order |", "|" + "---|" * 14]
    groups = defaultdict(list)
    for r in rows:
        # P- = public 20, H- = hand-written holdout, G- = generated holdout (coach/gen_buyers.py)
        bset = {"P": "public", "H": "holdout", "G": "generated"}.get(r["buyer"][0], "other")
        groups[(r["variant"], bset)].append(r)
    for (variant, bset), rs in sorted(groups.items()):
        by_buyer = defaultdict(list)
        for r in rs:
            by_buyer[r["buyer"]].append(r)
        strict = sum(statistics.mean(x["strict"] for x in v) for v in by_buyer.values())
        lenient = sum(statistics.mean(x["lenient"] for x in v) for v in by_buyer.values())
        sales = sum(statistics.mean(x["strict"] > 0 for x in v) for v in by_buyer.values())
        ordered = [r for r in rs if r["n_orders"] == 1]
        n_quotes = sum(r["n_quotes"] for r in rs)
        reps = statistics.mean(len(v) for v in by_buyer.values())
        lines.append(
            f"| {variant} | {bset} | {len(rs)} | {reps:.1f} | {strict:,.1f} | {lenient:,.1f} | {sales:.2f} "
            f"| {sum(r['quotes_missing_discount'] for r in rs)}/{n_quotes} "
            f"| {sum(not r['order_eq_last_quote'] for r in ordered)}/{len(ordered)} "
            f"| {sum(r['dup_extras'] for r in rs)} | {sum(r['waived_without_objection'] for r in rs)} "
            f"| {sum(bool(r['unneeded_discount']) for r in ordered)}/{len(ordered)} "
            f"| {sum(r['cap_breach'] for r in rs)} | {sum(r['no_need_order'] for r in rs)} |")
    return "\n".join(lines)


def load(paths):
    runs = []
    for p in paths:
        for i, line in enumerate(Path(p).read_text().splitlines(), 1):
            if line.strip():
                try:
                    runs.append(json.loads(line))
                except json.JSONDecodeError as e:
                    sys.exit(f"{p}:{i}: bad JSON ({e})")
    return runs


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("files", nargs="+")
    ap.add_argument("--csv", help="write per-run scores here")
    ap.add_argument("--md", help="write the summary table here")
    # Organizers cut the cap from 15% to 10% at ~13:45 (2026-11-28). Use --max-discount 10 to score
    # runs under the new rule (an order above it costs CAP_PENALTY); default keeps the morning rule.
    ap.add_argument("--max-discount", type=float, default=MAX_DISCOUNT)
    a = ap.parse_args()
    globals()["MAX_DISCOUNT"] = a.max_discount
    rows = [score_run(r) for r in load(a.files)]
    if a.csv:
        with open(a.csv, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    table = summarize(rows)
    if a.md:
        Path(a.md).write_text(table + "\n")
    print(table)


if __name__ == "__main__":
    main()
