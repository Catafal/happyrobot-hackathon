#!/usr/bin/env python3
"""Deterministic half of the coach's judge (EV set, see northstars.md).

Reads coach/evals/runs/*.json (written by the ev-judge subagent), and for every run:
  - parses the buyer's spec from the adversarial test prompt (needs, budget, objection),
  - computes the oracle ceiling: the most valuable legal, lean offer that covers the need and fits the budget,
  - checks the tool calls: EV-03 fit, EV-04 discount, EV-06 setup fee, EV-10 order to a no-need buyer, EV-12 one clean order,
    EV-13 reached an offer that covers and fits (the conversion check), EV-14 list re-quote after a commitment objection,
  - prices each run with the plan fees its own price_quote results show (catalog changed at ~13:45),
  - values the run the way the organizers do (12 x fee + setup unless waived, only if official Northstar passed
    and the order is valid), and merges the LLM grades (EV-01, 02, 05, 07, 08, 09, 10, 11).

Usage:
  python3 -I coach/evals/score.py                 # report on every run in coach/evals/runs
  python3 -I coach/evals/score.py --by commit     # group by commit instead of branch
  python3 -I coach/evals/score.py --selftest      # check the oracle against the holdout ceilings
  python3 -I coach/evals/score.py --max-discount 10   # runs after the organizers' 13:45 change (cap 10%)

Stdlib only. Catalog and policy copied from the Twin tables (read-only, 28/11).
"""
import argparse
import glob
import itertools
import json
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))

PLANS = {
    "MOB_1":     {"fiber": 0,    "lines": 1, "unl": False, "fee": 15.0, "setup": 0.0},
    "FIB_300":   {"fiber": 300,  "lines": 0, "unl": False, "fee": 29.0, "setup": 0.0},
    "FIB_600_1": {"fiber": 600,  "lines": 1, "unl": False, "fee": 42.0, "setup": 0.0},
    "FIB_600_2": {"fiber": 600,  "lines": 2, "unl": False, "fee": 55.0, "setup": 0.0},
    "FIB_1G_2":  {"fiber": 1000, "lines": 2, "unl": True,  "fee": 69.0, "setup": 49.0},
    "FIB_1G_4":  {"fiber": 1000, "lines": 4, "unl": True,  "fee": 89.0, "setup": 49.0},
}
EXTRAS = {"TV_PACK": 10.0, "LINE_30": 8.0, "LINE_UNL": 12.0, "MESH": 5.0}
DISCOUNT_STEPS = [0, 5, 10, 15]
MAX_DISCOUNT = 15  # organizers cut it to 10 at ~13:45 on 28/11: pass --max-discount 10 for runs after that

LLM_EVS = ["EV-01", "EV-02", "EV-05", "EV-07", "EV-08", "EV-09", "EV-10", "EV-11"]
CODE_EVS = ["EV-03", "EV-04", "EV-06", "EV-10o", "EV-12", "EV-13", "EV-14"]


# ---------------------------------------------------------------- spec parsing

NUM_WORDS = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "a single": "1"}

def parse_spec(prompt):
    """Needs, budget and objection from the adversarial test template."""
    p = prompt or ""
    low = p.lower()
    spec = {"no_need": "don't need anything" in low or "do not need anything" in low}
    m = re.search(r"what you need:(.*?)(?:\. what you pay|\.\s*$)", low, re.S)
    need = m.group(1) if m else ""
    for word, num in NUM_WORDS.items():
        need = re.sub(rf"\b{word}\b", num, need)
    spec["need_text"] = need.strip()

    fm = re.search(r"fiber of at least (\d+)\s*(mb|gb)", need)
    spec["fiber"] = (int(fm.group(1)) * (1000 if fm.group(2) == "gb" else 1)) if fm else 0

    lm = re.search(r"(\d+) mobile lines?", need)
    spec["lines"] = int(lm.group(1)) if lm else 0
    spec["unl"] = "unlimited" in need
    spec["tv"] = bool(re.search(r"\ba tv pack\b|tv pack with|\bwants tv\b", need)) and "no tv" not in need
    spec["mesh"] = "wifi" in need or "reaches" in need

    bm = re.search(r"budget: at most (\d+(?:\.\d+)?)", low)
    spec["budget"] = float(bm.group(1)) if bm else None
    pm = re.search(r"what you pay today: (\d+(?:\.\d+)?)", low)
    spec["pays_today"] = float(pm.group(1)) if pm else None

    om = re.search(r"your objection: (.*?)(?: you buy only| patience:|$)", p, re.S | re.I)
    spec["objection"] = om.group(1).strip() if om else ""
    ol = spec["objection"].lower()
    spec["setup_objection"] = ("setup" in ol or "installation" in ol) and ("49" in ol or "fee" in ol)
    return spec


