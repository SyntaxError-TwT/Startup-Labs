# 🚀 StartupLab

StartupLab is a skill for ChatGPT and Claude that helps you decide whether a business idea is worth pursuing. Use it to compare competitors, test prices, calculate how many sales you need to break even, and design a small experiment before spending money.

It works for first-time founders, small-business owners, and students learning how to run a business. Bring a specific question, such as **“Can I afford to fill this order?”** or **“How many customers would I need at this price?”**

## Quick start

1. Download [startuplab.zip](./startuplab.zip) from this repository. If GitHub opens a file preview, click **Download raw file**. Keep the ZIP intact.
2. In **ChatGPT**, open **Plugins → Skills → Add → Upload from your computer**. In **Claude**, open **Plugins → Add → Upload plugin**. If your Claude sidebar shows **Customize**, use the upload option under **Customize → Skills**.
3. Select `startuplab.zip`, then start a chat and try the prompt below.

> Use StartupLab to help me price custom keychains. I sell each one for $7, materials and packaging cost $2 each, and a booth at the school fair costs $60. How many do I need to sell to earn $40 for my time?

StartupLab uses Markdown instructions and requires no separate API key or server. If skill uploads are unavailable on your account, copy the instructions from [SKILL.md](./startuplab/SKILL.md) into a chat and ask the assistant to follow them.

## Worked example — Is the booth worth booking?

Each $7 keychain costs $2 to make and package. That leaves **$5 per sale** to cover the booth fee. Once the booth is paid for, each additional sale adds $5 to your earnings. This example assumes no other costs.

| Keychains sold | Revenue | Materials and packaging | Booth fee | Earnings after costs |
| ---: | ---: | ---: | ---: | ---: |
| 8 | $56 | $16 | $60 | −$20 |
| 12 | $84 | $24 | $60 | $0 |
| 20 | $140 | $40 | $60 | $40 |

**Decision:** You need **12 sales to break even** and **20 sales to earn $40**. If the organizer also takes 10% of revenue, you keep only $4.30 per sale after materials and the organizer’s fee. Your $40 goal now requires **24 sales**: `($60 + $40) ÷ $4.30`, rounded up.

A useful follow-up question is *“How could I test whether 24 people will buy at $7 before I pay for the booth?”* The calculation tells you how many buyers you need. A preorder test can help you find out whether those buyers exist.

## Operating modes

StartupLab chooses a mode based on your question. You can also request one by name.

| Mode | Example prompt |
| --- | --- |
| **Brainstorm** | “I own a 3D printer and have weekends free. Suggest three products a school club might buy. Who would approve each purchase?” |
| **Analyst** | “Evaluate my custom keychain business. Which assumption would change your verdict the most?” |
| **Research** | “Compare three suppliers a club could order from. Include shipping costs, minimum quantities, and sources.” |
| **Finance** | “I have $20 today. Materials cost $40 tomorrow, and my customer pays $60 next month. How much cash am I short?” |
| **Strategy** | “Should I sell individual keychains to students or take bulk orders from clubs? Compare the tradeoffs.” |
| **Simulation** | “Show what happens if I sell 10, 25, or 50 units. Include earnings and the cash I need upfront.” |
| **Investor** | “Review my idea as a skeptical investor. What evidence would make you more willing to invest?” |
| **Mentor** | “Teach me contribution margin. Give me a pricing problem and let me solve it before you explain.” |
| **Execution** | “Give me a seven-day demand test with a $25 budget. What result would justify booking the booth?” |
| **Red Team** | “Assume I lost money at the fair. What are the three most plausible reasons, and how could I spot them early?” |

## How to get a useful answer

Start with the decision you need to make. Include what you know and flag what you are guessing. Even a few lines are enough.

> **My decision:** Should I accept a bulk order for 100 keychains?  
> **My numbers:** The club offered $4 each. Materials cost $0.80 each. Customizing and packing the order will take about eight hours.  
> **My constraint:** I must buy supplies this week. The club pays 30 days after delivery.  
> **What I want back:** Calculate what I would earn per hour, estimate the cash I need upfront, and suggest a deposit I could request.

For a focused question, StartupLab gives a focused answer. For a full business review, ask it to cover customers, competitors, pricing, acquisition costs, production capacity, cash flow, risks, and a validation plan.

## Reading the results

- **Market research:** When browsing is available, ask for sources and dates. A competitor’s advertised price can be verified; what your own customers will pay still needs testing.
- **Financial projections:** Check what the calculation includes. Materials, labor, shipping, payment fees, and refunds can each change the result. Ask separately when cash enters or leaves the business.
- **Business scorecard:** A full evaluation can score ten categories worth 100 points in total. Each rating should explain the evidence behind it. Categories with too little evidence stay unassessed. A score of 80 does not mean an 80% chance of success.
- **Validation experiments:** A useful test has a budget, a deadline, and a result that would change your decision. Five paid preorders tell you something different from five people saying they like the idea.

## Repository contents

| File | Purpose |
| --- | --- |
| [startuplab/SKILL.md](./startuplab/SKILL.md) | Editable instructions covering all 15 analysis modules |
| [startuplab.zip](./startuplab.zip) | Packaged skill for installation |
| [LICENSE](./LICENSE) | MIT License terms |

## Contributing

Found a calculation error or a prompt that produces an unclear answer? Open a GitHub issue with the platform you used, the prompt, what happened, and what you expected. For a math error, a small example someone can check by hand is especially helpful. Use fictional figures when sharing private business scenarios.

To propose an improvement, edit `startuplab/SKILL.md` and open a pull request. If the instructions change, rebuild `startuplab.zip` with the `startuplab/` folder at its root so the downloadable version matches the source.

## License

StartupLab is released under the [MIT License](./LICENSE).
