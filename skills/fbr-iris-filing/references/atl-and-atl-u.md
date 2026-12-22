# ATL, late filing, Form ATL-U, and refunds

Read this in Phase 8 or whenever the taxpayer asks about ATL status, late filing, surcharge, or refund. Verify the year's rules from primary sources (`year-pack-2026.md`) before quoting an amount.

## 1. ATL status check

- Official ATL file: `https://download.fbr.gov.pk/IT/ATL_IT.xlsx` — a large workbook with 21 sheets (`Part1`–`Part21`), columns `SR_NO/NTN/NAME/BUSINESS_NAME`. Download completely (it can be ~170 MB and drop connections: use retries, verify zip integrity, check sheet count), then search the taxpayer's CNIC/NTN; try with and without dashes. Absence = InActive at that snapshot.
- SMS route: send `ATL <CNIC>` to `9966` from the taxpayer's registered mobile — the taxpayer does this, not the agent.
- IRIS/ATL web pages may lag the file: compare the file's Last-Modified to the date checked and record the snapshot date in the workpaper.
- Record every check: date, source, snapshot timestamp, result. Do not conclude InActive/Active from an old file without re-downloading.

## 2. Late filing consequences

- Due date for individuals for TY 2026 was 31 Oct 2026 (verify for other years; extensions only if applied by the due date and valid — never file a retrospective extension with invented grounds).
- While off ATL: a late return exposes the taxpayer to the s.182A surcharge (Finance Act 2026 raised the individual amount from Rs 1,000 to Rs 25,000) and, per FBR, late filers do not get refunds or delayed-refund compensation while not on ATL.
- The s.182 late-filing penalty for low/no-tax returns is separate: do not self-pay without a written demand/order; if an order appears, verify and put it to the taxpayer.

## 3. Route A — free undertaking Form ATL-U (preferred if eligible and available)

Basis: s.182A(3) (Finance Act 2026), Rule 81B(2B)–(2D) and Part XV Form ATL-U, SRO 2097(I)/2026 dated 10 Nov 2026; FBR Circular 02/2026-27. Read the SRO itself before relying on details. Summary from that SRO:

- A late filer furnishes an undertaking **through IRIS in Form ATL-U**. On successful furnishing, IRIS issues an electronic acknowledgment; the name goes on ATL without paying the s.182A(1) surcharge.
- The **6 months run from the date on that IRIS acknowledgment**.
- The undertaking is that for those 6 months the individual will **not purchase, acquire or otherwise obtain ownership or beneficial interest in any property**. Breach withdraws the benefit from the **date of breach** after an electronic hearing.
- The undertaking waives **only the surcharge, not any tax**.
- Form fields (Part XV): name of individual; CNIC/NTN; tax year; date of filing of return; IRIS acknowledgment/reference number; date of furnishing undertaking; the prescribed declaration; electronic verification (rule 73).

Procedure:
1. Confirm D12 and that the taxpayer understands the 6-month no-property pledge (including property in another's name / beneficial interest). Record it before entering the form.
2. Log in to IRIS and look in both Declaration → Applications and Dashboard → Draft → DECLARATION.
3. Fill the prescribed fields from the filed return (date of filing from the acknowledgment; acknowledgment/reference number only from a real IRIS source — if it is not shown anywhere, stop rather than guess).
4. e-verify as rule 73 prescribes; **submit only with fresh recorded approval** (D14).
5. Save the IRIS electronic acknowledgment to `downloads/`, hash it, and record the 6-month end date = acknowledgment date + 6 months in `STATUS.md` and the workpaper.
6. Recheck ATL after FBR's next update (file/SMS); until then status remains InActive.
7. During 6 months: remind the taxpayer of the no-property restriction at start and near the end.

Dated defect note (5 Dec 2026): the 182A(3) task existed as a Draft with task id 2199, task label `182A(3) (Undertaking by late filers for inclusion in ATL under sub-section (3) of section 182A)` and `decisionCode 9`, but opening it routed to the NITR economic-summary gate where source checkboxes are disabled while validation requires them; clicking through only saved attributes and redrew. No acknowledgment-number field existed. See `iris-map.md` §4. If encountered: stop, screenshot, log the date/behaviour, do not retry in a loop, and offer to re-check later or draft an FBR complaint — never send the complaint without explicit approval.

## 4. Route B — pay the surcharge

If the taxpayer chooses to pay (or ATL-U is unavailable and they need ATL now):
1. Verify the current year's surcharge amount and head from the year pack / FBR circular.
2. In e-Payments → Income Tax → Misc. → `920601 182(A) Surcharge for ATL`, select the correct tax year, generate a PSID. Generating a PSID is itself an action to approve (D14); paying it requires another recorded approval.
3. Never pay stale PSIDs from different computations. Verify the amount, year, and head on the PSID before approval.
4. After payment, recheck ATL after FBR's normal update.

## 5. Refund follow-up

- Determine refundable balance from the filed computation (9210). Off ATL, expect the refund to be held.
- s.170(3): excess tax is first set off against other tax due, remainder refundable.
- s.170A: automatic refund without an application since TY 2021, provided the taxpayer's IBAN in IRIS is valid — ask the taxpayer to confirm the profile IBAN; never assume.
- s.170(2): refund time limit (ordinance was amended to three years; FBR web pages may still show an older limit — verify current text).
- Check the IRIS Refund tab / notices for status; record dates and case/reference numbers. Never promise a refund date or amount change.
- No email or complaint to FBR without explicit approval (D14); keep any draft in `correspondence/` and record "not sent".
