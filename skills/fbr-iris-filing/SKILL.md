---
name: fbr-iris-filing
license: MIT
description: Guide an individual Pakistani taxpayer through preparing and filing their FBR income tax return (114(1)) and wealth statement (116 / 116(1)) in IRIS — from raw documents to independent computation, field-by-field IRIS entry, verified submission, acknowledgment, and post-filing ATL / late-filer Form ATL-U / refund steps. Use whenever the user asks to file or prepare a Pakistani income tax return, IRIS e-filing, wealth statement, ATL status, late filing, or Form ATL-U — even if they only say "help me file my taxes". Asks the taxpayer for every required decision before proceeding and never submits, pays, deletes, or sends anything without fresh explicit approval.
---

# FBR IRIS Filing (Pakistan) — guided, evidence-first

Help one individual prepare and file their Pakistani income tax return for a tax year. The taxpayer makes every decision; you do the evidence work, arithmetic, mapping, checks, and record-keeping.

**Scope of this version:** resident individuals with salary, foreign/remote services (export of services u/s 154A), capital gains on securities (u/s 37A), dividend, profit on debt / bank profit, VPS/pension items, and a wealth statement — plus late-filing / ATL / Form ATL-U / refund handling. If the taxpayer has business income, property or rental income, agriculture, foreign assets (116A), non-resident status, or anything else not covered here, stop and tell them this skill does not cover it; do not improvise tax treatment.

**Not legal or tax advice.** Apply the law for the tax year from primary sources (Finance Act, Income Tax Ordinance 2001, Rules 2002, FBR SROs/circulars, IRIS itself), not from memory, blogs, or last year's rules.

## Non-negotiables

1. **Ask before proceeding.** Phase 0 is mandatory: read `references/decisions.md`, create the workspace, and put every blocking decision to the taxpayer. Ask in small batches (at most 4 questions, one topic at a time), list the recommended option first with its consequence, and wait. Never assume a money treatment, filing status, or election. If the answer is "not sure", explain the options and stop.
2. **Fresh, explicit approval for every irreversible or external action:** submitting any return or form (including ATL-U), e-verification/PIN, generating or paying a PSID, sending any email or complaint to FBR, deleting a draft or row, uploading documents, or exporting/sharing data. An earlier general "go ahead", silence, or a question is not approval. Show the exact values/action (`assets/pre-submit-summary.md`), record the approval (`scripts/audit.py approve`), then act. If any value changes afterwards, the approval is void — ask again.
3. **The taxpayer handles their own secrets.** Never ask for, echo, store, or screenshot the IRIS password, PIN, OTP, or captcha answer; never put them in chat or logs. The taxpayer types them directly in IRIS.
4. **Never invent.** No fabricated extension grounds, fake expenses, plugged reconciliation figures, or guessed acknowledgment numbers. Missing fact → ask. Missing document → ask.
5. **Keep all personal data in the taxpayer's workspace**, never inside this skill folder. The skill ships clean and must stay clean (`scripts/check_no_pii.py`).
6. **Primary sources only.** Cite the Finance Act / SRO / IRIS screen / source statement for every rule and figure. News and blogs are leads only.

## Workspace

Create a per-taxpayer, per-year workspace at `~/fbr-tax/<tax-year>/` unless the taxpayer chooses another path. Layout and log schema are in `references/audit-trail.md`. Initialize with:

```bash
python3 scripts/audit.py init <workspace>
```

Keep `evidence/` (immutable originals), `workpapers/`, `decisions.md`, `audit.jsonl`, `manifest.json`, `STATUS.md`, `approvals/`, `screens/`, `downloads/`, `correspondence/`. Hash and log every file you ingest. Read `STATUS.md` at the start of every session and update it at every phase change.

## Phases

### 0. Intake and decisions gate
Ask the taxpayer's name, tax year, filing situation (on time or late), income sources, and how they want to operate IRIS. Load `references/decisions.md`, copy `assets/decision-register.md` into the workspace, fill it as answers arrive, and log each answer with `audit.py log`. Do not start a phase whose blocking decisions are open.

