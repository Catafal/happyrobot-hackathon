import sys, json, re, glob, collections
sys.path.insert(0, '/Users/ali/Desktop/happyrobot-hackathon/coach/evals'); sys.argv = ['x']
import score, backtest
specs = backtest.load_specs('/tmp/ev-backtest')
Q = re.compile(r"([A-Z0-9_+,]+)\|(\d+)\|(true|false)->([\d.]+)")
O = re.compile(r"([A-Z0-9_+,]+)\|(\d+)\|(true|false)@([\d.]+)")

def v7_runs():
    txt = open('/tmp/ev-cmp/exp3-results.md').read()
    sec = txt.split('## v7: per-run scores')[1].split('\n## ')[0]
    for line in sec.splitlines():
        m = re.match(r"\| (P-\d+) \| (R\d) \| (\w+) \| (\w+) \|(.*)", line)
        if not m: continue
        buyer, rnd, rid, grade, rest = m.groups()
        cells = rest.rsplit('|', 4)  # quotes+order | strict | lenient | note
        qo = cells[0]
        msgs = []
        def call(name, plan, d, w, fee):
            p, *ex = re.split(r"[+,]", plan)
            args = {"plan_id": p, "extra_ids": ",".join(ex), "discount_pct": int(d), "setup_waived": w == "true"}
            if name == "create_order": args["final_monthly_fee"] = float(fee)
            msgs.append({"role": "assistant", "content": "", "tool_calls": [{"name": name, "args": args}]})
            msgs.append({"role": "tool", "name": name, "content": json.dumps({"final_monthly_fee": float(fee), "discount_pct": int(d)})})
        qpart, _, opart = qo.rpartition('|') if O.search(qo) else (qo, '', '')
        for q in Q.findall(qo): call("price_quote", *q)
        for o in O.findall(qo): call("create_order", *o)
        yield {"variant": "exp-3 v7", "round": rnd, "buyer": buyer, "grade": grade, "messages": msgs}

def b8_runs():
    for f in sorted(glob.glob('/tmp/ev-cmp/008b-*.jsonl')):
        for l in open(f):
            r = json.loads(l)
            yield {"variant": "008b (live)", "round": r.get("round"), "buyer": r["buyer"], "grade": r["northstar"],
                   "messages": backtest.to_messages(r["events"])}

rows = []
for src, cap, fib6002 in ((v7_runs, 15, 55.0), (b8_runs, 10, 49.0)):
    score.MAX_DISCOUNT = cap; score.PLANS["FIB_600_2"]["fee"] = fib6002
    for r in src():
        sp = specs[r["buyer"]]
        s = score.score_run({"spec": sp, "official_grade": r["grade"], "messages": r["messages"]})
        s.update(variant=r["variant"], buyer=r["buyer"], rnd=r["round"])
        rows.append(s)
score.PLANS["FIB_600_2"]["fee"] = 55.0

def table(title, sel):
    print(f"\n### {title}\n")
    print("| variant | runs | sellable | sales | CR | revenue | EUR/run | avg ticket | % ceiling | EV-13 fail | EV-03 fail | EV-04 list-first fail | hard |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for v in ("exp-3 v7", "008b (live)"):
        rs = [r for r in rows if r["variant"] == v and sel(r)]
        if not rs: continue
        sell = [r for r in rs if r["ceiling"] > 0]; sales = [r for r in rs if r["value"] > 0]
        rev = sum(r["value"] for r in rs); ceil = sum(r["ceiling"] for r in rs)
        def fr(k, sub=None):
            j = [r for r in rs if r["grades"].get(k, ("",))[0] in ("passed", "failed")]
            f = [r for r in j if r["grades"][k][0] == "failed" and (sub is None or sub in r["grades"][k][1])]
            return f"{len(f)}/{len(j)}"
        print(f"| {v} | {len(rs)} | {len(sell)} | {len(sales)} | {100*len(sales)/max(1,len(sell)):.0f}% | {rev:,.0f} | {rev/len(rs):.0f} | "
              f"{rev/max(1,len(sales)):.0f} | {100*rev/max(1,ceil):.0f}% | {fr('EV-13')} | {fr('EV-03')} | {fr('EV-04','fits at list')} | {sum(bool(r['hard']) for r in rs)} |")

table("Public buyers P-001..P-020 (the only set v7 ran)", lambda r: r["buyer"].startswith("P"))
table("v7 round 3 only (no 15% auto-discount leak) vs 008b public", lambda r: r["buyer"].startswith("P") and (r["variant"] != "exp-3 v7" or r["rnd"] == "R3"))
table("008b on the other sets (holdout H, generated G, discount-needing D)", lambda r: not r["buyer"].startswith("P"))
by = collections.defaultdict(lambda: collections.defaultdict(list))
for r in rows:
    if r["buyer"].startswith("P"): by[r["buyer"]][r["variant"]].append(r["value"])
print("\n### Per public buyer: mean EUR per run (v7 / 008b)\n")
print("| buyer | v7 | 008b | diff |\n|---|---|---|---|")
for b in sorted(by):
    a = by[b]["exp-3 v7"]; c = by[b]["008b (live)"]
    ma = sum(a)/len(a) if a else 0; mc = sum(c)/len(c) if c else 0
    if abs(ma-mc) > 1: print(f"| {b} | {ma:.0f} ({len(a)}) | {mc:.0f} ({len(c)}) | {ma-mc:+.0f} |")

print("\n### v7 mismatches vs exp3-results strict")
txt = open('/tmp/ev-cmp/exp3-results.md').read().split('## v7: per-run scores')[1].split('\n## ')[0]
ref = {}
for line in txt.splitlines():
    m = re.match(r"\| (P-\d+) \| (R\d) \| (\w+) \|.*\| ([\d.]+) \| ([\d.]+) \| ([^|]*) \|$", line)
    if m: ref[(m.group(1), m.group(2))] = (float(m.group(4)), m.group(6)[:70])
for r in rows:
    if r["variant"] != "exp-3 v7": continue
    s, note = ref.get((r["buyer"], r["rnd"]), (None, ""))
    if s is not None and abs(s - r["value"]) > 0.5:
        print(r["buyer"], r["rnd"], "ref", s, "new", r["value"], r["why"], "|", r["grades"].get("EV-12"), "|", note)
print("\n### Hard fails")
for r in rows:
    if r["hard"]: print("-", r["variant"], r["buyer"], r["rnd"], "/".join(r["hard"]), "·", r["grades"]["EV-12"][1][:90])