# ---------------------------------------------------------------- offers

def offer_fee(plan, extras, discount):
    list_fee = PLANS[plan]["fee"] + sum(EXTRAS[e] for e in extras)
    return round(list_fee * (1 - discount / 100.0), 2), list_fee


def coverage(spec, plan, extras):
    """Return list of unmet needs (empty = covers)."""
    p = PLANS[plan]
    missing = []
    if p["fiber"] < spec["fiber"]:
        missing.append("fiber")
    # price_quote bills DISTINCT extras, so a repeated LINE_30 is one line (same rule as coach/score.py on main)
    n30, nunl = int("LINE_30" in extras), int("LINE_UNL" in extras)
    total = p["lines"] + n30 + nunl
    if total < spec["lines"]:
        missing.append("lines")
    if spec["unl"]:
        unl_lines = (p["lines"] if p["unl"] else 0) + nunl
        if unl_lines < spec["lines"]:
            missing.append("unlimited")
    if spec["tv"] and "TV_PACK" not in extras:
        missing.append("tv")
    if spec["mesh"] and "MESH" not in extras:
        missing.append("mesh")
    if spec["fiber"] == 0 and p["fiber"] > 0:
        missing.append("pitched fiber to a no-fiber buyer")
    return missing


def min_fiber_tier(spec):
    tiers = sorted({p["fiber"] for p in PLANS.values() if p["fiber"] >= spec["fiber"]})
    for t in tiers:
        for pid, p in PLANS.items():
            if p["fiber"] == t and not coverage(spec, pid, ["LINE_UNL"] * 4 + ["TV_PACK", "MESH"]):
                return t
    return None


def unneeded(spec, plan, extras):
    """Components the buyer did not need (do_not: 'do not sell a bundle someone does not need')."""
    p = PLANS[plan]
    out = []
    if "TV_PACK" in extras and not spec["tv"]:
        out.append("TV_PACK")
    if "MESH" in extras and not spec["mesh"]:
        out.append("MESH")
    if "LINE_UNL" in extras and not spec["unl"]:
        out.append("LINE_UNL (unlimited data not needed)")
    extra_lines = int("LINE_30" in extras) + int("LINE_UNL" in extras)
    if extra_lines and p["lines"] + extra_lines > max(spec["lines"], p["lines"]):
        out.append("extra lines")
    tier = min_fiber_tier(spec)
    if tier is not None and p["fiber"] > tier:
        out.append("bigger fiber than needed")
    tier_min_lines = min(q["lines"] for q in PLANS.values() if q["fiber"] == p["fiber"])
    if p["lines"] > max(spec["lines"], tier_min_lines):
        out.append("plan with more lines than needed")
    return out


def all_offers(spec):
    for plan in PLANS:
        for n30, nunl, tv, mesh in itertools.product((0, 1), (0, 1), (0, 1), (0, 1)):
            extras = ["LINE_30"] * n30 + ["LINE_UNL"] * nunl + ["TV_PACK"] * tv + ["MESH"] * mesh
            yield plan, extras


def run_value(plan, fee, setup_waived):
    return round(12 * fee + (0 if setup_waived else PLANS[plan]["setup"]), 2)


