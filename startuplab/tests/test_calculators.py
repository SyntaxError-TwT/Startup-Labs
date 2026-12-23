"""Run with python -m unittest discover -s tests from the skill directory."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.business_evaluator import evaluate
from scripts.financial_calculator import break_even, calculate

BASE = dict(
    currency="USD",
    price="12.50",
    variable_cost="4.25",
    fixed_cost=100,
    units=[10, 20],
    opening_cash=150,
    startup_cost=50,
    receipts=[0, 375],
    capacity=25,
)


class ModelTests(unittest.TestCase):
    def test_delayed_payment(self):
        result = evaluate(BASE)
        self.assertEqual(result["total_revenue"], "375.00")
        self.assertEqual(result["total_operating_profit"], "47.50")
        self.assertEqual(result["months"][0]["closing_cash"], "-42.50")
        self.assertEqual(result["funding_gap"], "42.50")
        self.assertEqual(result["first_negative_month"], 1)
        self.assertEqual(result["ending_cash"], "147.50")
        self.assertEqual(set(result["checks"]), {"cash_shortfall"})

    def test_profitable_but_illiquid(self):
        result = calculate(dict(BASE, receipts=[0, 0]))
        self.assertEqual(result["months"][1]["operating_profit"], "65.00")
        self.assertEqual(result["minimum_cash"], "-227.50")

    def test_immediate_collection(self):
        values = BASE.copy()
        del values["receipts"]
        result = evaluate(values)
        self.assertEqual(result["checks"], {})
        self.assertIsNone(result["first_negative_month"])
        self.assertEqual(result["months"][0]["net_cash_flow"], "-17.50")

    def test_launch_gap_even_after_recovery(self):
        result = calculate(dict(BASE, startup_cost=170, receipts=[125, 250]))
        self.assertEqual(result["first_negative_month"], 0)
        self.assertEqual(result["funding_gap"], "37.50")
        self.assertEqual(result["ending_cash"], "27.50")

    def test_break_even_is_minimal(self):
        for fixed in range(100):
            for contribution in range(1, 51):
                target = break_even(fixed, contribution)
                self.assertGreaterEqual(target * contribution, fixed)
                self.assertLess((target - 1) * contribution, fixed)

    def test_nonpositive_contribution(self):
        for price, issue in [
            (0, "negative_contribution"),
            ("4.25", "zero_contribution"),
        ]:
            result = evaluate(dict(BASE, price=price))
            self.assertIsNone(result["break_even_units"])
            self.assertIn(issue, result["checks"])
            self.assertIn("operating_loss", result["checks"])
            self.assertEqual(
                calculate(dict(BASE, price=price, fixed_cost=0))["break_even_units"], 0
            )

    def test_capacity(self):
        result = evaluate(dict(BASE, capacity=12))
        self.assertEqual(result["break_even_units"], 13)
        self.assertIn("unreachable_break_even", result["checks"])
        self.assertIn("over_capacity", result["checks"])
        self.assertEqual(result["months"][1]["units"], 20)
        self.assertNotIn(
            "unreachable_break_even", evaluate(dict(BASE, capacity=13))["checks"]
        )

    def test_exact_cent_math(self):
        result = calculate(
            dict(
                BASE,
                price="0.30",
                variable_cost="0.20",
                fixed_cost="0.30",
                units=[3, 0],
            )
        )
        self.assertEqual(result["break_even_units"], 3)
        self.assertEqual(result["months"][0]["operating_profit"], "0.00")
        self.assertEqual(result["total_operating_profit"], "-0.30")

    def test_maximum_horizon_and_large_values(self):
        result = evaluate(
            dict(
                BASE,
                units=[10**12] * 120,
                receipts=[0] * 120,
                price="999999999999999.99",
            )
        )
        self.assertEqual(result["total_revenue"], "119999999999999998800000000000.00")

    def test_invalid_input(self):
        for key, items in {
            "price": [True, -1, 0.1, "1.001", "NaN", "1e9", None, "1" * 16],
            "units": [[], [1] * 121, [-1], [True], [1.0], [10**12 + 1], "1"],
            "receipts": [[], None, [0], [0, -1]],
            "capacity": [False, -1],
            "currency": ["usd", "XXXX", 1],
            "unexpected": [1],
        }.items():
            for value in items:
                with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                    evaluate({**BASE, key: value})
        for invalid in ({}, [], None):
            with self.assertRaises(ValueError):
                calculate(invalid)


class CommandTests(unittest.TestCase):
    def test_stdin_and_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample data.json"
            path.write_text(json.dumps(BASE), encoding="utf-8-sig")
            for script, args, expected in [
                ("financial_calculator", [], calculate(BASE)),
                ("business_evaluator", [str(path)], evaluate(BASE)),
            ]:
                process = subprocess.run(
                    [sys.executable, str(ROOT / "scripts" / f"{script}.py"), *args],
                    input=json.dumps(BASE),
                    text=True,
                    capture_output=True,
                    cwd=folder,
                    check=True,
                )
                self.assertEqual(json.loads(process.stdout), expected)

    def test_bad_json(self):
        for raw in [b"{", b'{"price":1,"price":2}', b" " * 65537, b"\xff"]:
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "business_evaluator.py")],
                input=raw,
                capture_output=True,
            )
            self.assertEqual(result.returncode, 2)
            self.assertFalse(result.stdout)
            self.assertNotIn(b"Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
