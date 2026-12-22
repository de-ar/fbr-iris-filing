# Wealth statement (116) and reconciliation (116(1))

The wealth statement reports assets and liabilities at 30 June (end of tax year) with opening comparatives, and 116(1) explains the change in net assets. FBR can query inconsistencies, so every figure needs a source and the taxpayer's confirmation (D09).

## 1. Asset and liability list (section 116)

For each item record: description, opening amount, closing amount, valuation basis (statement balance / cost / fair value), and evidence file.

Codes observed in the TY 2026 IRIS return (confirm labels live in IRIS for your year):

| Code | Label |
|---|---|
| 7006 | Investments / Stocks / Bonds / etc. |
| 7010 | Household effects |
| 7011 | Personal items |
| 7030 | Bank account(s) |
| 7019 | Total assets |
| 7021 | Payables (borrowing / loan / credits, etc.) |
| 7029 | Total liabilities |
| 703001 | Net assets current year |
| 703002 | Net assets previous year |
| 703003 | Increase / (decrease) in assets |

Other asset categories (property, vehicles, business capital, receivables, foreign assets) exist in IRIS but are outside this version's entry map; if the taxpayer has them, verify the live labels and rules or stop.

Valuation practice:
- Bank accounts, wallets and funds: closing balance from the statement on 30 June; opening from 1 July statement (or prior return).
- Listed securities / mutual funds: NAV or statement value on the closing date.
- Household effects and personal items: use cost or the basis required by the year's rules, with the taxpayer's confirmation and purchase evidence; never guess a number.
- Round to whole rupees and record rounding.

## 2. Reconciliation (section 116(1))

Codes and labels from the TY 2026 return:

| Code | Label |
|---|---|
| 7049 | Inflows |
| 7031 | Income declared as per return subject to normal tax |
| 7032 | Income exempt from tax |
| 7033 | Income subject to final / fixed tax |
| 7099 | Outflows |
| 7089 | Personal expenses |
| 7087 | Other personal / household expenses |
| 7098 | Adjustments in outflows (loan repayments, opening balance drawdown, tax withheld, etc.) |
| 703000 | Unreconciled amount |

Identity that must hold:

```
Increase in net assets (703003) = Closing net assets (703001) − Opening net assets (703002)
703003 = Inflows (7049) − Outflows (7099)
Unreconciled (703000) = 0
```

- Inflows start from the return's total income (normal + exempt + final/fixed), which must equal total income on the 114(1).
- Outflows are everything the taxpayer spent or applied: personal and household expenses, loan repayments, tax withheld at source, any opening balance drawn down, asset purchases funded in the year (depending on how the return classifies them — follow the schedule).
- Personal expenses may be derived as the balancing figure only if the taxpayer agrees and understands it; prefer building them from bank outflows. Never plug 703000.

## 3. Opening balances and prior year

- Use the prior filed 116 for opening net assets if it exists and is consistent; otherwise reconstruct from 1 July balances and flag the difference.
- A negative opening net asset figure is possible but unusual: show the taxpayer and explain that FBR may compare it with the prior filed wealth statement. Keep the honest position; do not inflate assets to look smooth.
- If the prior return used a different period (special year), the opening date is still the first day of the current tax year; explain any gap between the prior return's closing date and this opening.

## 4. Worked synthetic example (invented figures)

Opening: assets 150,000 − liabilities 50,000 = net assets 100,000.
Closing: assets 220,000 − liabilities 60,000 = net assets 160,000.
Increase = 60,000.

- Inflows: normal income 500,000 + final income 10,000 = 510,000.
- Outflows: personal expenses 370,000 + adjustments 80,000 (loan repayment 10,000 + tax withheld 70,000) = 450,000.
- Inflows − outflows = 510,000 − 450,000 = 60,000 = increase → unreconciled 0.

## 5. Checks before approval

- Every opening and closing line has a source and the taxpayer confirmed valuation.
- Total assets − total liabilities = net assets for both years.
- 116(1) increase matches net-asset movement and inflows − outflows.
- Unreconciled is 0; if not, D10 has been asked and resolved.
- Total inflows tie to the 114(1) total income and its normal/exempt/final split.
- Any large unexplained bank outflow is identified or flagged.
