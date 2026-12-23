"""Regression tests for pricing, margins and sensitivity analysis."""

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.compare_scenarios import compare
from scripts.financial_calculator import calculate, percentage


class ScenarioTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(
            (ROOT / "assets/comparison.json").read_text(encoding="utf-8")
        )
        self.base, self.other = self.data["scenarios"].values()

    def test_example_tradeoff(self):
        base, other = compare(self.data)["scenarios"].values()
        self.assertEqual(base["total_operating_profit_change"], "0.00")
        self.assertEqual(other["total_operating_profit_change"], "-0.25")
        self.assertEqual(other["funding_gap_change"], "-8.50")
        self.assertEqual(other["changed_inputs"], ["price", "receipts", "units"])

    def test_weighted_margin_and_price_floor(self):
        result = calculate(self.base)
        self.assertEqual(result["contribution_margin_pct"], "66.00")
        self.assertEqual(result["operating_margin_pct"], "12.67")
        self.assertEqual(result["months"][0]["break_even_price"], "14.25")
        self.assertEqual(
            calculate(self.other)["months"][1]["break_even_price"], "10.92"
        )
        self.assertEqual(result["months"][1]["opening_cash"], "-42.50")
        self.assertEqual(result["months"][1]["cash_spent"], "185.00")

    def test_zero_denominators(self):
        result = calculate(dict(self.base, price=0, units=[0, 0]))
        self.assertIsNone(result["contribution_margin_pct"])
        self.assertIsNone(result["operating_margin_pct"])
        self.assertIsNone(result["months"][0]["break_even_price"])

    def test_signed_rounding(self):
        self.assertEqual(percentage(-1, 32), "-3.13")
        self.assertEqual(percentage(1, 32), "3.13")

    def test_reject_mismatch(self):
        for changes in (
            dict(currency="EUR"),
            dict(units=[5], receipts=[0]),
            dict(price=-2),
        ):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                compare(
                    dict(
                        baseline="a",
                        scenarios=dict(a=self.base, b={**self.other, **changes}),
                    )
                )

    def test_invalid_envelope(self):
        for invalid in (
            None,
            {},
            dict(self.data, baseline="missing"),
            dict(self.data, scenarios={"a": self.base}),
            dict(self.data, extra=True),
        ):
            with self.assertRaises(ValueError):
                compare(invalid)

    def test_large_delta_keeps_cents(self):
        self.other.update(
            price="999999999999999.99", units=[10**12, 10**12], variable_cost=0
        )
        row = compare(self.data)["scenarios"]["Higher price, fewer sales"]
        self.assertEqual(
            row["total_operating_profit_change"], "1999999999999999979999999752.50"
        )

    def test_capacity_warning_survives_comparison(self):
        self.other["capacity"] = 1
        self.assertIn(
            "over_capacity",
            compare(self.data)["scenarios"]["Higher price, fewer sales"]["checks"],
        )
