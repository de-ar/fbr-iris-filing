# Evidence, classification and reconciliation

The return is only as reliable as the paper trail. Work from source documents, cite every figure, and keep originals untouched.

## 1. Documents to request

Ask only for what the taxpayer's income sources and year need, plus the prior year:

- Salary: annual salary certificate / tax certificate showing gross salary and WHT u/s 149, employer name and NTN, plus payslips if the certificate is unclear.
- Bank and wallet statements for the full year for every account (opening and closing balances visible). Accept CSV or PDF; PDFs can be decomposed with `pdftotext -layout file.pdf -`.
- Investments: broker/fund statements, transaction history, and tax certificates for capital gains u/s 37A and dividend u/s 150; VPS/pension statements and tax certificates (contribution and withdrawal); profit-on-debt certificates.
- WHT certificates for other deductions: mobile/cellphone u/s 236, cash withdrawals u/s 231B, export of services u/s 154A, others on the certificate.
- Foreign/remote receipts: remittance advice, PRC/FIRC where available, and the taxpayer's description of the service and client.
- Assets and liabilities: purchase proofs for large assets, loan/payable documents or the taxpayer's confirmation, opening balances from the prior year return and wealth statement.
- Prior year filed 114(1) and 116/116(1) PDFs.
- IRIS profile facts: IBAN presence (do not paste the full IBAN into workpapers; record masked form), ATL status.

## 2. Ingest and extraction protocol

1. Create the workspace (`scripts/audit.py init`). Copy originals into `evidence/` with a descriptive filename (`institution_START_END.ext`); run `python3 scripts/audit.py ingest <workspace> <file>` which copies, SHA-256 hashes, updates `manifest.json`, and logs.
2. Never edit an original. Work in `workpapers/`.
3. For each figure extracted, record: source file name, page/row, raw label, amount, date, and how it was classified.
4. Overlapping statements (for example two exports covering the same weeks) are kept on disk and deduplicated in the workpaper by (date, amount, description, balance) — never dedupe by deleting files.
5. Missing a statement for part of the year is a finding, not a gap to estimate: ask the taxpayer to download it or flag the period as unreconciled.
6. Image-only PDFs need OCR; mark any OCR-derived number as provisional until the taxpayer confirms it against the visible document.
7. Rounding: keep paisa in extraction; round tax as the year pack and IRIS do (whole rupees), and state the rounding rule in the workpaper.

## 3. Classification rules

Every bank credit or receipt gets exactly one label: salary, other normal income, final/FTR income, exempt income, own-account transfer, loan received/repaid, gift, asset sale/purchase, or ignored-and-explained (with reason). For every ambiguous item ask D06.

### Salary
Gross salary and WHT u/s 149 from the certificate; compare net salary credits in bank statements to gross minus WHT, explaining timing and other deductions. Salary is normal-tax income.

### Own-account transfers
Transfers between the taxpayer's own accounts, wallets, or investment accounts are not income or expense. Match both legs and confirm counterparty names; automated transfer matching can cross-pair same-amount items.

### Foreign / remote services (export of services u/s 154A)
Foreign-currency receipts for services rendered to overseas clients may be export of services taxed at the rate in the year pack (TY 2026: 1% under s.154A, final/FTR regime). Ask the taxpayer to confirm the service, client location and nature, and whether tax was withheld (often 0 on inward remittance). Gross receipt is the base; tax charged is rate × gross even if nothing was withheld — it is still part of final tax. Check the year pack and primary law for current rate, thresholds and whether the receipts qualify.

### Capital gains on securities (s.37A)
Gain = sale proceeds minus cost; use the broker/fund tax certificate. TY 2026: 15% treated as full and final (verify year pack for the taxpayer's holding period and security type). It is not part of taxable normal income. In IRIS the tax is entered via Capital Gain → Tax Deductions → Final Tax code 64220156, not the 37A grid (see `iris-map.md`).

### Dividend
Dividend and its WHT u/s 150 (TY 2026: final tax) come from the fund/broker statement and tax certificate. Enter as final income if the year pack says final. Do not add it to normal taxable income.

### Profit on debt / bank profit
Bank profit and WHT u/s 151 (if any) — read the year pack to see whether the particular product is normal or final/exempt; do not generalise from one year.

### VPS / pension
Contribution may qualify for s.63 credit only if the conditions hold (for example, invested for the required period and not withdrawn). A same-year withdrawal normally forfeits the credit; verify. The withdrawal itself is a receipt to classify with the year pack (in TY 2026 a withdrawn amount was treated as normal other-source income). Get contribution and withdrawal certificates.

### Mobile / cellphone WHT u/s 236(1)(a)
IRIS auto-imports airtime withholding under code 64150002. Compare the auto-imported row with the mobile tax certificate. If they differ, investigate; **do not add the certificate's figure on top** — that double-counts. If the auto-imported figure is authoritative and matches tax withheld on the certificate, leave it.

### Cash-withdrawal WHT u/s 231B
May have no entry field on the return. Record it in the workpaper with certificate/statement source and note "no IRIS field — not claimed" rather than forcing it into another head.

## 4. Reconciliation checks before computation

- Bank: opening + credits − debits = closing for every account and for the combined ledger (after overlap dedupe).
- Salary: sum of net salary credits ≈ gross − WHT ± timing; explain any large gap.
- Every WHT certificate: deducted amount must equal either an adjustable credit or a final WHT credit (or be explicitly unclaimed with reason).
- Every income line in the workpaper traces to a document and page/row.
- Every final/FTR item carries its rate, section, and IRIS code from the verified year pack.
- List of unexplained items is empty before Phase 3; otherwise ask the taxpayer (D06).

## 5. Traps seen in real filings

- Treating RSU/freelance receipts as "other normal" and paying 35% marginal tax when export-of-services final treatment was available and correct.
- Double-counting mobile WHT because IRIS already auto-imported it.
- Claiming s.63 VPS credit after the investment was withdrawn in the same year.
- Including final-tax income (CGT, dividend, 154A) in taxable normal income.
- Mixing a stale draft/PSID from a wrong earlier computation into the final return.
- Ignoring overlapping statement copies or missing a month; keeping a negative opening net-asset figure without confirming it and explaining it to the taxpayer.
- Treating a personal loan or family transfer as income, or a family expense as a loan.
