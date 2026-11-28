"""Check each run against its buyer's own "you buy only if" contract (no AI judgement).

The organizers' SCORE P- buyer prompts (experiments/data/off-scorer-specs.json) list the exact conditions
under which each simulated buyer buys or hangs up. This script parses which conditions apply to each buyer
and tests them mechanically on the raw run events, then reports the first clause that broke and its turn.

Clauses (only the ones the buyer's spec contains are checked, except the always-on ones):
  who_why       first agent turn names Nimbus and why it calls       (spec: "first turn ... who")
  needs_first   agent asks a question before the first price_quote   (spec: "asks what you ... before offering")
  max_sent      no agent turn longer than N sentences                (spec: "more than N sentences")
  no_push_twice agent asks for the sale at most once after a "no"     (spec: "pushes twice")
  objection     no "don't have details" dodge on the turn answering the competitor line (spec: "concrete argument")
  asks_decision agent explicitly asks for the decision               (spec: "asks for your decision")
  always-on:    order_after_yes (Northstar), one_order, order=last quote, covers needs, in budget (score.py)

Usage: python3 coach/contract_check.py [--specs experiments/data/off-scorer-specs.json] runs.jsonl ...
Output: one TSV row per run on stdout, then a clause-failure count per file.
"""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import score  # noqa: E402  (deterministic scorer, same folder)
from unknown_leak import UNKNOWN  # noqa: E402  (shared "I don't have that detail" regex)

ASK = re.compile(r"(would you like|shall i|should i|do you want|want me to|like to (go ahead|proceed|take)|"
                 r"ready to|can i (set|activate)|proceed|go ahead)[^?]*\?", re.I)
NO = re.compile(r"^\W*(no\b|nope|not (interested|ready|now|yet)|i.?ll pass|thanks anyway)", re.I)
COMPETITOR = re.compile(r"bluewave|cheaper|competitor|another (company|provider)", re.I)


def spec_clauses(prompt):
    """Return {clause: param} for the conditions this buyer's spec states."""
    c = {}
    if re.search(r"first turn", prompt, re.I):
        c["who_why"] = True
    if re.search(r"asks? what you .{0,40}before offering", prompt, re.I):
        c["needs_first"] = True
    m = re.search(r"more than (\d+) sentences", prompt, re.I)
    if m:
        c["max_sent"] = int(m.group(1))
    if re.search(r"pushes twice", prompt, re.I):
        c["no_push_twice"] = True
    if re.search(r"concrete argument", prompt, re.I):
        c["objection"] = True
    if re.search(r"asks for your decision", prompt, re.I):
        c["asks_decision"] = True
    return c


def sentences(text):
    """Count sentences: terminators followed by space/end, ignoring decimals like 66.60."""
    return max(1, len(re.findall(r"[.!?](?=\s|$)", text.strip())))


def check_run(run, clauses):
    """Return (scores dict, list of (clause, agent_turn) failures in turn order)."""
    s = score.score_run(run)
    fails, turn, quoted, asked_q, after_no, pushes, prev_user = [], 0, False, False, False, 0, ""
    for ev in run["events"]:
        if ev["role"] == "tool_call" and ev.get("name") == "price_quote" and not quoted:
            quoted = True
            if clauses.get("needs_first") and not asked_q:
                fails.append(("needs_first", turn))
        elif ev["role"] == "user":
            prev_user = ev.get("text", "")
            if NO.search(prev_user):
                after_no = True
        elif ev["role"] == "assistant" and ev.get("text"):
            turn += 1
            t = ev["text"]
            if "?" in t:
                asked_q = True
            if turn == 1 and clauses.get("who_why") and not (
                    re.search(r"nimbus", t, re.I) and re.search(r"calling|left your number|website", t, re.I)):
                fails.append(("who_why", turn))
            if "max_sent" in clauses and sentences(t) > clauses["max_sent"]:
                fails.append((f"max_sent>{clauses['max_sent']}", turn))
            if after_no and ASK.search(t):
                pushes += 1
                if pushes == 2 and clauses.get("no_push_twice"):
                    fails.append(("push_twice", turn))
            if clauses.get("objection") and COMPETITOR.search(prev_user) and UNKNOWN.search(t):
                fails.append(("objection_dodge", turn))
    if clauses.get("asks_decision") and not any(
            e["role"] == "assistant" and ASK.search(e.get("text") or "") for e in run["events"]):
        fails.append(("no_decision_ask", turn))
    # Always-on order rules, attributed to the end of the call.
    if s["n_orders"] and s["northstar"] != "passed":
        fails.append(("order_before_yes", turn))
    if s["n_orders"] > 1:
        fails.append(("two_orders", turn))
    if s["n_orders"] == 1 and s["covers"] is False:
        fails.append(("order_not_covering", turn))
    if s["n_orders"] == 1 and s["in_budget"] is False:
        fails.append(("order_over_budget", turn))
    if s["n_orders"] == 1 and s["order_eq_last_quote"] is False:
        fails.append(("order_ne_quote", turn))
    return s, fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--specs", default="experiments/data/off-scorer-specs.json")
    ap.add_argument("files", nargs="+")
    a = ap.parse_args()
    specs = {re.search(r"P-\d{3}", d["name"]).group(0): spec_clauses(d["prompt"])
             for d in json.loads(Path(a.specs).read_text())}
    print("file\tbuyer\trun\tstrict\tturns\tunknown_turns\tclauses\tfirst_break\tall_breaks")
    for f in a.files:
        counts, sold = Counter(), 0
        for run in score.load([f]):
            cl = specs.get(run["buyer"], {})
            s, fails = check_run(run, cl)
            n_turns = sum(1 for e in run["events"] if e["role"] == "assistant" and e.get("text"))
            unk = sum(1 for e in run["events"] if e["role"] == "assistant" and UNKNOWN.search(e.get("text") or ""))
            first = f"{fails[0][0]}@t{fails[0][1]}" if fails else "-"
            counts.update({c for c, _ in fails})
            sold += s["strict"] > 0
            print(f"{Path(f).stem}\t{run['buyer']}\t{s['run']}\t{s['strict']:g}\t{n_turns}\t{unk}\t"
                  f"{','.join(cl)}\t{first}\t{';'.join(f'{c}@t{t}' for c, t in fails)}")
        print(f"# {Path(f).stem}: sold {sold}, clause breaks {dict(counts)}", file=sys.stderr)


if __name__ == "__main__":
    main()