### 1. Evidence pack
Load `references/evidence.md`. Request the documents for the chosen income sources and the prior year. Ingest originals untouched (`audit.py ingest`), extract text (`pdftotext -layout`), and record every figure with its source file and page/row in `workpapers/`.

### 2. Classify and reconcile
Still in `references/evidence.md`. Classify every credit/receipt as income (normal / final / FTR / exempt), transfer, loan, gift, or asset movement — asking the taxpayer about every ambiguous row (D06). Reconcile statement balances and WHT certificates. Resolve or flag every trap listed there (double-counted auto-imported WHT, overlapping statements, missing months).

### 3. Independent computation and wealth statement
Load `references/tax-computation.md` and `references/wealth-116.md`. Compute the return independently with `scripts/taxcalc.py` from the workpaper — never by reading numbers back from IRIS. Build the 116 asset/liability statement and the 116(1) reconciliation; unreconciled must be 0 or the cause explained by the taxpayer, never plugged.

### 4. Year pack / law verification
Load `references/year-pack-2026.md` (or build that year's pack from primary sources for another year). Confirm due date, slabs, rates, IRIS codes, and surcharge/ATL rules and their applicability. Never reuse a prior year's pack unchecked.

### 5. IRIS entry
Load `references/iris-map.md`. Confirm the operating mode with the taxpayer first (D04). Default is human-led: produce a field-by-field sheet (screen, field, code, exact value, source) and the taxpayer enters values and clicks Save. If your host has browser tools and the taxpayer chose assist mode, you may fill screens but still stop at every gate below. Save each tab, capture a screenshot, and download the draft where the portal offers it.

### 6. Pre-submit diff gate
Compare the workpaper / `taxcalc.py` result with the IRIS draft on every total. Any unexplained difference stops the process. Fill `assets/pre-submit-summary.md`, show it to the taxpayer, ask for explicit approval, and record it (`audit.py approve`). Checklist is in `references/audit-trail.md`.

### 7. Submit, e-verify, acknowledge
Only after recorded approval. The taxpayer performs e-verification with their own credential (method chosen in D13). Download the acknowledgment / filed return PDF (114(1) + 116 + 116(1) + attributes), save it to `downloads/`, hash it, confirm it appears in Completed Tasks, and check the Payment tab. Look for the IRIS acknowledgment/reference number; if the PDF does not show one, record "not shown" — never guess.

### 8. Post-filing: ATL, late filing, refund
Load `references/atl-and-atl-u.md`. Check ATL status from official sources. On-time filer: confirm presence. Late filer: put D12 (s.182A surcharge vs free Form ATL-U undertaking) to the taxpayer and explain the 6-month no-property pledge before they choose. Follow the ATL-U procedure and its dated IRIS defect note. Track refund eligibility and IBAN (s.170A) without promising dates.

### 9. Close the audit pack
Update `STATUS.md` to its final state, run `audit.py verify`, keep `manifest.json` current, and give the taxpayer a plain summary of what was filed, what was saved, and what remains open (ATL, refund, unanswered items).

## Never get wrong

- Every income item and WHT credit counted exactly once, with its tax treatment.
- Computed tax and refund equal the IRIS draft; unexplained difference = 0 before submit.
- Correct tax year and period on every sheet, task, and download; never touch another year.
- 116 and 116(1) reconcile to zero or to an explicit explanation.
- No gate crossed without a recorded approval; no secret ever logged.
- Tax law comes from the verified year pack / primary source, dated in the workpaper.

## Files to read as needed

| Load | When |
|---|---|
| `references/decisions.md` | Always, before and during intake; any open question |
| `references/evidence.md` | Phases 1–2 |
| `references/tax-computation.md` | Phase 3 and pre-submit diff |
| `references/wealth-116.md` | Phase 3 and wealth entry |
| `references/iris-map.md` | Phases 5–7 |
| `references/atl-and-atl-u.md` | Phase 8 |
| `references/audit-trail.md` | Always (workspace, log, approvals, PII) |
| `references/year-pack-2026.md` | Phase 4 for TY 2026, or as the template for another year |

Scripts (`python3`, standard library only): `scripts/audit.py`, `scripts/taxcalc.py`, `scripts/check_no_pii.py`. Run `python3 scripts/selfcheck.py --skill-dir .` to verify the package before sharing.
