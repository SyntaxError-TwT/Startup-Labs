"""Single-product operating model. All internal monetary arithmetic uses cents."""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Callable

Record = dict[str, Any]


def cents(value: object, field: str) -> int:
    """Parse nonnegative amounts without rounding or accepting binary floats."""
    if not isinstance(value, (str, int)) or not re.fullmatch(
        r"[0-9]{1,15}(?:\.[0-9]{1,2})?", str(value)
    ):
        raise ValueError(
            f"{field} requires a nonnegative amount with up to two decimals"
        )
    whole, _, fraction = str(value).partition(".")
    return 100 * int(whole) + int(fraction.ljust(2, "0"))


def money(amount: int) -> str:
    """Format signed cents as a decimal string."""
    whole, fraction = divmod(abs(amount), 100)
    return f"{'-' if amount < 0 else ''}{whole}.{fraction:02d}"


def quantity(value: object, field: str) -> int:
    if type(value) is not int or not 0 <= value <= 10**12:
        raise ValueError(f"{field} requires an integer from 0 to 10^12")
    return value


def break_even(fixed: int, contribution: int) -> int | None:
    """Minimum units with nonnegative operating profit, or None if impossible."""
    if fixed == 0:
        return 0
    if contribution <= 0:
        return None
    return (fixed + contribution - 1) // contribution


def percentage(numerator: int, denominator: int) -> str | None:
    """Return a percent to two decimal places, rounding ties away from zero."""
    if not denominator:
        return None
    points, remainder = divmod(abs(numerator) * 10000, denominator)
    points += 2 * remainder >= denominator
    return money(-points if numerator < 0 else points)


def calculate(data: Record) -> Record:
    """Project operating results and liquidity for an explicit monthly sales path."""
    if not isinstance(data, dict):
        raise ValueError("expected a JSON object")
    required = {
        "currency",
        "price",
        "variable_cost",
        "fixed_cost",
        "units",
        "opening_cash",
        "startup_cost",
    }
    missing = required - data.keys()
    extra = data.keys() - required - {"receipts", "capacity"}
    if missing or extra:
        raise ValueError(
            f"missing fields {sorted(missing)}, unknown fields {sorted(extra)}"
        )
    if not isinstance(data["currency"], str) or not re.fullmatch(
        "[A-Z]{3}", data["currency"]
    ):
        raise ValueError("currency requires three uppercase letters")
    units = data["units"]
    if not isinstance(units, list) or not 1 <= len(units) <= 120:
        raise ValueError("units requires 1 to 120 monthly quantities")
    receipts = data.get("receipts", [])
    if "receipts" in data and (
        not isinstance(receipts, list) or len(receipts) != len(units)
    ):
        raise ValueError("receipts requires one amount per month")
    capacity = quantity(data["capacity"], "capacity") if "capacity" in data else None
    price, variable, fixed, opening, startup = (
        cents(data[key], key)
        for key in (
            "price",
            "variable_cost",
            "fixed_cost",
            "opening_cash",
            "startup_cost",
        )
    )
    contribution = price - variable
    cash = minimum = opening - startup
    first_gap = 0 if cash < 0 else None
    rows = []
    total_profit = total_sales = 0
    for month, count in enumerate(units, 1):
        sales = price * quantity(count, f"units month {month}")
        costs = variable * count
        profit = sales - costs - fixed
        collected = (
            cents(receipts[month - 1], f"receipts month {month}") if receipts else sales
        )
        flow = collected - costs - fixed
        previous = cash
        cash += flow
        minimum = min(minimum, cash)
        if cash < 0 and first_gap is None:
            first_gap = month
        total_sales += sales
        total_profit += profit
        rows.append(
            dict(
                month=month,
                units=count,
                revenue=money(sales),
                opening_cash=money(previous),
                cash_spent=money(costs + fixed),
                break_even_price=money(variable + (fixed + count - 1) // count)
                if count
                else None,
                operating_margin_pct=percentage(profit, sales),
                variable_cost=money(costs),
                fixed_cost=money(fixed),
                operating_profit=money(profit),
                receipts=money(collected),
                net_cash_flow=money(flow),
                closing_cash=money(cash),
            )
        )
    return dict(
        currency=data["currency"],
        contribution_margin_pct=percentage(contribution, price),
        operating_margin_pct=percentage(total_profit, total_sales),
        total_cost=money(total_sales - total_profit),
        contribution_per_unit=money(contribution),
        break_even_units=break_even(fixed, contribution),
        capacity=capacity,
        cash_after_startup=money(opening - startup),
        months=rows,
        total_revenue=money(total_sales),
        total_operating_profit=money(total_profit),
        ending_cash=money(cash),
        minimum_cash=money(minimum),
        funding_gap=money(max(0, -minimum)),
        first_negative_month=first_gap,
    )


def unique_fields(pairs: list[tuple[str, Any]]) -> Record:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate field {key!r}")
        result[key] = value
    return result


def main(operation: Callable[[Record], Record]) -> None:
    """Common UTF-8 JSON entry point with bounded reads and concise errors."""
    parser = argparse.ArgumentParser(description=operation.__doc__)
    parser.add_argument(
        "input", nargs="?", default="-", help="JSON file or - for stdin"
    )
    args = parser.parse_args()
    try:
        if args.input == "-":
            raw = sys.stdin.buffer.read(65537)
        else:
            with Path(args.input).open("rb") as stream:
                raw = stream.read(65537)
        if len(raw) > 65536:
            raise ValueError("input exceeds 64 KiB")
        data = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique_fields)
        print(json.dumps(operation(data), indent=2, allow_nan=False))
    except (ValueError, OSError, RecursionError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main(calculate)
