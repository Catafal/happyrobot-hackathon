"""Mechanical extraction + integrity check for run JSONL (no AI judgement).

Why: hand-built event lists can carry copy errors that silently change a strict score
(006 retro: one extractor retyped 27 transcripts by hand). Code does the conversion,
and every price_quote result is re-priced from its own arguments to catch typos.

convert: raw `view_run` (action "node") JSON -> one JSONL line, following coach/EXTRACT.md
  python3 coach/extract.py convert RAW.json --meta '{"variant":"006","buyer":"P-001","round":"F1",
      "scenario_run_id":"...","target_run_id":"...","commit_id":"...","northstar":"passed"}' >> out.jsonl
check: verify JSONL files; exit code 1 if any problem
  python3 coach/extract.py check experiments/data/006-*.jsonl
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import score  # noqa: E402


def _args(call):
    """Tool-call args: the `args` object, or the JSON string in function.arguments when args is empty."""
    args = call.get("args") or {}
    if not args and call.get("function", {}).get("arguments"):
        args = json.loads(call["function"]["arguments"])
    return args


def convert(raw, meta):
    """Turn a view_run node result into one run line. Tool results are named by the call they answer, in order."""
    messages = raw.get("transcript", raw)["messages"]
    events, pending = [], []
    for m in messages:
        role = m.get("role")
        if role == "assistant":
            if m.get("content"):
                events.append({"role": "assistant", "text": m["content"]})
            for c in m.get("tool_calls") or []:
                events.append({"role": "tool_call", "name": c["name"], "args": _args(c)})
                pending.append(c["name"])
        elif role == "user":
            events.append({"role": "user", "text": m.get("content", "")})
        elif role == "tool":
            name = pending.pop(0) if pending else "unknown"
            _s = json.loads(m["content"])["steps"]; output = _s[0]["output"] if _s else []
            rows = "catalog" if name == "get_catalog" else (output.get("rows", output) if name == "price_quote" else output)
            events.append({"role": "tool_result", "name": name, "rows": rows})
        elif role == "event":
            events.append({"role": "event", "text": m.get("content", "")})
    return {**meta, "events": events}


def check_run(run):
    """Return a list of problems: each price_quote result must equal score.price() of its own args."""
    problems, last_call = [], None
    fees = score.plan_fees(run.get("events", []))  # catalog change: price each run at the fees it saw
    for e in run.get("events", []):
        if e["role"] == "tool_call":
            last_call = e
        elif e["role"] == "tool_result":
            if not last_call or last_call["name"] != e["name"]:
                problems.append(f"{e['name']} result without a matching call")
            elif e["name"] == "price_quote" and isinstance(e["rows"], list) and e["rows"]:
                a, row = last_call["args"], e["rows"][0]
                pid = str(a.get("plan_id", "")).upper()
                if pid in score.PLANS:
                    fee, setup, _ = score.price(pid, score.parse_extras(a.get("extra_ids")),
                                                score.parse_discount(a.get("discount_pct")), score.parse_bool(a.get("setup_waived")), fees)
                    if abs(fee - float(row.get("final_monthly_fee", -1))) > 0.005 or setup != float(row.get("setup_fee_due", setup)):
                        problems.append(f"price_quote {a} -> copied {row.get('final_monthly_fee')}/{row.get('setup_fee_due')}, recomputed {fee}/{setup}")
    if not run.get("events"):
        problems.append("no events")
    return problems


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("convert"); c.add_argument("raw"); c.add_argument("--meta", required=True)
    k = sub.add_parser("check"); k.add_argument("paths", nargs="+")
    a = ap.parse_args()
    if a.cmd == "convert":
        line = convert(json.loads(Path(a.raw).read_text()), json.loads(a.meta))
        for p in check_run(line):
            print(f"WARNING {line.get('buyer')}: {p}", file=sys.stderr)
        print(json.dumps(line, ensure_ascii=False))
        return 0
    bad = 0
    for path in a.paths:
        for i, l in enumerate(open(path), 1):
            if not l.strip():
                continue
            run = json.loads(l)
            for p in check_run(run):
                bad += 1
                print(f"{path}:{i} {run.get('buyer')} {run.get('round')}: {p}")
    print(f"{bad} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
