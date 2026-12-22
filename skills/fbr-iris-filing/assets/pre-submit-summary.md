# Pre-submit summary — TY <year> — <taxpayer>

Shown to the taxpayer before the submit/irreversible-action approval. Replace every placeholder with the actual verified value. If anything differs from the IRIS draft, STOP and resolve before asking.

## Identity and period
- Taxpayer: <name>
- Tax year: <year> — period: <start> to <end>
- Filing situation: <on time / late>
- Residency: <resident>
- IRIS draft/task: <label>

## Independent computation vs IRIS draft

| Line | Computed (`taxcalc.py` / workpaper) | IRIS draft | Difference |
|---|---:|---:|---:|
| Total income | | | 0 |
| Taxable income | | | 0 |
| Normal tax | | | 0 |
| Final / fixed tax | | | 0 |
| Tax chargeable | | | 0 |
| Withholding income tax | | | 0 |
| Refundable / (payable) | | | 0 |

## Income items (each classified once)
- <item> — <section/code> — <amount> — <normal/final/FTR/exempt> — source: <file/page>

## WHT credits (each counted once)
- <section/code> — <amount withheld> — <adjustable/final> — source: <certificate>

## Wealth statement 116 and 116(1)
- Opening net assets: <amount>
- Closing net assets: <amount>
- Increase/(decrease): <amount>
- Inflows: <amount> = Inflows − Outflows <amount> = <amount>
- Outflows: <amount>
- Unreconciled: <0 or explained>
- Notes on valuation / prior-year differences: <notes>

## Pre-submit checklist
- [ ] All blocking decisions D01–D10 answered; D13 chosen
- [ ] `audit.py verify` passes
- [ ] Computed vs IRIS difference = 0 on every line
- [ ] Correct tax year and period
- [ ] Every income and WHT item counted once
- [ ] 116 balances; 116(1) unreconciled 0 or explained
- [ ] No stale PSID pending
- [ ] Overlaps and missing statements resolved

## Action requested
Action: <submit 114(1) / e-verify / submit Form ATL-U / generate PSID / pay PSID / send email / delete / upload / export>
Exact values/portal action the taxpayer will take: <description>

Question to taxpayer: "Approve [action] with these exact values? yes/no"
Recorded approval: <audit.py approve ... — fill only after the answer>
