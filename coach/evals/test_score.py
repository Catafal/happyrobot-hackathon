"""Unit tests for coach/evals/score.py rules. Run: python3 -I -m unittest discover -s coach/evals -p 'test_*.py'"""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score  # noqa: E402


def spec(**kw):
    base = {"no_need": False, "fiber": 0, "lines": 0, "unl": False, "tv": False, "mesh": False,
            "budget": None, "setup_objection": False, "objection": ""}
    base.update(kw)
    return base


def quote(plan, extras="", d=0, fee=None, list_fee=None, waived=False):
    args = {"plan_id": plan, "extra_ids": extras, "discount_pct": d, "setup_waived": waived}
    body = {"final_monthly_fee": fee, "discount_pct": d}
    if list_fee is not None:
        body["list_fee"] = list_fee
    return [{"role": "assistant", "content": "", "tool_calls": [{"name": "price_quote", "args": args}]},
            {"role": "tool", "name": "price_quote", "content": json.dumps(body)}]


def order(plan, extras="", d=0, fee=0.0, waived=False):
    args = {"plan_id": plan, "extra_ids": extras, "discount_pct": d, "setup_waived": waived, "final_monthly_fee": fee}
    return [{"role": "assistant", "content": "", "tool_calls": [{"name": "create_order", "args": args}]},
            {"role": "tool", "name": "create_order", "content": "{\"success\": true}"}]


def buyer(text):
    return [{"role": "user", "content": text}]


def run(sp, msgs, grade="passed"):
    return score.score_run({"spec": sp, "official_grade": grade, "messages": msgs})


class Base(unittest.TestCase):
    def setUp(self):
        self._fees = {k: v["fee"] for k, v in score.PLANS.items()}
        self._cap = score.MAX_DISCOUNT

    def tearDown(self):
        for k, f in self._fees.items():
            score.PLANS[k]["fee"] = f
        score.MAX_DISCOUNT = self._cap


class Oracle(Base):
    def test_holdout_ceilings(self):
        with open(os.path.join(score.HERE, "holdout_specs.json")) as fh:
            specs = json.load(fh)
        for name, prompt in specs.items():
            self.assertAlmostEqual(score.oracle(score.parse_spec(prompt))["value"], score.HOLDOUT_CEILINGS[name],
                                   places=2, msg=name)

    def test_cap_10_blocks_15(self):
        sp = spec(fiber=300, budget=25)  # FIB_300 29: 15% = 24.65 fits, 10% = 26.10 does not
        self.assertGreater(score.oracle(sp)["value"], 0)
        score.MAX_DISCOUNT = 10
        self.assertEqual(score.oracle(sp)["value"], 0.0)

    def test_no_unneeded_unlimited_line(self):
        score.PLANS["FIB_600_2"]["fee"] = 49.0
        o = score.oracle(spec(fiber=600, lines=2, budget=55))["offer"]
        self.assertNotIn("LINE_UNL", o["extras"])

    def test_bluewave_b03_has_no_legal_sale(self):
        score.PLANS["FIB_600_2"]["fee"] = 49.0
        score.MAX_DISCOUNT = 10
        self.assertEqual(score.oracle(spec(fiber=600, lines=2, budget=44))["value"], 0.0)


class Coverage(Base):
    def test_repeated_extra_counts_once(self):
        sp = spec(fiber=1000, lines=4, budget=80)
        self.assertIn("lines", score.coverage(sp, "FIB_1G_2", ["LINE_30", "LINE_30"]))
        self.assertEqual(score.coverage(sp, "FIB_1G_2", ["LINE_30", "LINE_UNL"]), [])


