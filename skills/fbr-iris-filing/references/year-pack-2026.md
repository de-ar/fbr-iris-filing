# Year pack — Tax Year 2026 (1 Jul 2025 – 30 Jun 2026)

**Verify before use.** This pack records law and IRIS codes as observed for TY 2026 (verified against primary sources in 2026). For any other tax year, build a new pack from the Finance Act, Rules, SROs and live IRIS; never reuse these rates or codes unchecked.

## Primary sources (check current text before relying on a rule)

- Finance Act 2026: https://download1.fbr.gov.pk/Docs/20266291261044366FinanceAct2026.pdf
- FBR Circular 02/2026-27 (s.182A amendments): https://download1.fbr.gov.pk/Docs/202698139527880CircularNo.2of2026-27.pdf
- SRO 2097(I)/2026 (10 Nov 2026) — Rule 81B(2B)–(2D), Part XV Form ATL-U: https://download1.fbr.gov.pk/SROs/202611101511326308SRO2097of2026.pdf
- SRO 1691(I)/2026 (6 Oct 2026, earlier draft predecessor): https://download1.fbr.gov.pk/SROs/202610615102856358SRO1691.pdf
- FBR SRO directory: https://www.fbr.gov.pk/showsros
- Official ATL file: https://download.fbr.gov.pk/IT/ATL_IT.xlsx

## Due date and basic facts

- Normal tax year for individuals: 1 Jul 2025 – 30 Jun 2026.
- Due date observed for TY 2026 individual returns: 31 Oct 2026 (extensions only if validly applied; verify any extension actually granted).
- Finance Act 2025 set the TY 2026 salaried slabs below; Finance Act 2026 amended s.182A (surcharge and undertaking). Verify which Act governs any specific item you use.

## Salaried income tax slabs — TY 2026

| Taxable income (PKR) | Tax |
|---|---|
| Up to 600,000 | 0 |
| 600,001 – 1,200,000 | 1% of amount exceeding 600,000 |
| 1,200,001 – 2,200,000 | 6,000 + 11% of amount exceeding 1,200,000 |
| 2,200,001 – 3,200,000 | 116,000 + 23% of amount exceeding 2,200,000 |
| 3,200,001 – 4,100,000 | 346,000 + 30% of amount exceeding 3,200,000 |
| Above 4,100,000 | 616,000 + 35% of amount exceeding 4,100,000 |

Implemented in `scripts/taxcalc.py` (TY 2026 only) with half-up rounding to whole rupees.

## Final / FTR regimes applied in TY 2026 filings (confirm applicability to your facts)

| Item | Section | Rate | IRIS code | Notes |
|---|---|---|---|---|
| Export of services | 154A | 1% | 64060285 | Final/FTR tax on gross foreign-currency receipt; tax charged even if 0 withheld; not in slabs |
| Capital gain on securities | 37A | 15% | 64220156 | Full and final for the verified facts; entered via Tax Deductions → Final Tax, not the 37A grid |
| Dividend | 150 | 15% | 64030055 | Final tax; WHT credit on final side |
| Salary WHT | 149 | per salary slabs | 64020004 | Adjustable WHT |
| Cellphone WHT | 236(1)(a) | per certificate | 64150002 | IRIS auto-imports; don't double-count with certificate |
| Cash withdrawal WHT | 231B | per statement (seen 0.8%) | no field seen | Record skipped with reason if no field exists |
| VPS contribution credit | 63 | — | — | Only if conditions hold (e.g. not withdrawn in year); verify facts before claiming |

Taxable income = salary + normal other-source income only. Taxable normal income excludes final/FTR and exempt income.
Refundable / (payable) = total WHT (adjustable + final withheld) − tax chargeable.

## IRIS code snapshot

See `iris-map.md` for the full TY 2026 code table (salary 1000/1009; CGT 4000/4043; other sources 5000/5028/5029/500103; WHT 640000/64020004/64150002/64000101/64030055/64060285/64220050/64220156; computation 9000/9100/920000/920100/9200/92101/9201/9210; wealth 7006/7010/7011/7030/7019/7021/7029/703001/703002/703003/7049/7031/7032/7033/7099/7089/7087/7098/703000).

## Late filing / ATL (TY 2026)

- s.182A surcharge for individuals: Rs 25,000 (raised from Rs 1,000 by Finance Act 2026). Verify the head `920601 182(A) Surcharge for ATL` in e-Payments before generating any PSID.
- s.182A(3) undertaking: Form ATL-U, Rule 81B(2B)–(2D) + Part XV of Income Tax Rules 2002 (SRO 2097(I)/2026, 10 Nov 2026): late filer furnishes undertaking through IRIS; ATL inclusion without paying the surcharge; 6 months from the date on the IRIS electronic acknowledgment issued on successful furnishing; no purchase/acquisition of ownership or beneficial interest in any property for 6 months; breach withdraws the benefit from the breach date after an electronic hearing; waives only the surcharge, not tax; electronic verification per rule 73.
- ATL update: official file (and FBR update) changes daily/weekly — download fresh and record snapshot date.

## Re-verify checklist for another year

1. Find and read the Finance Act for that tax year (slabs, surcharge, credits, ATL rules).
2. Confirm the due date and any extension rules.
3. Confirm every rate, section, and IRIS code on a live draft or official form; do not reuse above.
4. Confirm ATL/surcharge amount and any undertaking form/SRO in force.
5. Clone this file as `year-pack-<YYYY>.md` with dated checks and extend `scripts/taxcalc.py` for the new slabs under test.
