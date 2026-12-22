# Decision register — ask before proceeding

Every decision below is made by the taxpayer, not by the agent. Read this file before Phase 0 and keep it open while the return is being prepared. When an answer opens a new question, stop and ask that too.

## How to ask

- Ask in small batches: at most 4 questions, one topic at a time. Do not dump the whole register.
- Use the host agent's question UI if it has one; otherwise ask numbered questions in chat and wait.
- Put the recommended or safe option first and show the consequence of each option.
- A blocking decision with no answer stops the phase. Never fill it with an assumption.
- Record each answer in the workspace `decisions.md` (copy of `assets/decision-register.md`) and append it to `audit.jsonl` with `scripts/audit.py log`.
- If the taxpayer changes an earlier answer, add a new dated entry that references the old one; never edit history.
- Explain the law as it applies to their facts from primary sources; do not tell them which option to want.

## Blocking vs non-blocking

- **Blocking** — the return cannot be computed or submitted without it.
- **Phase-gated** — must be answered before the named phase, may be deferred with a dated note.

## Register

| ID | Decision | Ask in | Blocking |
|---|---|---|---|
| D01 | Tax year and return period | Phase 0 | Yes |
| D02 | Filing situation: original on time, original late, amendment | Phase 0 | Yes |
| D03 | Residency status under ss.82–84 | Phase 0 | Yes |
| D04 | Who operates IRIS (human-led vs agent-assisted) | Phase 0 | Yes |
| D05 | Income sources present | Phase 0 | Yes |
| D06 | Nature of each ambiguous receipt / transfer / loan / gift | Phase 2 | Yes |
| D07 | Tax treatment of each income class and WHT (normal/final/FTR/exempt) | Phase 2 | Yes |
| D08 | Deductions and credits to claim (e.g. s.63 VPS) | Phase 3 | Yes |
| D09 | Wealth statement scope, valuation, opening balances | Phase 3 | Yes |
| D10 | Explaining any 116(1) unreconciled amount | Phase 3 | Yes |
| D11 | Refund IBAN and, if payable, payment handling | Phase 5 | Phase-gated |
| D12 | Late filing route: surcharge vs Form ATL-U undertaking vs decide later | Phase 8 | Yes if late |
| D13 | E-verification method (rule 73) | Phase 7 | Yes |
| D14 | Approval of each irreversible or external action | At the action | Yes |
| D15 | Sharing or exporting redacted copies | When asked | Phase-gated |

## Details

### D01 — Tax year and period
Confirm the tax year and its 12-month period (for example TY 2026 = 1 Jul 2025 – 30 Jun 2026 for a normal year). Check whether the taxpayer had a special or changed year. Stamp the confirmed year/period on every workpaper, spreadsheet and download. If the taxpayer has filed or drafted for another year, never mix figures across years.

### D02 — Filing situation
Ask whether the return is on time, already late, or an amendment of a filed return.
- On time → continue normal path.
- Late → confirm the due date that applied (extensions only if actually applied for by the due date and approved), record the late status, and plan Phase 8.
- Amendment → out of scope unless the taxpayer confirms the exact IRIS path; stop and verify before touching anything.
- Never suggest filing a retrospective extension with invented grounds; late-filing consequences are handled at Phase 8.

### D03 — Residency
Ask the facts (days in Pakistan, domicile, foreign employment/income) and confirm the residency conclusion under ss.82–84 for the year. The selected status is stored in the Attributes section and affects scope. Non-resident → stop, out of scope for this version.

### D04 — IRIS operating mode
Options, recommended first:
1. **Human-led (recommended):** the agent prepares a field-by-field entry sheet and verification sheet; the taxpayer logs in, enters values, clicks Save, and performs submission/e-verification. The agent may read screenshots/screens to check.
2. **Assisted fill:** only if the host agent has browser tools and the taxpayer explicitly chooses this. The agent may navigate and fill fields, captures evidence, and stops at every action in D14. The taxpayer still types their own secrets.
3. **Runbook only:** the agent writes the entry/checklist; the taxpayer does everything.

Record the choice and never upgrade it silently. Never ask for IRIS credentials.

