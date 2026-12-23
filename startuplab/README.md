# StartupLab

StartupLab is an [Agent Skill](https://agentskills.io/specification) for deciding whether to test, revise or expand a business idea. It pairs guided market research with a reproducible monthly financial model. The Python scripts work independently of any AI platform and use only the standard library.

## Install

Keep the entire `startuplab` folder together with [SKILL.md](SKILL.md) directly inside it. Review the code before enabling it. Choose one installation method.

- [Codex](https://developers.openai.com/codex/skills/) — Copy the folder into `~/.agents/skills/` for personal use or `.agents/skills/` in a repository. Start a new session and invoke `$startuplab`.
- [Claude Code](https://code.claude.com/docs/en/skills) — Copy it into `~/.claude/skills/` or the project's `.claude/skills/` and invoke `/startuplab`.
- [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) — Upload the ZIP containing the folder under Customize → Skills and enable it.
- [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) — Where available, open Plugins → Skills → Add → Upload from your computer and select the skill package. Follow the workspace prompts.

Here `~` means your home directory. Create missing parent directories. Hosted skill support and tool permissions vary. Without installation support, provide the instructions and relevant references as chat context and run the scripts locally. Without browsing, use supplied evidence and mark unverified claims.

Try asking “Use StartupLab to compare selling individually and by subscription for my local meal service. Identify the evidence we need before choosing a price.”

## Run locally

Use Python 3.10 or newer. Run commands inside the extracted skill folder. On Windows, substitute `py -3` for `python3`. Save this synthetic example as `scenario.json` in a private working directory. Pass its path in place of the filename below if stored elsewhere.

```json
{
  "currency": "USD",
  "price": "12.50",
  "variable_cost": "4.25",
  "fixed_cost": 100,
  "units": [10, 20],
  "opening_cash": 150,
  "startup_cost": 50,
  "receipts": [0, 375],
  "capacity": 25
}
```

```sh
python3 scripts/financial_calculator.py scenario.json
python3 scripts/business_evaluator.py scenario.json
python3 -m unittest discover -s tests -v
```

Both commands also accept JSON on standard input when the filename is omitted. They print JSON to standard output and report invalid input on standard error with exit code 2. Neither script sends data over the network or writes reports. Keep private inputs outside source control and release archives.

In this example, each sale contributes $8.25. Covering $100 of overhead requires 13 sales per month. The two months earn $47.50 in operating profit, but all payments arrive in month two. Month one closes at −$42.50, so the business needs $42.50 more cash to avoid a negative month-end balance. The evaluator flags that shortfall.

## Compare pricing options

Run `python3 scripts/compare_scenarios.py assets/comparison.json` inside the skill folder. The fictional example compares two prices over two months with delayed payments.

| Price | Units sold | Operating profit | Operating margin | Funding gap |
| --- | ---: | ---: | ---: | ---: |
| $12.50 | 30 | $47.50 | 12.67% | $42.50 |
| $15.00 | 23 | $47.25 | 13.70% | $34.00 |

The higher price improves margin and reduces the cash needed by $8.50. Fewer sales leave profit $0.25 lower. Test how many customers will pay the higher price before changing it. Use a private copy of [the input file](assets/comparison.json) for your own assumptions.

## Scope and verification

See [model inputs and formulas](references/evaluation_methodology.md), [research guidance](references/business_frameworks.md) and the [report template](assets/report_template.md). Market analysis and recommendations require agent judgment. The evaluator checks supplied economics and capacity. It cannot validate market demand.

The model assumes one product, constant price and costs, whole units and one two-decimal currency. Cash balances cover launch and month ends. For seasonal pricing, multiple products, financing or inventory timing, extend the model before relying on it.

Linux runs passed all 20 tests on both Python 3.10 and 3.14, including 5,000 break-even comparisons, collection delays, input validation and both command-line interfaces. The skill-creator metadata validator passed. Hosted installation and Windows/macOS execution remain unverified.

To contribute, add a failing test for a changed calculation, document its assumptions, then run the suite.

Released under the [MIT License](LICENSE).
