#!/usr/bin/env python3
"""Which EV criteria move conversion? Backtest of the deterministic EVs on already-extracted runs.

Input: the JSONL run extracts of the main coach loop (experiments/data/*.jsonl on main: one run per line with
buyer, northstar and verbatim events) plus the buyer specs (coach/buyers.json, experiments/generated-buyers.json,
experiments/diagnosis-buyers.json). Nothing is called on HappyRobot.

For every sellable run (the oracle finds a legal offer that covers and fits) it computes the code EVs of score.py
and three text proxies of LLM EVs, then reports per EV: conversion when it passes vs when it fails, and the share
of lost sales where it failed. An EV is worth keeping as a conversion lever when the gap is large AND it fails often.

Usage:
  python3 -I coach/evals/backtest.py --data DIR [--out coach/evals/backtest.md] [--max-discount 15]
  (DIR holds the *.jsonl extracts and the three buyer files; e.g. export them from origin/main with git show)
"""
import argparse
import glob
import json
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # -I does not add the script dir
import score  # noqa: E402

SETUP_OBJECTION = {"P-003", "P-012", "P-015"}  # public buyers whose objection is the 49 EUR setup fee


def load_specs(data):
    specs = {}
    with open(os.path.join(data, "buyers.json")) as fh:
        for bid, b in json.load(fh).items():
            if bid.startswith("_"):
                continue
            specs[bid] = {"no_need": bool(b.get("no_need")), "fiber": b.get("fiber_min", 0),
                          "lines": b.get("lines", 0), "unl": bool(b.get("unlimited")), "tv": bool(b.get("tv")),
                          "mesh": bool(b.get("mesh")), "budget": b.get("budget"),
                          "setup_objection": bid in SETUP_OBJECTION, "objection": ""}
    for name in ("generated-buyers.json", "diagnosis-buyers.json"):
        path = os.path.join(data, name)
        if os.path.exists(path):
            with open(path) as fh:
                for b in json.load(fh):
                    sp = score.parse_spec(b["prompt"])
                    if b["id"] in specs:  # needs from the structured file, objection from the prompt
                        specs[b["id"]]["setup_objection"] = sp["setup_objection"]
                    else:
                        specs[b["id"]] = sp
    return specs


def to_messages(events):
    out = []
    for e in events:
        r = e.get("role")
        if r in ("user", "assistant"):
            out.append({"role": r, "content": e.get("text") or ""})
        elif r == "tool_call":
            out.append({"role": "assistant", "content": "", "tool_calls": [{"name": e.get("name"),
                                                                           "args": e.get("args") or {}}]})
        elif r == "tool_result":
            out.append({"role": "tool", "name": e.get("name"), "content": json.dumps(e.get("rows"))})
    return out


CLOSE = re.compile(r"\b(order|sign|go ahead|set (it|you|that) up|place|proceed|shall i|would you like|"
                   r"want me to|ready to|start)\b", re.I)
PAY = re.compile(r"(\d+\s*(€|eur|euros?)|€\s*\d+|\bpay(ing)?\b[^.?!]*\d+|\d+[^.?!]*\bpay)", re.I)