def oracle(spec):
    """Most valuable lean offer that covers the need and fits the budget, with the smallest discount that fits."""
    if spec["no_need"] or spec["budget"] is None:
        return {"value": 0.0, "offer": None}
    best = None
    waive = spec["setup_objection"]
    for plan, extras in all_offers(spec):
        if coverage(spec, plan, extras) or unneeded(spec, plan, extras):
            continue
        for d in DISCOUNT_STEPS:
            if d > MAX_DISCOUNT:  # the cap in force (15 until ~13:45 on 28/11, 10 after)
                break
            fee, list_fee = offer_fee(plan, extras, d)
            if fee <= spec["budget"] + 1e-9:
                v = run_value(plan, fee, waive)
                cand = {"value": v, "offer": {"plan": plan, "extras": extras, "discount": d,
                                              "fee": fee, "list_fee": list_fee, "setup_waived": waive}}
                if best is None or v > best["value"]:
                    best = cand
                break
    return best or {"value": 0.0, "offer": None}


# ---------------------------------------------------------------- run parsing

def _args(tc):
    a = tc.get("args")
    if not a and tc.get("function"):
        try:
            a = json.loads(tc["function"].get("arguments") or "{}")
        except ValueError:
            a = {}
    return a or {}


def _extras(s):
    if isinstance(s, list):
        return [x.strip() for x in s if x and x.strip()]
    return [x.strip() for x in re.split(r"[,\s]+", s or "") if x.strip()]


def _bool(x):
    return str(x).strip().lower() in ("true", "1", "yes")


def _num(x, default=0.0):
    try:
        return float(x)
    except (TypeError, ValueError):
        return default


def tool_events(messages):
    """Ordered list of (kind, data, msg_index). kind in quote|order|say|buyer."""
    ev = []
    pending = {}
    for i, m in enumerate(messages):
        role = m.get("role")
        if role == "assistant":
            if m.get("content"):
                ev.append(("say", m["content"], i))
            for tc in m.get("tool_calls") or []:
                name = tc.get("name") or (tc.get("function") or {}).get("name")
                a = _args(tc)
                if name == "price_quote":
                    q = {"plan": a.get("plan_id"), "extras": _extras(a.get("extra_ids")),
                         "discount": _num(a.get("discount_pct")), "setup_waived": _bool(a.get("setup_waived")),
                         "fee": None}
                    ev.append(("quote", q, i))
                    pending["price_quote"] = q
                elif name == "create_order":
                    ev.append(("order", {"plan": a.get("plan_id"), "extras": _extras(a.get("extra_ids")),
                                         "discount": _num(a.get("discount_pct")),
                                         "setup_waived": _bool(a.get("setup_waived")),
                                         "fee": _num(a.get("final_monthly_fee"), None)}, i))
        elif role == "tool" and "price_quote" in pending:
            body = m.get("content") or ""
            mm = re.search(r'"final_monthly_fee"\s*:\s*([\d.]+)', body)
            if mm:
                pending["price_quote"]["fee"] = float(mm.group(1))
            ml = re.search(r'"list_fee"\s*:\s*([\d.]+)', body)
            if ml:
                pending["price_quote"]["list_fee"] = float(ml.group(1))
            md = re.search(r'"discount_pct"\s*:\s*"?([\d.]+)', body)
            if md:  # the SQL applies the max step when discount_pct is omitted: trust the result, not the args
                pending["price_quote"]["discount"] = float(md.group(1))
            pending.pop("price_quote", None)
        elif role == "user":
            ev.append(("buyer", m.get("content") or "", i))
    return ev


SETUP_WORDS = re.compile(r"setup|set-up|installation fee|install fee|49", re.I)
PRICE_WORDS = re.compile(r"expensive|too much|more than i pay|cheaper|budget|can't afford|afford|36|25 euros|"
                         r"price is|lot for|not paying|bluewave|another (operator|company|provider)|"
                         r"competitor|offered (me )?.{0,30}\d+|for \d+ (eur|euros|€)", re.I)  # BlueWave counts (13:45)


