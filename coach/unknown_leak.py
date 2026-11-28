"""Size the "I don't have that detail" leak from raw run events (no AI judgement).

For every run in the given JSONL files, find agent turns that say the agent doesn't know / can't confirm
something (English + Spanish), tag the topic from the buyer's preceding turn by keyword, and report how
often each topic comes up and the strict sale rate of runs that contain it (score.py decides the sale).
Holdout (H-) runs are counted in aggregates only; their text is never printed.

Usage: python3 coach/unknown_leak.py experiments/data/*.jsonl
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import score  # noqa: E402  (same folder; reuses the deterministic scorer)

# Agent phrases that admit not knowing. Kept narrow so "no other fees" style answers don't match.
UNKNOWN = re.compile(
    r"(don.?t|do not) have (the |that |those |specific |any |more )?(detail|information|info|data|confirmation)"
    r"|can.?t confirm|cannot confirm|not able to confirm|unable to confirm|no (tengo|dispongo)"
    r"|no puedo confirmar|I don.?t know", re.I)

# Topic keywords, checked on the buyer turn just before the admission (first match wins, order matters).
TOPICS = [
    ("upload", r"upload|subida|symmetric|sim[eé]tric"),
    ("router", r"router|modem|m[oó]dem|equipment|equipo"),
    ("ping/latency", r"ping|latenc|lag"),
    ("calls/minutes", r"call|minut|llamad"),
    ("channels/TV content", r"channel|canal|series|football|f[uú]tbol|sport|netflix|on.demand|content"),
    ("coverage/wifi reach", r"coverage|cobertura|reach|room|wall|mesh|wifi|wi-fi|address|domicilio"),
    ("cancel/commitment terms", r"cancel|early|penalt|permanen|commit|contract"),
    ("price guarantee", r"guarantee|increase|go up|subir|change later|future"),
    ("competitor", r"bluewave|competitor|other company"),
]


def topic_of(text):
    for name, pat in TOPICS:
        if re.search(pat, text or "", re.I):
            return name
    return "other"


def main(paths):
    runs = []
    for p in paths:
        for line in open(p):
            line = line.strip()
            if line:
                runs.append(json.loads(line))
    per_topic = defaultdict(lambda: {"runs": 0, "sold": 0, "last": 0, "variants": defaultdict(int)})
    n_runs = n_with = n_sold_with = n_sold_without = 0
    for r in runs:
        if r.get("buyer") not in score.BUYERS or not r.get("events"):
            continue
        if score.BUYERS[r["buyer"]].get("no_need"):
            continue  # correct outcome is no sale; not a conversion case
        n_runs += 1
        sold = score.score_run(r)["strict"] > 0
        prev_user, topics, last_agent_unknown = "", set(), False
        for ev in r["events"]:
            if ev["role"] == "user":
                prev_user = ev.get("text", "")
            elif ev["role"] == "assistant" and ev.get("text"):
                hit = bool(UNKNOWN.search(ev["text"]))
                if hit:
                    topics.add(topic_of(prev_user))
                last_agent_unknown = hit
        if topics:
            n_with += 1
            n_sold_with += sold
            for t in topics:
                d = per_topic[t]
                d["runs"] += 1
                d["sold"] += sold
                d["variants"][r.get("variant", "?")] += 1
        else:
            n_sold_without += sold
    print(f"sellable runs: {n_runs} | with an 'unknown' turn: {n_with} "
          f"(sale rate {n_sold_with / max(n_with, 1):.0%}) | without: {n_runs - n_with} "
          f"(sale rate {n_sold_without / max(n_runs - n_with, 1):.0%})")
    print("| topic | runs | sold | sale rate |\n|---|---:|---:|---:|")
    for t, d in sorted(per_topic.items(), key=lambda x: -x[1]["runs"]):
        print(f"| {t} | {d['runs']} | {d['sold']} | {d['sold'] / d['runs']:.0%} |")


if __name__ == "__main__":
    main(sys.argv[1:])
