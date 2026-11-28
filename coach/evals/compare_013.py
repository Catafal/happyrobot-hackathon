#!/usr/bin/env python3
"""013 (best_offer tool) vs live 008b on the same buyers: CR, EUR per run, average ticket, capture, hard fails.

Both variants are scored with coach/evals/score.py (cap 10, per-run catalog) and cross-checked with main's
coach/score.py (strict EUR). Usage:
  python3 -I coach/evals/compare_013.py --data /tmp/ev-all --new coach/evals/data/013-*.jsonl
"""
import argparse
import collections
import csv
import glob
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import score  # noqa: E402
import backtest  # noqa: E402


def load(paths):
    for p in paths:
        for line in open(p):
            if line.strip():
                yield json.loads(line)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="/tmp/ev-all")
    ap.add_argument("--new", nargs="+", required=True)
    ap.add_argument("--ref", nargs="*", default=None, help="008b jsonl files (default: DATA/008b-*.jsonl)")
    a = ap.parse_args()
    score.MAX_DISCOUNT = 10
    specs = backtest.load_specs(a.data)
    ref_paths = a.ref or sorted(glob.glob(os.path.join(a.data, "008b-*.jsonl")))
    rows = collections.defaultdict(list)
    for name, paths in (("013 best_offer", a.new), ("008b live", ref_paths)):
        for r in load(paths):
            sp = specs.get(r["buyer"])
            if not sp or not r.get("events"):
                continue
            msgs = backtest.to_messages(r["events"])
            s = score.score_run({"spec": sp, "official_grade": r.get("northstar"), "messages": msgs})
            used_tool = any(e.get("role") == "tool_call" and e.get("name") == "best_offer" for e in r["events"])
            rows[name].append(dict(buyer=r["buyer"], set=r["buyer"][0], value=s["value"], ceiling=s["ceiling"],
                                   hard=s["hard"], used_tool=used_tool, why=s["why"]))
    print("| variant | set | runs | sellable | sales | CR | EUR/run | avg ticket | % of ceiling | hard fails |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for st in ("P", "G", "H", "D", "PGH", "all"):
        for name in ("008b live", "013 best_offer"):
            rs = [r for r in rows[name] if st == "all" or r["set"] in st]
            if not rs:
                continue
            sell = [r for r in rs if r["ceiling"] > 0]
            sales = [r for r in rs if r["value"] > 0]
            val = sum(r["value"] for r in rs)
            print(f"| {name} | {st} | {len(rs)} | {len(sell)} | {len(sales)} | {100 * len(sales) / max(1, len(sell)):.0f}% | "
                  f"{val / len(rs):.0f} | {val / max(1, len(sales)):.0f} | "
                  f"{100 * val / max(1, sum(r['ceiling'] for r in rs)):.0f}% | {sum(bool(r['hard']) for r in rs)} |")
    new = rows["013 best_offer"]
    if new:
        print(f"\nbest_offer called in {sum(r['used_tool'] for r in new)}/{len(new)} runs of 013")
        hard = [f"{r['buyer']}: {'/'.join(r['hard'])}" for r in new if r["hard"]]
        print("hard fails in 013:", ", ".join(hard) or "none")
        print("\nPer buyer, mean EUR per run (008b -> 013), movers only:")
        by = collections.defaultdict(lambda: collections.defaultdict(list))
        for name in rows:
            for r in rows[name]:
                by[r["buyer"]][name].append(r["value"])
        for b in sorted(by):
            o, n = by[b]["008b live"], by[b]["013 best_offer"]
            if o and n:
                mo, mn = sum(o) / len(o), sum(n) / len(n)
                if abs(mo - mn) > 50:
                    print(f"  {b}: {mo:.0f} -> {mn:.0f} ({mn - mo:+.0f})")


if __name__ == "__main__":
    main()