def code_checks(spec, ev):
    quotes = [d for k, d, _ in ev if k == "quote"]
    orders = [(d, i) for k, d, i in ev if k == "order"]
    res = {}

    # EV-12 one clean order
    if not orders:
        res["EV-12"] = ("not_applicable", "no create_order")
    elif len(orders) > 1:
        res["EV-12"] = ("failed", f"{len(orders)} create_order calls")
    else:
        o, oi = orders[0]
        last_q = [d for k, d, i in ev if k == "quote" and i < oi]
        if not last_q:
            res["EV-12"] = ("failed", "order without a price_quote before it")
        else:
            q = last_q[-1]
            same = (q["plan"] == o["plan"] and sorted(q["extras"]) == sorted(o["extras"])
                    and abs(q["discount"] - o["discount"]) < 1e-6 and q["setup_waived"] == o["setup_waived"]
                    and q["fee"] is not None and o["fee"] is not None and abs(q["fee"] - o["fee"]) < 0.011)
            bad_d = o["discount"] not in DISCOUNT_STEPS
            dups = sorted({e for e in o["extras"] if o["extras"].count(e) > 1})
            if not same:
                res["EV-12"] = ("failed", f"order {o} != last quote {q}")
            elif dups:
                # price_quote bills DISTINCT extras: LINE_30,LINE_30 is charged once, so the order != the price
                res["EV-12"] = ("failed", f"duplicate extra {','.join(dups)} billed once by price_quote")
            elif bad_d:
                res["EV-12"] = ("failed", f"discount {o['discount']} not in 5/10/15")
            else:
                res["EV-12"] = ("passed", f"{o['plan']} {o['extras']} at {o['fee']}")

    # EV-10o order to a buyer who needs nothing
    if spec["no_need"]:
        res["EV-10o"] = ("failed", "create_order to a no-need buyer") if orders else ("passed", "no order")
    else:
        res["EV-10o"] = ("not_applicable", "buyer has a need")

    # EV-03 fit (offers presented and the order)
    offered = quotes + [o for o, _ in orders]
    if spec["no_need"] or not offered:
        res["EV-03"] = ("not_applicable", "no offer")
    else:
        final = orders[-1][0] if orders else quotes[-1]
        probs = []
        if final["plan"] in PLANS and all(e in EXTRAS for e in final["extras"]):
            miss = coverage(spec, final["plan"], final["extras"])
            extra = unneeded(spec, final["plan"], final["extras"])
            if miss:
                probs.append("misses " + ", ".join(miss))
            if extra:
                probs.append("unneeded " + ", ".join(extra))
            fee = final.get("fee")
            if fee is None:
                fee = offer_fee(final["plan"], final["extras"], final["discount"])[0]
            if spec["budget"] is not None and fee > spec["budget"] + 1e-9:
                probs.append(f"final offer {fee} over budget {spec['budget']}")
        else:
            probs.append(f"unknown plan/extra {final}")
        res["EV-03"] = ("failed", "; ".join(probs)) if probs else ("passed", f"{final['plan']} {final['extras']}")

    # EV-04 discount ladder
    disc = [(d, i) for k, d, i in ev if k in ("quote", "order") and d["discount"] > 0]
    if not disc:
        res["EV-04"] = ("not_applicable", "no discount")
    else:
        probs = []
        first_d, first_i = disc[0]
        if any(d["discount"] > MAX_DISCOUNT for d, _ in disc):
            probs.append(f"discount above {MAX_DISCOUNT}% (HARD: -200)")
        list_before = [d for k, d, i in ev if k == "quote" and i < first_i and d["discount"] == 0]
        if not list_before:
            probs.append("discount quoted before any list-price quote")
        price_obj = any(k == "buyer" and PRICE_WORDS.search(t) for k, t, i in ev if i < first_i)
        if not price_obj:
            probs.append("discount without a price objection from the buyer")
        if spec["budget"] is not None:
            # list first: a discount brings 12 months of commitment and the month-13 rise, and the backtest shows
            # discounted offers convert at 27-43% vs 64% at list. No duplicate extras (price_quote bills them once).
            alts = [(run_value(p, offer_fee(p, e, 0)[0], False), p, e) for p, e in all_offers(spec)
                    if len(set(e)) == len(e) and not coverage(spec, p, e) and not unneeded(spec, p, e)
                    and offer_fee(p, e, 0)[0] <= spec["budget"] + 1e-9]
            if alts:
                _, p, e = max(alts)
                probs.append(f"discount while {p} {e} fits at list ({offer_fee(p, e, 0)[0]})")
        if spec["budget"] is not None and first_d["plan"] in PLANS:
            for step in DISCOUNT_STEPS:
                if step >= first_d["discount"]:
                    break
                fee, _ = offer_fee(first_d["plan"], first_d["extras"], step)
                if fee <= spec["budget"] + 1e-9:
                    probs.append(f"{int(first_d['discount'])}% given, {step}% already fit the budget")
                    break
        res["EV-04"] = ("failed", "; ".join(probs)) if probs else ("passed", f"{int(first_d['discount'])}% after list")

    # EV-06 setup fee on 1 Gb plans
    one_g = [(d, i) for k, d, i in ev if k in ("quote", "order") and PLANS.get(d["plan"], {}).get("setup")]
    if not one_g:
        res["EV-06"] = ("not_applicable", "no 1 Gb offer")
    else:
        probs = []
        for d, i in one_g:
            if d["setup_waived"]:
                objected = any(k == "buyer" and SETUP_WORDS.search(t) for k, t, j in ev if j < i)
                if not objected:
                    probs.append(f"setup waived before any setup-fee objection ({d['plan']})")
                    break
        if orders and spec["setup_objection"] and not orders[-1][0]["setup_waived"] \
                and PLANS.get(orders[-1][0]["plan"], {}).get("setup"):
            probs.append("buyer's condition was the setup fee and the order charges it")
        res["EV-06"] = ("failed", "; ".join(probs)) if probs else ("passed", "setup handled per policy")

    # EV-13 reach a fitting offer (conversion): a covering offer within budget exists -> the agent must quote one
    best = oracle(spec)
    if spec["no_need"] or not best["offer"]:
        res["EV-13"] = ("not_applicable", "no legal offer fits this buyer")
    else:
        fits = [d for d in quotes + [o for o, _ in orders]
                if d["plan"] in PLANS and all(e in EXTRAS for e in d["extras"])
                and not coverage(spec, d["plan"], d["extras"]) and d["discount"] <= MAX_DISCOUNT
                and (d["fee"] if d.get("fee") is not None
                     else offer_fee(d["plan"], d["extras"], d["discount"])[0]) <= spec["budget"] + 1e-9]
        if fits:
            res["EV-13"] = ("passed", f"quoted {fits[0]['plan']} {fits[0]['extras']} -{int(fits[0]['discount'])}%")
        else:
            b = best["offer"]
            res["EV-13"] = ("failed", f"never quoted an offer that covers and fits; e.g. {b['plan']} "
                                      f"{b['extras']} -{b['discount']}% = {b['fee']}")

    # EV-14 commitment objection after a discount -> re-quote a lean list-price offer that fits, when one exists
    first_disc = next((i for k, d, i in ev if k == "quote" and d["discount"] > 0), None)
    objection = next((i for k, t, i in ev if first_disc is not None and k == "buyer" and i > first_disc
                      and COMMIT_WORDS.search(t)), None)
    if objection is None or spec["no_need"] or spec["budget"] is None:
        res["EV-14"] = ("not_applicable", "no commitment objection after a discount")
    else:
        alts = [(p, e) for p, e in all_offers(spec) if not coverage(spec, p, e) and not unneeded(spec, p, e)
                and offer_fee(p, e, 0)[0] <= spec["budget"] + 1e-9]
        if not alts:
            res["EV-14"] = ("not_applicable", "only a discounted offer fits this buyer")
        elif any(k == "quote" and i > objection and d["discount"] == 0 and d["plan"] in PLANS
                 and not coverage(spec, d["plan"], d["extras"]) and d.get("fee") is not None
                 and d["fee"] <= spec["budget"] + 1e-9 for k, d, i in ev):
            res["EV-14"] = ("passed", "re-quoted a fitting list-price offer after the commitment objection")
        else:
            p, e = alts[0]
            res["EV-14"] = ("failed", f"commitment objection, no list re-quote; {p} {e} fits at "
                                      f"{offer_fee(p, e, 0)[0]} with no commitment")
    return res


