# IRIS map — screens, codes, entry order, known quirks

Dated notes: verified against IRIS in November–December 2026 (tax year 2026). FBR changes the portal without notice — re-check labels and behaviour on a fresh login before relying on any item marked "dated".

## 1. Before entering anything

- Confirm the operator mode (D04) and that the correct taxpayer and tax year are selected on the dashboard.
- Never record or ask for passwords, PINs, OTPs, or captcha answers; the taxpayer enters them.
- Tell the taxpayer to keep their own browser session; do not run concurrent edits on the same draft.
- Have the field-by-field value sheet ready from the workpaper and the pre-submit summary ready for the gate.

## 2. Navigation outline

- Dashboard → select tax year → **Draft** shows open tasks; **Completed Tasks** shows filed ones.
- Menus are server-driven and differ by account: absence of a form in one menu does not mean it is absent everywhere — check Draft as well. A draft task can open a shared shell reused by different forms; confirm the title/process before typing.
- **Declaration → Applications** lists application forms; generic forms such as Form ATL-U have appeared under **Dashboard → Draft → DECLARATION** instead (see the dated note below).
- The session expires between visits; log in again rather than replaying stale URLs. One-time `t=` tokens regenerate each time a task is opened.

## 3. Main return (114(1)) — schedule and code map

Codes observed on the TY 2026 filed return; confirm labels live for your year.

| Part | Code | Meaning |
|---|---|---|
| Salary | 1000 | Total income from salary |
| Salary | 1009 | Pay, wages or other remuneration |
| Capital gain | 4000 | Total capital gain / (loss) |
| Capital gain | 4043 | Capital gain u/s 37A (securities): taxable gain, tax deducted, tax chargeable |
| Other sources | 5000 | Income / (loss) from other sources |
| Other sources | 5029 / 5028 | Receipts from other sources / other receipts |
| Other sources | 500103 | Dividend income |
| WHT — adjustable | 640000 | Adjustable tax total |
| WHT — salary | 64020004 | Salary of employees u/s 149 |
| WHT — cellphone | 64150002 | Cellphone bill u/s 236(1)(a) |
| WHT — final | 64000101 | Final tax total |
| WHT — dividend | 64030055 | Dividend u/s 150 |
| WHT — export | 64060285 | Export of services u/s 154A |
| WHT — CGT securities | 64220156 | Capital gains on securities u/s 37A @15% |
| WHT — CGT immovable | 64220050 | Capital gains on immovable property u/s 37(1A) |
| Computation | 9000 | Total income |
| Computation | 9100 | Taxable income |
| Computation | 920000 | Normal tax |
| Computation | 920100 | Fixed / final tax |
| Computation | 9200 | Tax chargeable |
| Computation | 92101 | Refund adjustment of other years |
| Computation | 9201 | Withholding income tax |
| Computation | 9210 | Refundable income tax |

Entry order that worked:

1. **Attributes gate** — residence radio, income-source checkboxes, then `Start Return Filling`. After saving, the stored source bitmask was seen not to match the ticked boxes (dated quirk); verify the saved attributes before continuing and never assume a click took effect.
2. **Salary** — employer details (name, NTN), gross pay code 1009. Verify auto-imported salary WHT (64020004) matches the certificate, not double.
3. **Other sources** — receipts: dividend (500103), export of services (split into its receipt line and final tax code 64060285), normal other receipts (VPS withdrawal etc. if classified normal). Confirm auto-imported rows before adding.
4. **Capital gain** — 37A gain (4043). The 37A grid may be disabled; enter the tax through **Tax Deductions → Final Tax → code 64220156** with the taxable gain and tax deducted. Do not force figures into a disabled grid.
5. **Tax deductions / WHT** — verify auto-imported WHT (salary 64020004, cellphone 64150002); add final tax rows (64030055, 64060285, 64220156). One row per credit; never duplicate an auto-imported row.
6. **Computation page** — check normal tax 920000, final tax 920100, chargeable 9200, WHT 9201, refundable 9210 against `taxcalc.py`. Any mismatch stops for investigation.
7. **Wealth statement (116)** — assets (7006, 7010, 7011, 7030), liabilities (7021), totals 7019/7029/703001, previous net assets 703002, increase 703003.
8. **116(1)** — inflows 7049 (7031/7032/7033), outflows 7099 (7089/7087/7098), unreconciled 703000.
9. **Attributes** — residence status shown in final return.
10. Save each tab; take a dated screenshot; where offered download the draft PDF / economic-transactions export and store it in `downloads/`.

## 4. Known quirks and dated defects

Dated against TY 2026 (Nov–Dec 2026). Re-verify live; record what you see.

- **Attributes checkbox/bitmask mismatch**: the UI wrote a 5-bit source mask that did not correspond to the boxes ticked. Confirm stored attributes (or resulting schedules) rather than trusting the tick state. With browser automation, use real clicks — script `.click()` sometimes bounced without persisting.
- **Auto-imported cellphone WHT u/s 236(1)(a)**: IRIS pre-fills airtime WHT (seen as one auto-imported row). Compare with the mobile certificate; leave the auto-imported row, do not add the certificate figure again.
- **Cash-withdrawal WHT u/s 231B**: no field on the return in TY 2026; record skipped with reason in the workpaper.
- **37A grid**: inputs were disabled/inactive; the working path was Tax Deductions → Final Tax → code 64220156.
- **Form ATL-U (s.182A(3), task 2199)** dated 5 Dec 2026: the draft appears under Dashboard → Draft → DECLARATION, not Declaration → Applications. Opening it reuses the NITR economic-summary gate (`/nitr/summary-economic-transactions`): the checkbox page is rendered non-interactive for the undertaking task while the validator demands a selection, so `Start Return Filling` calls only `save-attributes` (storing a source bitmask and a filing-date attribute) and redraws — no advance call, the task stays at `caseStage 1, caseStatus 2, decisionCode 9`. The route table maps a different decision code to `nitr/workflow`. No attribute existed for the Form ATL-U "acknowledgment/reference number" field. Do not loop retries; screenshot, log, stop.
- **"120 (Order to make self assessment)"** in Completed Tasks right after filing is routine; it is not a demand. Check the Payment tab for actual dues.
- **No acknowledgment/reference number inside the filed 5-page PDF** in TY 2026 (114(1)+116+116(1)+Attributes): check the dashboard task, Inbox, and FBR email; if still absent record "not shown" rather than inventing one.
- **Session expiry / token**: stale `t=` tokens fail; reopen the task from the dashboard each time.

## 5. Submission and afterward

- E-verification: taxpayer chooses the rule 73 method (D13) and enters the secret themselves. Screenshot the success message only, never the secret field.
- Clicking Submit is a gated action (D14): approval must already be recorded for the exact values shown in the pre-submit summary.
- After submit: confirm the task moved to Completed Tasks → Declaration; download the filed PDF/acknowledgment; save, hash, and verify the PDF pages (114(1), 116, 116(1), attributes); check the Payment tab.
- If a screening/ATL popup appears, screenshot it before clicking anything and stop to show the taxpayer.

## 6. Browser-assist rules (only if D04 chose assisted fill)

- Use real clicks/typing; wait for network idle; screenshot each saved tab; never submit a form or press any gated button.
- If the UI behaves differently from this map, freeze: screenshot, record what changed, fall back to human-led steps from the workpaper.
- Never modify the taxpayer's profile, password, IBAN, or prior-year records.
