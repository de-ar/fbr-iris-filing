# Independent tax computation (cross-check, not transcription)

Never copy totals from IRIS into your workpaper. Compute from classified source figures first, using the verified year pack, then compare with the IRIS draft at the pre-submit gate. Both must agree to the rupee.

## Steps

1. **Income table.** One row per classified item: name, head, section, code, gross amount, normal portion, final/FTR portion, exempt portion, source file/page.
2. **Taxable income (normal).** Sum only the portions subject to normal tax (for TY 2026: salary and normal other-source items). Final/FTR and exempt income are excluded from the slabs.
3. **Normal tax.** Apply the year pack's slabs to taxable normal income (TY 2026 salaried pack is in `year-pack-2026.md`). Round to whole rupees using half-up rounding.
4. **Final / fixed / FTR tax.** For each such item compute rate × base, or take the tax charged from the certificate if given. For TY 2026: export of services 154A at 1%, capital gains 37A at 15%, dividend 150 at 15% — confirm applicability in the year pack. Include the tax charged even when nothing was withheld (it still reduces the refund or adds to payable).
5. **Tax chargeable** = normal tax + final/fixed tax.
6. **WHT credits** = adjustable WHT (for example salary u/s 149 + mobile 236, plus any other adjustable) + final tax actually withheld (dividend 150, CGT 37A, etc.). Include each credit exactly once. Do not count a tax that was charged but never withheld as withholding.
7. **Balance** = total WHT − tax chargeable − refund adjustment of other years.
   - Positive → refundable income tax.
   - Negative → tax payable.
8. Compare every total against the IRIS draft computation page; difference must be zero before the pre-submit approval.

## Using the script

`scripts/taxcalc.py` implements the TY 2026 salaried pack and the identity above with `Decimal` arithmetic.

```bash
python3 scripts/taxcalc.py input.json
python3 scripts/taxcalc.py input.json --check iris_totals.json
python3 scripts/taxcalc.py --self-test
```

`input.json` shape:

```json
{
  "tax_year": 2026,
  "normal_income": [
    {"name": "salary", "amount": 3600000},
    {"name": "other normal", "amount": 20000}
  ],
  "final_items": [
    {"name": "export of services 154A", "base": 50000, "rate": 0.01, "tax_withheld": 0},
    {"name": "CGT 37A", "base": 10000, "rate": 0.15, "tax_withheld": 1500},
    {"name": "dividend", "base": 1000, "rate": 0.15, "tax_withheld": 150}
  ],
  "adjustable_wht": 480000,
  "refund_adjustment": 0
}
```

`--check iris_totals.json` accepts any of: `taxable_income`, `normal_tax`, `final_tax`, `tax_chargeable`, `withholding`, `refundable`, `payable`. It exits non-zero if a value differs. The script refuses any tax year other than 2026 — build and verify the year pack first, then extend the script.

## Worked synthetic example (invented figures)

| Item | Gross | Treatment | Tax |
|---|---:|---|---:|
| Salary | 3,600,000 | normal | — |
| Other normal | 20,000 | normal | — |
| Export of services u/s 154A | 50,000 | final @1% | 500 (withheld 0) |
| Capital gain u/s 37A | 10,000 | final @15% | 1,500 (withheld 1,500) |
| Dividend u/s 150 | 1,000 | final @15% | 150 (withheld 150) |

- Taxable income = 3,620,000 → normal tax = 346,000 + 30% × (3,620,000 − 3,200,000) = **472,000**
- Final tax = 500 + 1,500 + 150 = **2,150**
- Tax chargeable = **474,150**
- Withholding = 480,000 adjustable + 1,650 final withheld = **481,650**
- Refundable = 481,650 − 474,150 = **7,500**

## Common errors to check for

- Putting final-tax income (CGT, dividend, export services) into taxable normal income.
- Forgetting the 1% tax charged on export services when 0 was withheld.
- Counting WHT once as adjustable and again as final, or adding auto-imported mobile WHT over the certificate.
- Applying the wrong year's slabs or an unverified rate/code.
- Claiming a credit (e.g. s.63) the facts do not support.
- Paying an old/wrong PSID generated before the classification was corrected.
- Letting a rounding difference of one rupee hide; find which line differs.
- Treating an extension application as valid when it was filed after the due date or never changed the due date.
