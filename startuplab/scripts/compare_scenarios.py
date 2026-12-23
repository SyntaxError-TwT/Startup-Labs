"""Compare independently specified alternatives against a named baseline."""

from decimal import Decimal, localcontext

if __package__:
    from .business_evaluator import evaluate
    from .financial_calculator import Record, main
else:
    from business_evaluator import evaluate
    from financial_calculator import Record, main


def compare(data: Record) -> Record:
    """Summarize 2–12 complete scenarios in one currency over the same period."""
    if not isinstance(data, dict) or set(data) != {"baseline", "scenarios"}:
        raise ValueError("provide baseline and scenarios")
    cases = data["scenarios"]
    baseline = data["baseline"]
    if not isinstance(cases, dict) or not 2 <= len(cases) <= 12:
        raise ValueError("scenarios must contain 2 to 12 named cases")
    if not isinstance(baseline, str) or baseline not in cases:
        raise ValueError("baseline must name one of the scenarios")
    rows = {}
    for name, inputs in cases.items():
        if not isinstance(name, str) or not name.strip() or len(name) > 80:
            raise ValueError("use scenario names of 1 to 80 characters")
        try:
            result = evaluate(inputs)
        except ValueError as error:
            raise ValueError(f"{name!r}: {error}") from error
        rows[name] = {key: value for key, value in result.items() if key != "months"}
        rows[name]["periods"] = len(result["months"])
        rows[name]["units_sold"] = sum(inputs["units"])
    base = rows[baseline]
    for name, row in rows.items():
        if (row["currency"], row["periods"]) != (base["currency"], base["periods"]):
            raise ValueError("match currency and number of months across scenarios")
        row["changed_inputs"] = sorted(
            key
            for key in cases[baseline].keys() | cases[name].keys()
            if cases[baseline].get(key) != cases[name].get(key)
        )
        # Maximum accepted quantity × price × 120 months fits within 40 digits.
        with localcontext() as context:
            context.prec = 40
            for key in ("total_operating_profit", "ending_cash", "funding_gap"):
                row[key + "_change"] = str(Decimal(row[key]) - Decimal(base[key]))
    return {"baseline": baseline, "scenarios": rows}


if __name__ == "__main__":
    main(compare)
