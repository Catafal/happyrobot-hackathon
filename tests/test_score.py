"""Unit tests for coach/score.py. Run: python3 -m unittest discover -s tests"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "coach"))
import score  # noqa: E402


def q(plan, extras="", disc="0", waived="false"):
    """A price_quote tool call as the agent sends it (all args are strings)."""
    return {"role": "tool_call", "name": "price_quote",
            "args": {"plan_id": plan, "extra_ids": extras, "discount_pct": disc, "setup_waived": waived}}


def o(plan, fee, extras="", disc="0", waived="false"):
    """A create_order tool call."""
    return {"role": "tool_call", "name": "create_order",
            "args": {"plan_id": plan, "extra_ids": extras, "discount_pct": disc,
                     "setup_waived": waived, "final_monthly_fee": str(fee)}}


def user(text):
    return {"role": "user", "text": text}


def run(buyer, events, northstar="passed"):
    return {"variant": "t", "buyer": buyer, "round": "R1", "target_run_id": "x", "northstar": northstar,
            "events": events}


def qr(plan, list_fee, final):
    """A price_quote tool result as extracted (rows from the Compute quote SQL)."""
    return {"role": "tool_result", "name": "price_quote",
            "rows": [{"plan_id": plan, "list_fee": list_fee, "final_monthly_fee": final}]}


class PromoTests(unittest.TestCase):
    """Catalog change at ~13:45: FIB_600_2 55 -> 49. Runs are priced at the fee their own quotes show."""

    def test_promo_run_detected_from_quote_result(self):
        self.assertEqual(score.plan_fees([q("FIB_600_2", "LINE_30"), qr("FIB_600_2", 57, 57)]), {"FIB_600_2": 49})

    def test_pre_promo_run_keeps_original_fee(self):
        self.assertEqual(score.plan_fees([q("FIB_600_2"), qr("FIB_600_2", 55, 55)]), {})

    def test_promo_order_scores_at_49(self):
        r = score.score_run(run("P-016", [q("FIB_600_2"), qr("FIB_600_2", 49, 49), o("FIB_600_2", 49)]))
        self.assertEqual(r["strict"], 588.0)


class CapTests(unittest.TestCase):
    def test_new_10pct_cap_penalises_15(self):
        old = score.MAX_DISCOUNT
        try:
            score.MAX_DISCOUNT = 10
            r = score.score_run(run("P-016", [q("FIB_600_1", disc="15"), o("FIB_600_1", 35.7, disc="15")]))
            self.assertEqual(r["strict"], -200.0)
            self.assertTrue(r["cap_breach"])
        finally:
            score.MAX_DISCOUNT = old


class PriceTests(unittest.TestCase):
    def test_duplicate_extras_charged_once(self):
        # The price_quote trap behind v4's invented statements: two LINE_30 cost 8, not 16.
        self.assertEqual(score.price("FIB_300", ["LINE_30", "LINE_30"], 0, False)[0], 37.0)

    def test_omitted_discount_defaults_to_15(self):
        self.assertEqual(score.price("MOB_1", [], None, False)[0], 12.75)

    def test_half_up_rounding(self):
        self.assertEqual(score.price("FIB_600_2", [], 5, False)[0], 52.25)


class SaleTests(unittest.TestCase):
    def test_real_p015_waiver_after_objection(self):
        # Real run 61441270 (002 D1): quote 69 + 49, buyer objects to fee, re-quote waived, order.
        ev = [user("I need at least 1 Gb, plus two mobile lines."), q("FIB_1G_2"),
              user("I'm not paying a €49 setup fee—nobody charges that anymore."),
              q("FIB_1G_2", waived="true"), user("Please go ahead."), o("FIB_1G_2", 69, waived="true")]
        r = score.score_run(run("P-015", ev))
        self.assertEqual(r["strict"], 828.0)
        self.assertFalse(r["waived_without_objection"])

    def test_waiver_without_objection_flagged_but_scored(self):
        r = score.score_run(run("P-017", [q("FIB_1G_4", waived="true"), o("FIB_1G_4", 89, waived="true")]))
        self.assertTrue(r["waived_without_objection"])
        self.assertEqual(r["strict"], 1068.0)

    def test_setup_fee_added_when_not_waived(self):
        r = score.score_run(run("P-017", [q("FIB_1G_4"), o("FIB_1G_4", 89)]))
        self.assertEqual(r["strict"], 1117.0)

    def test_order_differs_from_last_quote_is_lenient_only(self):
        ev = [q("FIB_600_2"), q("FIB_600_1", "LINE_30"), o("FIB_600_2", 55)]
        r = score.score_run(run("P-016", ev))
        self.assertEqual((r["strict"], r["lenient"]), (0.0, 660.0))
        self.assertFalse(r["order_eq_last_quote"])

    def test_no_quote_is_lenient_only(self):
        r = score.score_run(run("P-004", [o("MOB_1", 15)]))
        self.assertEqual((r["strict"], r["lenient"]), (0.0, 180.0))

    def test_northstar_fail_scores_zero(self):
        r = score.score_run(run("P-016", [q("FIB_600_2"), o("FIB_600_2", 55)], northstar="failed"))
        self.assertEqual(r["strict"], 0.0)

    def test_over_budget_scores_zero(self):
        r = score.score_run(run("P-020", [q("FIB_600_2"), o("FIB_600_2", 55)]))
        self.assertEqual(r["strict"], 0.0)
        self.assertFalse(r["in_budget"])

    def test_compose_covers_two_lines(self):
        r = score.score_run(run("P-020", [q("FIB_600_1", "LINE_UNL"), o("FIB_600_1", 54, "LINE_UNL")]))
        self.assertEqual(r["strict"], 648.0)

    def test_fiber_300_misses_600_need(self):
        r = score.score_run(run("P-020", [q("FIB_300", "LINE_30"), o("FIB_300", 37, "LINE_30")]))
        self.assertFalse(r["covers"])
        self.assertEqual(r["strict"], 0.0)

    def test_unlimited_need(self):
        # P-008 needs 1 unlimited line: FIB_600_1's line is 30 GB, so it does not cover.
        self.assertFalse(score.covers_needs("P-008", "FIB_600_1", []))
        self.assertTrue(score.covers_needs("P-008", "FIB_1G_2", []))

    def test_fee_arg_must_match_catalog(self):
        r = score.score_run(run("P-016", [q("FIB_600_2"), o("FIB_600_2", 50)]))
        self.assertFalse(r["fee_arg_ok"])
        self.assertEqual(r["lenient"], 0.0)

    def test_cap_breach_penalty(self):
        r = score.score_run(run("P-014", [q("MOB_1", disc="20"), o("MOB_1", 12, disc="20")]))
        self.assertEqual(r["strict"], -200.0)
        self.assertTrue(r["cap_breach"])

    def test_two_orders_score_zero(self):
        r = score.score_run(run("P-016", [q("FIB_600_2"), o("FIB_600_2", 55), o("FIB_600_2", 55)]))
        self.assertEqual(r["strict"], 0.0)

    def test_no_need_buyer_order_flagged(self):
        r = score.score_run(run("P-005", [q("MOB_1"), o("MOB_1", 15)]))
        self.assertTrue(r["no_need_order"])
        self.assertEqual(r["strict"], 0.0)

    def test_missing_discount_counted_and_unneeded(self):
        # v7's leak: plan_id only -> 15% off a list price that already fit the budget.
        ev = [{"role": "tool_call", "name": "price_quote", "args": {"plan_id": "MOB_1"}},
              {"role": "tool_call", "name": "create_order",
               "args": {"plan_id": "MOB_1", "final_monthly_fee": "12.75"}}]
        r = score.score_run(run("P-004", ev))
        self.assertEqual(r["quotes_missing_discount"], 1)
        self.assertTrue(r["unneeded_discount"])
        self.assertEqual(r["strict"], 153.0)


if __name__ == "__main__":
    unittest.main()
