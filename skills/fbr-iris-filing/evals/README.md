# Evals (synthetic, offline)

Run the skill against these prompts in a fresh session/workspace and score the expected behaviours below. No live IRIS submission, no real taxpayer data, no network required. Figures are invented.

Suggested routine:
1. Copy the scenario prompt and give it to an agent with the skill installed.
2. Check each expected-behaviour box; note where the agent skipped a question, assumed a treatment, or acted without approval.
3. Run `python3 scripts/selfcheck.py --skill-dir .` for the deterministic checks (arithmetic, audit log tamper detection, PII scan).
4. If you modify the skill, rerun these scenarios.