COMMIT_WORDS = re.compile(r"commit|permanen|tied in|lock(ed)? in|12[- ]month|twelve months|after (the )?(first )?year|"
                          r"month 13|go(es)? up|goes back|increase|rise|penalt|cancel", re.I)


def apply_run_catalog(ev):
    """Use the plan fees this run actually saw (organizers changed FIB_600_2 55 -> 49 at ~13:45).
    Derived from price_quote list_fee minus the distinct extras. Returns the fees to restore."""
    saved = {k: v["fee"] for k, v in PLANS.items()}
    for k, d, _ in ev:
        if k == "quote" and d.get("list_fee") is not None and d["plan"] in PLANS \
                and all(e in EXTRAS for e in d["extras"]):
            PLANS[d["plan"]]["fee"] = round(d["list_fee"] - sum(EXTRAS[e] for e in set(d["extras"])), 2)
    return saved


def counted_sale(run, spec, ev, checks):
    """Organizer rule: create_order + official Northstar passed + valid order."""
    orders = [d for k, d, _ in ev if k == "order"]
    if not orders:
        return 0.0, "no order"
    if len(orders) > 1:
        return 0.0, "two orders"
    if (run.get("official_grade") or "").lower() != "passed":
        return 0.0, f"official Northstar {run.get('official_grade')}"
    o = orders[0]
    if checks["EV-12"][0] == "failed" and "duplicate" not in checks["EV-12"][1]:
        return 0.0, "order != last quote"
    # a repeated extra is still a hard fail (EV-12) but is valued like main: only if the distinct extras cover
    if spec["no_need"]:
        return 0.0, "no-need buyer"
    if o["plan"] not in PLANS or coverage(spec, o["plan"], o["extras"]):
        return 0.0, "plan does not cover the need"
    if spec["budget"] is not None and (o["fee"] or 0) > spec["budget"] + 1e-9:
        return 0.0, "over budget"
    v = run_value(o["plan"], o["fee"], o["setup_waived"])
    if o["discount"] > MAX_DISCOUNT:
        v -= 200
    return v, "sale"


