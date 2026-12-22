# Audit trail, workspace, approvals, and sharing

A filing must be reconstructable months later: what was filed, from which source, by whose approval, and what the portal showed. Keep it simple and append-only.

## 1. Workspace layout

Create per taxpayer per tax year (`scripts/audit.py init <workspace>`; default `~/fbr-tax/<tax-year>/`):

```
<workspace>/
├── decisions.md        # filled copy of assets/decision-register.md
├── audit.jsonl         # append-only, hash-chained action log
├── manifest.json       # file path -> sha256, size, recorded_at
├── STATUS.md           # current phase, open decisions, next action
├── evidence/           # immutable originals (never edit)
├── workpapers/         # extraction tables, classification, taxcalc input/output
├── approvals/          # approval-N.md: exact snapshot shown before each gated action
├── screens/            # dated screenshots (no secrets visible)
├── downloads/          # IRIS draft PDFs, exports, filed return/acknowledgment
└── correspondence/     # drafts and received emails; nothing sent without approval
```

## 2. Audit log (`audit.jsonl`)

Each line is one JSON object; never edit or delete old lines. Corrections are new entries. Fields:

| Field | Meaning |
|---|---|
| `seq` | 1, 2, 3 ... |
| `ts` | UTC ISO-8601 timestamp |
| `actor` | `agent` or `user` |
| `action` | short verb: `phase`, `decision`, `ingest`, `record`, `approval`, `irs_save`, `download`, `note`, `incident` |
| `phase` | phase id or `-` |
| `detail` | human-readable summary (no secrets, no PINs) |
| `files` | list of `{path, sha256}` touched |
| `prev_hash` | previous entry's `hash` (64 zeros for first) |
| `hash` | SHA-256 of the canonical JSON of this entry without `hash` |
| extra keys | e.g. `approved_action`, `snapshot`, `snapshot_sha256`, `approval_text` on approvals |

Commands:

```bash
python3 scripts/audit.py init <workspace>
python3 scripts/audit.py ingest <workspace> <file> [<file>...]     # copy to evidence/, hash, manifest, log
python3 scripts/audit.py record <workspace> <file> [<file>...]     # hash an existing workspace file into manifest
python3 scripts/audit.py log <workspace> --actor agent --action note --phase 2 --detail "..."
python3 scripts/audit.py approve <workspace> --action "submit 114(1)" --snapshot approvals/approval-1.md --approval-text "user said: ..."
python3 scripts/audit.py verify <workspace>                        # verify hash chain + every manifest file
```

`verify` fails if any log line was altered/reordered or any manifest file changed or disappeared. Run it before submission and at close.

## 3. Decisions

- Copy `assets/decision-register.md` to `<workspace>/decisions.md` at intake.
- After each answer: update the table row and append a `decision` entry to `audit.jsonl` naming the decision ID and answer. If an answer changes, append a new entry and mark the old one superseded.

## 4. Approval protocol (irreversible / external actions)

Applies to: submitting 114(1)/116, e-verification, submitting Form ATL-U, generating or paying a PSID, deleting a draft/form/row, uploading documents, sending any email or complaint to FBR, exporting/sharing data.

1. Prepare the exact values/action in `approvals/approval-N.md` (for submission use `assets/pre-submit-summary.md`). Include every amount, the tax year, and the portal action.
2. Show it to the taxpayer in chat or on screen and ask explicitly: "Approve [action] with these exact values? yes/no".
3. Only a clear affirmative answer to this specific request is approval. Silence, an earlier general "go ahead", or a question is not approval.
4. Record with `audit.py approve` (stores snapshot copy + hash + the taxpayer's words). Then perform exactly the approved action.
5. If any value or screen changes after approval, stop; the approval is void; re-prepare and re-ask.

## 5. Pre-submit checklist

- [ ] D01–D10 closed; D13 chosen; D11 checked.
- [ ] `audit.py verify` passes; every evidence file hashed.
- [ ] `taxcalc.py` output matches the workpaper and the IRIS draft on every line; diff = 0.
- [ ] Correct tax year/period shown on portal and downloaded draft.
- [ ] Every income item classified and counted once; every WHT credit counted once; certificates tie.
- [ ] 116 balances (assets − liabilities = net, both years); 116(1) increase ties to inflows − outflows; unreconciled = 0 (or D10 explained).
- [ ] Tax chargeable and refund/payable match; no stale PSID pending.
- [ ] Screenshots saved; secret fields not captured.
- [ ] Pre-submit summary shown; approval recorded.

## 6. Screenshots and downloads

- Save as `screens/YYYY-MM-DD_phase_description.png` (or `.yml` page snapshot if the browser tool provides it).
- Save downloads under `downloads/` with a descriptive date name, then `audit.py record`.
- Never screenshot or copy a field containing password, PIN, OTP, or full IBAN.

## 7. Secrets and personal data

- Passwords, PINs, OTPs, captcha answers: taxpayer only; never in chat, logs, workpapers, screenshots, or shared files.
- Keep CNIC, names, account numbers, employer, income and balances out of this skill folder. Use `scripts/check_no_pii.py <dir>` before sharing the skill or any exported folder.
- Redacted copies: mask CNIC/NTN, names, account numbers, employer, phone/email, and amounts unless the recipient needs them; strip PDF metadata and embedded original file paths where practical.

## 8. Closing

Update `STATUS.md` (filed? acknowledged? ATL state? refund state? open items), run `audit.py verify`, and give the taxpayer a short plain-language handover listing where the acknowledgment and workpapers live.
