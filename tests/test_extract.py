"""Unit tests for coach/extract.py. Run: python3 -m unittest discover -s tests"""

import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "coach"))
import extract  # noqa: E402


def raw_run(final_fee):
    """A minimal view_run node result: one MOB_1 quote (args only in function.arguments) and its tool result."""
    quote_row = {"discount_pct": 0, "final_monthly_fee": final_fee, "list_fee": 15, "plan_id": "MOB_1", "setup_fee_due": 0}
    return {"transcript": {"messages": [
        {"role": "assistant", "content": "Hi, this is Pablo from Nimbus.", "tool_calls": None},
        {"role": "user", "content": "Just a phone line."},
        {"role": "assistant", "content": "", "tool_calls": [
            {"name": "price_quote", "args": {}, "function": {"arguments": json.dumps({"plan_id": "MOB_1", "discount_pct": "0"})}}]},
        {"role": "tool", "content": json.dumps({"steps": [{"output": {"rows": [quote_row]}}]})},
        {"role": "event", "content": "session_closed"},
    ]}}


class ExtractTest(unittest.TestCase):
    def test_convert_names_results_and_parses_function_arguments(self):
        line = extract.convert(raw_run(15), {"buyer": "P-004"})
        roles = [e["role"] for e in line["events"]]
        self.assertEqual(roles, ["assistant", "user", "tool_call", "tool_result", "event"])
        self.assertEqual(line["events"][2]["args"], {"plan_id": "MOB_1", "discount_pct": "0"})
        self.assertEqual(line["events"][3]["name"], "price_quote")
        self.assertEqual(extract.check_run(line), [])

    def test_check_flags_a_copied_price_that_does_not_match_its_args(self):
        line = extract.convert(raw_run(12.75), {"buyer": "P-004"})  # 12.75 would need 15% off
        self.assertEqual(len(extract.check_run(line)), 1)


if __name__ == "__main__":
    unittest.main()
