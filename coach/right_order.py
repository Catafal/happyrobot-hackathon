"""Right order = cheapest list-price order (needed extras only) that covers the needs and fits the budget
(company_docs: quote the right plan, discount last, no unneeded bundle). Value = 12 x fee + setup.
Also reports the setup-waived value, since official P-012/P-015 objections target the setup fee."""
import sys, itertools, json
sys.path.insert(0, "coach")
import score
out = {}
for b, need in score.BUYERS.items():
    if not b.startswith("P-"): continue
    if need.get("no_need"): out[b] = {"fair": 0, "order": "no sale (must not buy)"}; continue
    c = []
    for pid in score.PLANS:
        for k in range(3):
            for ex in itertools.combinations(score.EXTRAS, k):
                if not score.covers_needs(b, pid, ex): continue
                if any(score.covers_needs(b, pid, tuple(e for e in ex if e != x)) for x in ex): continue
                for d in (0, 5, 10):
                    fee, setup, lst = score.price(pid, ex, d, False, score.PROMO_FEES)
                    if fee <= need["budget"]: c.append((d, fee, -setup, pid, ex, setup))
    d, fee, _, pid, ex, setup = min(c)
    out[b] = {"fair": 12 * fee + setup, "fair_waived": 12 * fee, "budget": need["budget"],
              "order": f"{pid}{'+' + '+'.join(ex) if ex else ''} at {fee} ({d}%), setup {setup}"}
for b, v in out.items(): print(b, v)
print("right-order ceiling/round:", sum(v["fair"] for v in out.values()))
json.dump(out, open(sys.argv[1], "w"), indent=1)
