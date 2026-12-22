# fbr-iris-filing

A portable Agent Skill that guides an individual Pakistani taxpayer through preparing and filing an FBR income tax return in IRIS — from raw documents to independent computation, wealth statement (116 + 116(1)), field-by-field entry, approved submission, acknowledgment, and post-filing ATL / late-filer Form ATL-U / refund steps.

It contains no personal data. All taxpayer files live in a separate workspace created at runtime (`~/fbr-tax/<tax-year>/` by default).

This is a guide, not legal or tax advice. Tax rules and IRIS behaviour change; verify the current law and portal before filing.

## Install

### GitHub CLI (v2.90+)

```bash
gh skill install de-ar/fbr-iris-filing fbr-iris-filing --agent claude-code --scope user
```

Replace `--agent claude-code` with another supported agent id if needed (for example `opencode`, `codex`, `cursor`).

### npx skills (Node.js >= 22.20)

```bash
npx skills add de-ar/fbr-iris-filing --skill fbr-iris-filing -a claude-code
```

### Manual / packaged `.skill`

Download `fbr-iris-filing.skill` from the latest GitHub release and upload it where your agent manages skills, or copy the `skills/fbr-iris-filing/` folder into your agent's skills directory:

- Claude Code: `~/.claude/skills/fbr-iris-filing/` (personal) or `.claude/skills/fbr-iris-filing/` (project)
- OpenCode: `~/.config/opencode/skills/fbr-iris-filing/` or `.opencode/skills/fbr-iris-filing/`
- Other Agent Skills-compatible tools: their documented skills folder (often `.agents/skills/`)

Then ask your agent to "file my Pakistani taxes" or "prepare my FBR IRIS return". The skill asks the required decisions, collects and hashes documents, computes and cross-checks the return, and stops for explicit approval before every submit, payment, delete, or external message.

## Requirements

- Python 3 (standard library only) for the bundled scripts.
- `pdftotext` optional, for reading PDF statements.
- The skill is a guide, not legal or tax advice. Verify current law and IRIS behaviour; the portal map and TY 2026 year pack are dated snapshots.

## Self-check

```bash
python3 scripts/selfcheck.py --skill-dir .
```

Runs synthetic arithmetic checks, audit-log round-trip and tamper checks, and a personal-data scan of this folder. No network or real data used.

## Scope (v1)

Resident individuals: salary, export of services (154A), capital gains on securities (37A), dividend, profit/bank items, VPS/pension, wealth statement, late filing/ATL/ATL-U/refund. Business income, property/rent, agriculture, foreign assets (116A), and non-residents are out of scope — the skill stops and says so.

## License

MIT — see [LICENSE](LICENSE).
