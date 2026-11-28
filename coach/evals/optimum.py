"""Optimum per round under today's rules (FIB_600_2 49, cap 10) vs live 008b and best observed per buyer. Data: /tmp/ev-all (see backtest.py)."""
import sys, json, glob, collections
sys.path.insert(0, '/Users/ali/Desktop/happyrobot-hackathon/coach/evals'); sys.argv = ['x']
import score, backtest
specs = backtest.load_specs('/tmp/ev-all')
score.PLANS["FIB_600_2"]["fee"] = 49.0; score.MAX_DISCOUNT = 10
ceil = {b: score.oracle(sp) for b, sp in specs.items()}
obs = collections.defaultdict(lambda: collections.defaultdict(list)); live = collections.defaultdict(list)
for f in glob.glob('/tmp/ev-all/*.jsonl'):
    for l in open(f):
        r = json.loads(l); sp = specs.get(r['buyer'])
        if not sp: continue
        s = score.score_run({'spec': sp, 'official_grade': r['northstar'], 'messages': backtest.to_messages(r['events'])})
        obs[r['buyer']][r['variant']].append(s['value'])
        if r['variant'] in ('008b', '008bref'): live[r['buyer']].append(s['value'])
print(f"| set | buyers | optimum/round | 008b live/round | % of optimum | best seen per buyer/round |\n|---|---|---|---|---|---|")
tot = [0, 0, 0]
nb = 0
for st in 'PHGDB':
    bs = sorted(b for b in specs if b.startswith(st))
    c = sum(ceil[b]['value'] for b in bs); lv = sum(sum(live[b])/len(live[b]) for b in bs if live[b])
    best = sum(max((sum(v)/len(v) for v in obs[b].values()), default=0) for b in bs)
    tot = [tot[0]+c, tot[1]+lv, tot[2]+best]; nb += len(bs)
    print(f"| {st} | {len(bs)} | {c:,.0f} | {lv:,.0f} | {100*lv/c if c else 0:.0f}% | {best:,.0f} |")
print(f"| all | {nb} | {tot[0]:,.0f} | {tot[1]:,.0f} | {100*tot[1]/tot[0]:.0f}% | {tot[2]:,.0f} |")
print("\nPublic gap per buyer (optimum - 008b mean):")
gaps = sorted(((ceil[b]['value'] - (sum(live[b])/len(live[b]) if live[b] else 0)), b) for b in specs if b.startswith('P'))
for g, b in reversed(gaps):
    o = ceil[b]['offer']
    if g > 1: print(f"  {b}: +{g:.0f}  optimum {o['plan']}+{','.join(o['extras']) or '-'} -{o['discount']}% @{o['fee']}{' (setup waived)' if o['setup_waived'] else ''}")