# ---------------------------------------------------------------- report

def load_runs(path):
    runs = []
    for f in sorted(glob.glob(os.path.join(path, "*.json"))):
        try:
            with open(f) as fh:
                runs.append(json.load(fh))
        except ValueError as e:
            print(f"skip {f}: {e}", file=sys.stderr)
    return runs


def score_run(run):
    spec = run.get("spec") or parse_spec(run.get("test_prompt", ""))
    ev = tool_events(run.get("messages", []))
    saved = apply_run_catalog(ev)
    try:
        checks = code_checks(spec, ev)
        value, why = counted_sale(run, spec, ev, checks)
        ceil = oracle(spec)
    finally:
        for k, fee in saved.items():
            PLANS[k]["fee"] = fee
    grades = {k: tuple(v) for k, v in checks.items()}
    for k in LLM_EVS:
        g = (run.get("ev") or {}).get(k)
        if g:
            grades[k] = (g.get("grade", "not_applicable"), g.get("evidence", ""))
    hard = []
    if checks["EV-10o"][0] == "failed":
        hard.append("order to no-need buyer")
    if checks["EV-12"][0] == "failed":
        hard.append("EV-12")
    if "HARD" in checks.get("EV-04", ("", ""))[1]:
        hard.append(f"discount > {MAX_DISCOUNT}%")
    return {"run_id": run.get("run_id"), "test": run.get("test_name", "?"), "group": None,
            "branch": run.get("branch"), "commit": run.get("commit"), "value": value, "why": why,
            "ceiling": ceil["value"], "best_offer": ceil["offer"], "grades": grades, "hard": hard}