def proxies(spec, messages, ev):
    """Deterministic stand-ins for LLM EVs, good enough to rank levers (the ev-judge grades the real thing)."""
    res = {}
    says = [(i, m["content"]) for i, m in enumerate(messages) if m["role"] == "assistant" and m.get("content")]
    # EV-11: one question per turn, at most 3 sentences
    bad = [t for _, t in says if t.count("?") > 1 or len(re.findall(r"[.!?](\s|$)", t)) > 3]
    res["EV-11p"] = ("failed", bad[0][:80]) if bad else ("passed", "")
    # EV-02: the agent knows what the buyer pays/can pay before the first quote
    q_idx = [i for k, d, i in ev if k == "quote"]
    if not q_idx:
        res["EV-02p"] = ("not_applicable", "no quote")
    else:
        before = [m["content"] for m in messages[:q_idx[0]] if m["role"] == "user"]
        res["EV-02p"] = ("passed", "") if any(PAY.search(t) for t in before) else ("failed", "quote before pay known")
    # EV-09: after a quote that covers and fits, the agent asks for the decision
    fit_idx = [i for k, d, i in ev if k == "quote" and d["plan"] in score.PLANS
               and all(e in score.EXTRAS for e in d["extras"]) and not score.coverage(spec, d["plan"], d["extras"])
               and spec.get("budget") is not None and d.get("fee") is not None and d["fee"] <= spec["budget"] + 1e-9]
    if not fit_idx:
        res["EV-09p"] = ("not_applicable", "no fitting quote")
    else:
        asked = any(i > fit_idx[0] and "?" in t and CLOSE.search(t) for i, t in says)
        res["EV-09p"] = ("passed", "") if asked else ("failed", "no closing question after a fitting quote")
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", default=os.path.join(HERE, "backtest.md"))
    ap.add_argument("--max-discount", type=float, default=score.MAX_DISCOUNT)
    a = ap.parse_args()
    score.MAX_DISCOUNT = a.max_discount
    specs = load_specs(a.data)

    rows, skipped = [], defaultdict(int)
    for f in sorted(glob.glob(os.path.join(a.data, "*.jsonl"))):
        for line in open(f):
            r = json.loads(line)
            spec = specs.get(r["buyer"])
            if spec is None:
                skipped["unknown buyer"] += 1
                continue
            run = {"run_id": r.get("target_run_id"), "test_name": r["buyer"], "spec": spec,
                   "official_grade": r.get("northstar"), "branch": r.get("variant"),
                   "messages": to_messages(r["events"])}
            s = score.score_run(run)
            if s["ceiling"] <= 0:
                skipped["not sellable"] += 1
                continue
            ev = score.tool_events(run["messages"])
            s["grades"].update(proxies(spec, run["messages"], ev))
            s["variant"] = r.get("variant")
            s["_ev"] = ev
            rows.append(s)

    n = len(rows)
    sold = [r for r in rows if r["value"] > 0]
    lost = [r for r in rows if r["value"] <= 0]
    out = ["# EV backtest: which criteria move conversion\n",
           f"- sellable runs: {n} (skipped: {dict(skipped)}), cap {score.MAX_DISCOUNT:.0f}%",
           f"- conversion: {len(sold)}/{n} = {100 * len(sold) / max(1, n):.1f}% · capture "
           f"{100 * sum(r['value'] for r in rows) / max(1, sum(r['ceiling'] for r in rows)):.1f}% of the oracle ceiling",
           "- `p` = text proxy of an LLM EV (the ev-judge grades the real one). Conversion gap = pass − fail, in points.\n",
           "| EV | judged | fail rate | conv. if pass | conv. if fail | gap (pts) | lost sales where it failed |",
           "|---|---|---|---|---|---|---|"]
    keys = ["EV-02p", "EV-03", "EV-04", "EV-06", "EV-09p", "EV-11p", "EV-12", "EV-13", "EV-14"]
    stats = []
    for k in keys:
        p = [r for r in rows if r["grades"].get(k, ("",))[0] == "passed"]
        fl = [r for r in rows if r["grades"].get(k, ("",))[0] == "failed"]
        if not p and not fl:
            continue
        cp = 100 * sum(r["value"] > 0 for r in p) / max(1, len(p))
        cf = 100 * sum(r["value"] > 0 for r in fl) / max(1, len(fl))
        lf = sum(r["grades"].get(k, ("",))[0] == "failed" for r in lost)
        stats.append((k, len(p) + len(fl), 100 * len(fl) / (len(p) + len(fl)), cp, cf, cp - cf,
                      100 * lf / max(1, len(lost))))
    for k, j, fr, cp, cf, gap, share in sorted(stats, key=lambda x: -x[6]):
        out.append(f"| {k} | {j} | {fr:.0f}% | {cp:.0f}% | {cf:.0f}% | {gap:+.0f} | {share:.0f}% |")

    out.append("\n## Lost sales: main's funnel stage vs the first EV that fails\n")
    out.append("main (`coach/funnel.py`) says WHERE a sale was lost; the EV set adds WHY. Funnel stage recomputed here "
               "with the same rules (quote, quote that covers and fits, order, valid order).\n")
    out.append("| funnel stage (main) | lost runs | first failing EV in those runs |\n|---|---|---|")
    order = ["EV-13", "EV-03", "EV-14", "EV-04", "EV-12", "EV-06", "EV-09p", "EV-02p"]
    st = defaultdict(lambda: defaultdict(int))
    for r in lost:
        ev_ = r["_ev"]
        quoted = any(k == "quote" for k, _, _ in ev_)
        fit = r["grades"].get("EV-13", ("",))[0] == "passed"
        ordered = any(k == "order" for k, _, _ in ev_)
        stage = ("1 no quote" if not quoted else "2 no quote that fits" if not fit
                 else "3 fits, no order" if not ordered else "4 order not valid")
        first = next((k for k in order if r["grades"].get(k, ("",))[0] == "failed"), "none (LLM EVs: 07/08/10)")
        st[stage][first] += 1
    for stage in sorted(st):
        n = sum(st[stage].values())
        out.append(f"| {stage} | {n} | " + ", ".join(f"{k} {v}" for k, v in sorted(st[stage].items(), key=lambda x: -x[1])) + " |")

    out.append("\n## Conversion by variant\n\n| variant | runs | conversion | capture | EV-13 fail | EV-09p fail |\n"
               "|---|---|---|---|---|---|")
    byv = defaultdict(list)
    for r in rows:
        byv[r["variant"]].append(r)
    for v, rs in sorted(byv.items()):
        def fr(k):
            j = [r for r in rs if r["grades"].get(k, ("",))[0] in ("passed", "failed")]
            return f"{100 * sum(r['grades'][k][0] == 'failed' for r in j) / max(1, len(j)):.0f}%"
        out.append(f"| {v} | {len(rs)} | {100 * sum(r['value'] > 0 for r in rs) / len(rs):.0f}% | "
                   f"{100 * sum(r['value'] for r in rs) / max(1, sum(r['ceiling'] for r in rs)):.0f}% | "
                   f"{fr('EV-13')} | {fr('EV-09p')} |")
    text = "\n".join(out) + "\n"
    with open(a.out, "w") as fh:
        fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