### D05 — Income sources present
Ask multi-select: salary; foreign/remote services or export of services; capital gains on securities; dividend; profit on debt / bank profit; VPS or pension withdrawal; property/rent; business; agriculture; foreign income or foreign assets; other. Any out-of-scope source (business, property/rent, agriculture, non-resident, foreign assets) → stop and tell the taxpayer this skill does not cover it.

### D06 — Ambiguous receipts and transfers
For every bank credit or asset movement that is not obviously salary, interest, dividend, or an own-account transfer, ask what it was: income (and type), loan received, loan repayment, gift, family expense, sale of an asset, or own transfer. Record the taxpayer's answer and the evidence (contract, invoice, loan note, remittance advice). Never label a credit as income or as a loan without asking.

### D07 — Tax treatment confirmation
For each income class, show the section, rate and IRIS code from the verified year pack, state whether it is normal, final/fixed, FTR, or exempt, and whether the WHT credit is adjustable or final. Ask the taxpayer to confirm the facts that trigger that treatment (for example: services exported and remitted in foreign currency for the 154A claim; securities held and sold for 37A; dividend type). Where the facts do not clearly fit, stop and check the primary law for the year rather than choosing a treatment.

### D08 — Deductions and credits
Ask which deductions/credits the taxpayer wants to claim and whether the eligibility facts hold (for example s.63 VPS contribution made and not withdrawn in the year; any other credit the year pack lists). Explain eligibility; if ineligible, do not claim. If the taxpayer asks about a credit not in the year pack, verify the law first.

### D09 — Wealth statement (116)
Ask and record:
- which assets and liabilities existed at the start and end of the year, with amounts and evidence;
- valuation basis for each (bank/fund statement balance, cost, fair value) and confirm it with the taxpayer;
- how informal items are treated (loans payable/receivable, family transfers, payables for services, gifts) — the taxpayer confirms the character and balance;
- opening balances: use the prior filed 116 if available and consistent, otherwise the taxpayer's reconstruction. Flag any mismatch with the prior filed wealth statement and explain why.

### D10 — Unreconciled amount in 116(1)
If the reconciliation does not close to zero, list the gap and ask the taxpayer to identify the missing asset, liability, inflow or expense. Never enter a plug to force zero. If the gap cannot be explained, stop and tell the taxpayer before filing.

### D11 — Refund and payment
Check that the IRIS profile has a valid IBAN for s.170A auto-refund; ask the taxpayer to confirm it. If tax is payable, or a late-filing surcharge/penalty is due, ask how they want to handle it and never generate or pay a PSID without D14 approval. Ignore stale PSIDs from earlier calculations; verify any PSID against the final computation and year before approval.

### D12 — Late filing route
If the return is late, explain from the verified year pack and the official ATL file whether they are off ATL and what the s.182A surcharge is. Present options without pushing:
1. free undertaking Form ATL-U under s.182A(3) (verify current availability in IRIS; requires not acquiring ownership or beneficial interest in any property for 6 months from the IRIS acknowledgment date; breach withdraws the benefit from the breach date; waives the surcharge only, not tax);
2. pay the surcharge through e-Payments and get on ATL;
3. decide later / check whether the form is live yet.
Record the choice and, for ATL-U, confirm the taxpayer understands and accepts the 6-month no-property undertaking in their own words.

### D13 — E-verification method
Ask which rule 73 electronic verification method the taxpayer will use in IRIS (for example PIN). The taxpayer enters it; the agent never sees or records it.

### D14 — Approvals
Each of these requires its own fresh explicit approval after the exact values/action are shown and recorded (`README` of this gate is in `references/audit-trail.md`):
submit the return; e-verify; submit Form ATL-U; generate or pay a PSID; send any email or complaint to FBR or any authority; delete a draft, form or row; upload documents; export or share data. General consent is not approval.

### D15 — Sharing or exporting
Ask what the recipient needs. Default: share only a redacted copy of the return/acknowledgment with CNIC, names, account numbers, employer, contact details, and amounts redacted. Run `scripts/check_no_pii.py` on any shared package.