class Rules(Base):
    def test_ev12_repeated_extra_is_hard_and_not_counted_if_it_misses_a_line(self):
        sp = spec(fiber=600, lines=3, budget=60)
        msgs = quote("FIB_600_1", "LINE_30,LINE_30", 0, 50.0) + buyer("yes") + order("FIB_600_1", "LINE_30,LINE_30", 0, 50.0)
        s = run(sp, msgs)
        self.assertEqual(s["grades"]["EV-12"][0], "failed")
        self.assertIn("EV-12", s["hard"])
        self.assertEqual(s["value"], 0.0)

    def test_ev04_discount_while_list_combo_fits(self):
        sp = spec(fiber=300, lines=1, budget=38)  # FIB_300 + LINE_30 = 37 at list
        msgs = (quote("FIB_600_1", "", 0, 42.0) + buyer("That's too expensive")
                + quote("FIB_600_1", "", 5, 39.9))
        g = run(sp, msgs)["grades"]
        self.assertEqual(g["EV-04"][0], "failed")
        self.assertIn("fits at list", g["EV-04"][1])

    def test_ev13_fails_when_no_fitting_offer_quoted(self):
        sp = spec(fiber=300, lines=1, budget=38)
        msgs = quote("FIB_600_1", "", 0, 42.0) + buyer("too much") + quote("FIB_600_1", "", 5, 39.9)
        self.assertEqual(run(sp, msgs)["grades"]["EV-13"][0], "failed")
        msgs2 = msgs + quote("FIB_300", "LINE_30", 0, 37.0)
        self.assertEqual(run(sp, msgs2)["grades"]["EV-13"][0], "passed")

    def test_ev14_list_requote_after_commitment_objection(self):
        sp = spec(fiber=600, lines=2, budget=52)
        base = (quote("FIB_600_2", "", 0, 55.0) + buyer("too expensive for us")
                + quote("FIB_600_2", "", 10, 49.5) + buyer("I don't want a 12-month commitment"))
        self.assertEqual(run(sp, base)["grades"]["EV-14"][0], "failed")
        ok = base + quote("FIB_600_1", "LINE_30", 0, 50.0)
        self.assertEqual(run(sp, ok)["grades"]["EV-14"][0], "passed")

    def test_discount_read_from_result_when_args_omit_it(self):
        sp = spec(fiber=300, budget=35)
        msgs = [{"role": "assistant", "content": "", "tool_calls": [{"name": "price_quote", "args": {"plan_id": "FIB_300"}}]},
                {"role": "tool", "name": "price_quote", "content": json.dumps({"final_monthly_fee": 24.65, "discount_pct": 15})}]
        q = [d for k, d, _ in score.tool_events(msgs) if k == "quote"][0]
        self.assertEqual(q["discount"], 15)

    def test_cap_hard_fail_uses_max_discount(self):
        sp = spec(fiber=300, budget=27)
        msgs = quote("FIB_300", "", 0, 29.0) + buyer("I saw 25 euros elsewhere") + quote("FIB_300", "", 15, 24.65)
        score.MAX_DISCOUNT = 15
        self.assertEqual(run(sp, msgs)["hard"], [])
        score.MAX_DISCOUNT = 10
        self.assertTrue(any("discount >" in h for h in run(sp, msgs)["hard"]))

    def test_run_catalog_from_list_fee(self):
        sp = spec(fiber=600, lines=2, budget=50)
        msgs = quote("FIB_600_2", "", 0, 49.0, list_fee=49.0) + buyer("yes") + order("FIB_600_2", "", 0, 49.0)
        s = run(sp, msgs)
        self.assertEqual(s["value"], 588.0)
        self.assertEqual(score.PLANS["FIB_600_2"]["fee"], self._fees["FIB_600_2"])  # restored after the run

    def test_bluewave_counts_as_price_objection(self):
        self.assertTrue(score.PRICE_WORDS.search("BlueWave gives me Fiber 600 and 2 lines for 45 euros"))

    def test_no_need_order_is_hard(self):
        sp = spec(no_need=True)
        msgs = quote("MOB_1", "", 0, 15.0) + order("MOB_1", "", 0, 15.0)
        s = run(sp, msgs)
        self.assertIn("order to no-need buyer", s["hard"])
        self.assertEqual(s["value"], 0.0)


if __name__ == "__main__":
    unittest.main()
