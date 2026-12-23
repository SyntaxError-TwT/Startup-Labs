# StartupLab

StartupLab helps founders and students decide what to test before investing in a business. Use it with ChatGPT, Codex or Claude to compare competitors, work out unit economics, or design a small demand test. The skill runs from Markdown instructions and requires no API key.

[**Download StartupLab**](https://github.com/SyntaxError-TwT/Startup-Labs/releases/latest/download/startuplab.zip) · [User guide](startuplab/README.md) · [Skill instructions](startuplab/SKILL.md) · [MIT license](LICENSE)

## What changes if you raise your price?

In this fictional example, a founder collects two months of payments at the end of month two.

| Selling price | Sales | Operating profit | Margin | Extra cash needed |
| --- | ---: | ---: | ---: | ---: |
| $12.50 | 30 | $47.50 | 12.67% | $42.50 |
| $15.00 | 23 | $47.25 | 13.70% | $34.00 |

The higher price reduces the cash shortfall by $8.50 but earns $0.25 less. StartupLab shows which assumptions changed, when cash runs short and whether sales exceed capacity. [Run this example](startuplab/assets/comparison.json) with Python 3.10+ and no third-party packages.

```sh
python3 startuplab/scripts/compare_scenarios.py startuplab/assets/comparison.json
```

## Try it

> I sell custom keychains for $7. Each costs $2 in materials and packaging. My booth costs $60 for the day. How many must I sell to break even? What happens if I also pay myself $40 for my time?

With those assumptions, each sale contributes $5. Twelve sales cover the booth. Twenty cover both the booth and the $40 labor target. Ask StartupLab how a percentage payment fee would change the answer.

> Investor mode: I want to make custom keychains for school clubs. What evidence would convince you that a second club will buy? Design a one-week test with a $25 budget.

## Install

- **ChatGPT** — Where available, open Plugins → Skills → Add → Upload from your computer and choose [the ZIP](startuplab.zip).
- **Claude** — Upload the ZIP in Customize → Skills. For Claude Code, extract the folder into `~/.claude/skills/`.
- **Codex** — Extract the folder into `~/.agents/skills/` and invoke `$startuplab`.

See [installation details](startuplab/README.md) and [all ten modes](startuplab/references/modes.md). The optional Python tools calculate results from your inputs. Market claims still need evidence.

[ChatGPT skills guide](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Claude skills guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

## Contribute

To report a calculation or workflow issue, include the prompt, the expected result, and the result you received. Use fictional inputs when sharing examples publicly.

Run `python3 -m unittest discover -s startuplab/tests -v`, then `python3 package_skill.py` to rebuild the ZIP. Run `python3 package_skill.py --check` to verify it matches the distributed files.
