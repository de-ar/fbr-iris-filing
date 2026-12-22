# fbr-iris-filing

An open Agent Skill for preparing and filing Pakistani individual income tax returns in **FBR IRIS** — evidence-first, with a complete audit trail and explicit approval gates before any submit, payment, delete, or external message.

## What it does

- Asks the taxpayer every required decision before proceeding (15-point decision register: tax year, residency, income treatment, deductions, wealth statement, late-filing route, approvals, sharing).
- Ingests and hashes source documents (salary certificates, bank/investment statements, WHT certificates), then classifies and reconciles them.
- Independently computes the return (TY 2026 salaried slabs + export services 154A, capital gains 37A, dividend 150) and the wealth statement (116) with its 116(1) reconciliation.
- Maps exact values to IRIS screens and codes, checks the IRIS draft against the independent computation, and blocks on any unexplained difference.
- Stops for recorded, explicit approval before every irreversible action; the taxpayer types their own PIN/OTP.
- Covers post-filing ATL status, late-filer Form ATL-U (s.182A(3)) vs surcharge, and refund follow-up.
- Contains no personal data. Each taxpayer's files live in a separate workspace created at runtime (`~/fbr-tax/<tax-year>/`).

## Install

### GitHub CLI (v2.90+)

```bash
gh skill install de-ar/fbr-iris-filing fbr-iris-filing --agent claude-code --scope user
```

Use the agent id you need (`claude-code`, `opencode`, `codex`, `cursor`, …) and `--scope user` or `--scope project`.

### npx skills (Node.js >= 22.20)

```bash
npx skills add de-ar/fbr-iris-filing --skill fbr-iris-filing -a claude-code
```

### Manual / `.skill` archive

Download `fbr-iris-filing.skill` from [Releases](../../releases/latest) and upload it where your agent manages skills, or copy `skills/fbr-iris-filing/` into your agent's skills directory:

- Claude Code: `~/.claude/skills/fbr-iris-filing/` or `.claude/skills/fbr-iris-filing/`
- OpenCode: `~/.config/opencode/skills/fbr-iris-filing/` or `.opencode/skills/fbr-iris-filing/`
- Other Agent Skills-compatible tools: their documented skills folder (often `.agents/skills/`)

Then ask your agent to "file my Pakistani taxes" or "prepare my FBR IRIS return". See [`skills/fbr-iris-filing/README.md`](skills/fbr-iris-filing/README.md) for details.

## Repository layout

```
skills/fbr-iris-filing/   # SKILL.md, references/, scripts/, assets/, evals/, LICENSE
```

## Verify before trusting

The skill ships self-checks that run offline on synthetic data:

```bash
python3 skills/fbr-iris-filing/scripts/selfcheck.py --skill-dir skills/fbr-iris-filing
```

They cover TY 2026 slab arithmetic, an end-to-end synthetic computation, audit-log hash-chain and manifest tamper detection, and a personal-data scan of the skill folder.

## Scope (v1)

Resident individuals: salary, export of services (154A), capital gains on securities (37A), dividend, profit/bank items, VPS/pension, wealth statement, late filing/ATL/Form ATL-U/refund. Business income, property/rent, agriculture, foreign assets (116A), and non-residents are out of scope — the skill stops and says so.

## Disclaimer

This project is a guide, not legal or tax advice. Tax law, rates, due dates, IRIS screens and forms change frequently; the year pack (TY 2026) and portal map are dated snapshots. Verify current law from primary sources (Finance Act, Income Tax Ordinance 2001, Rules 2002, FBR SROs/circulars, live IRIS) before filing. No warranty is given; see [LICENSE](LICENSE).

## License

MIT — see [LICENSE](LICENSE).
