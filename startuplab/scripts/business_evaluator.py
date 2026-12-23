"""Identify constraints without assigning an unsupported viability score."""

from decimal import Decimal

if __package__:
    from .financial_calculator import Record, calculate, main
else:
    from financial_calculator import Record, calculate, main


def evaluate(data: Record) -> Record:
    """Evaluate a scenario and return financial results plus decision checks."""
    result = calculate(data)
    issues = {}
    target = result["break_even_units"]
    capacity = result["capacity"]
    if Decimal(result["contribution_per_unit"]) < 0:
        issues["negative_contribution"] = (
            "Each sale increases losses. Revisit price and unit cost."
        )
    elif result["contribution_per_unit"] == "0.00":
        issues["zero_contribution"] = (
            "Sales leave nothing to cover overhead or generate profit."
        )
    if result["first_negative_month"] is not None:
        issues["cash_shortfall"] = (
            "Cover the funding gap before cash goes negative or revise timing."
        )
    if Decimal(result["total_operating_profit"]) < 0:
        issues["operating_loss"] = (
            "Test price, sales volume and fixed costs separately."
        )
    if capacity is None:
        issues["capacity_unknown"] = "Measure monthly throughput before assuming scale."
    else:
        if target is not None and target > capacity:
            issues["unreachable_break_even"] = (
                "Current capacity cannot cover fixed costs."
            )
        if max(data["units"]) > capacity:
            issues["over_capacity"] = (
                "Sales exceed capacity. Recalculate with feasible volumes."
            )
    result["checks"] = issues
    return result


if __name__ == "__main__":
    main(evaluate)
