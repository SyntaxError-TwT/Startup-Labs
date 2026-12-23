# Evaluating a scenario

## Input contract

The calculator and evaluator read one UTF-8 JSON object from a file or stdin (64 KiB maximum). Use unique keys and no extra fields. Monetary values are nonnegative decimal strings with 1–15 whole digits and optionally one or two fractional digits, or whole JSON integers. No floats, currency symbols, separators or exponents. Quantities are integers from 0 through 10^12.

| Field | Meaning |
| --- | --- |
| currency | Three uppercase letters. Confirm the actual currency independently. Use one two-decimal currency throughout. |
| price | Net realized selling price per unit |
| variable_cost | Direct cost per unit including fulfillment and per-sale fees |
| fixed_cost | Monthly overhead independent of volume within this scenario |
| units | Array of 1–120 monthly sales quantities in order |
| opening_cash | Available cash immediately before launch expenses |
| startup_cost | One-time launch cash outlay at month zero |
| receipts | Optional monthly cash collections array of the same length as units. Omit only for same-month collection. |
| capacity | Optional maximum deliverable units per month |

Document the origin of each input. Include owner labor explicitly or disclose its exclusion. Split mixed costs into base and usage components. Keep launch costs separate from monthly overhead. Never interpret missing cash or cost information as zero. If only price and costs are available, compute contribution and break-even alone.

## Calculations and interpretation

- Unit contribution = price − variable cost. With positive contribution, monthly operating break-even is fixed cost divided by contribution rounded up to whole units. With positive overhead and nonpositive contribution it is null. With no overhead, zero sales break even even when selling more loses money.
- Revenue = units × price. Operating profit = revenue − units × variable cost − fixed cost. Operating margin = operating profit / revenue when revenue is positive. For the full period use totals, not an average of monthly percentages.
- Month zero cash = opening cash − startup cost. Monthly net cash flow = receipts − variable costs − fixed cost. Closing cash = prior cash + flow. The funding gap is the largest negative balance in absolute terms, including launch, or zero. First negative month is null if none occurs. These balances cannot detect intramonth shortages.
- Receipts replace same-month revenue for cash purposes only. Reconcile them to actual payment terms, including prior invoices and invoices outstanding after the horizon. Costs are paid when incurred. The model excludes financing, income taxes, depreciation and separate inventory schedules. Operating profit excludes launch outlays and does not establish payback.
- The evaluator adds checks for unit economics, aggregate losses, cash deficits and capacity. It preserves supplied volumes even if infeasible. An empty set of checks cannot establish demand or guarantee success.

## Decision

For sensitivity analysis, use complete inputs for each supported scenario. Hold the horizon and currency constant, vary one driver at a time, then test plausible combined risks. Update receipts when sales change. Label hypothetical inputs and explain their provenance. Without justified ranges, report thresholds instead of inventing a downside case.

Compare break-even with attainable sales, minimum cash with available funding, and evidence of paid demand with the required customer count. Recommend proceeding only within demonstrated constraints, testing where evidence is weak, or revising when economics fail. State what result would change the recommendation.

## Compare alternatives

Run `python3 scripts/compare_scenarios.py assets/comparison.json` to try the fictional example. For real work, supply a private JSON file with a baseline name in `baseline` and a `scenarios` object mapping 2–12 distinct names to complete input objects. Use the same calendar period, currency and comparable units. The program checks currency and duration. Confirm the dates and units manually.

Each change equals that case minus baseline. A positive funding gap change means more cash is needed. Review changed inputs, capacity checks and receipt timing before interpreting a profit difference. A difference involving several changed inputs cannot isolate a causal effect.

Percentages round to two decimal places with ties away from zero. Contribution margin divides unit contribution by price. A zero denominator returns null. Monthly break-even price is the lowest cent price covering costs at the stated volume, or null for zero sales. This assumes unchanged volume and unit costs. Recompute any percentage-based fee when price changes. Total cost includes fixed and variable operating expenses only.