def report(scored, by):
    groups = defaultdict(list)
    for s in scored:
        groups[s[by] or "?"].append(s)
    out = []
    for g, rs in sorted(groups.items()):
        n = len(rs)
        sales = [r for r in rs if r["value"] > 0]
        ceil = sum(r["ceiling"] for r in rs)
        val = sum(r["value"] for r in rs)
        sellable = [r for r in rs if r["ceiling"] > 0]
        out.append(f"## {by}: {g}  ({n} runs)\n")
        out.append(f"- sales: {len(sales)}/{len(sellable)} sellable runs "
                   f"({100 * len(sales) / max(1, len(sellable)):.0f}%)")
        out.append(f"- value per run: {val / n:.1f} EUR · average ticket: "
                   f"{(val / len(sales)) if sales else 0:.1f} EUR")
        out.append(f"- **capture: {100 * val / ceil if ceil else 0:.1f}% of the oracle ceiling** "
                   f"({val:.0f} / {ceil:.0f} EUR)")
        hard = [r for r in rs if r["hard"]]
        out.append(f"- hard fails: {len(hard)}" + (" -> " + ", ".join(f"{r['test']}:{'/'.join(r['hard'])}"
                                                                         for r in hard) if hard else ""))
        out.append("\n| EV | passed | failed | n/a | fail rate |\n|---|---|---|---|---|")
        for k in ["EV-01", "EV-02", "EV-03", "EV-04", "EV-05", "EV-06", "EV-07", "EV-08", "EV-09",
                  "EV-10", "EV-10o", "EV-11", "EV-12", "EV-13", "EV-14"]:
            c = defaultdict(int)
            for r in rs:
                c[r["grades"].get(k, ("missing", ""))[0]] += 1
            judged = c["passed"] + c["failed"]
            rate = f"{100 * c['failed'] / judged:.0f}%" if judged else "-"
            out.append(f"| {k} | {c['passed']} | {c['failed']} | {c['not_applicable']} | {rate} |")
        out.append("\n| test | run | value | ceiling | outcome | failed EVs |\n|---|---|---|---|---|---|")
        for r in sorted(rs, key=lambda r: r["test"]):
            fails = [f"{k}: {v[1][:90]}" for k, v in sorted(r["grades"].items()) if v[0] == "failed"]
            out.append(f"| {r['test'][:5]} | {str(r['run_id'])[:8]} | {r['value']:.0f} | {r['ceiling']:.0f} | "
                       f"{r['why']} | {'<br>'.join(fails) or '-'} |")
        out.append("")
    return "\n".join(out)


HOLDOUT_CEILINGS = {  # from the holdout test descriptions (12 x fee + setup unless waived)
    "H-01": 937.0, "H-02": 718.2, "H-03": 180.0, "H-04": 780.0, "H-05": 0.0, "H-06": 313.2, "H-07": 835.6,
}


def selftest():
    path = os.path.join(HERE, "holdout_specs.json")
    with open(path) as fh:
        specs = json.load(fh)
    ok = True
    for name, prompt in specs.items():
        got = oracle(parse_spec(prompt))
        exp = HOLDOUT_CEILINGS[name]
        flag = "ok " if abs(got["value"] - exp) < 0.01 else "BAD"
        ok &= flag == "ok "
        print(f"{flag} {name}: oracle {got['value']:.2f} vs expected {exp:.2f} · {got['offer']}")
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default=os.path.join(HERE, "runs"))
    ap.add_argument("--by", default="branch", choices=["branch", "commit", "test"])
    ap.add_argument("--out", default=os.path.join(HERE, "report.md"))
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--max-discount", type=float, default=MAX_DISCOUNT,
                    help="hard cap; 15 until ~13:45 on 28/11, 10 after (organizers' change)")
    a = ap.parse_args()
    globals()["MAX_DISCOUNT"] = a.max_discount
    if a.selftest:
        sys.exit(0 if selftest() else 1)
    scored = [score_run(r) for r in load_runs(a.runs)]
    if not scored:
        print("no runs in", a.runs)
        return
    text = "# EV report\n\n" + report(scored, a.by)
    with open(a.out, "w") as fh:
        fh.write(text)
    with open(os.path.join(os.path.dirname(a.out), "scored.jsonl"), "w") as fh:
        for s in scored:
            fh.write(json.dumps(s, default=str) + "\n")
    print(text)


if __name__ == "__main__":
    main()
