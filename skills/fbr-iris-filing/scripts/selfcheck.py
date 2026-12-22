#!/usr/bin/env python3
"""Offline self-checks for the fbr-iris-filing skill package (no network, no real data)."""
from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path


def run(script: Path, *args, expect: int = 0) -> None:
    proc = subprocess.run(
        [sys.executable, str(script), *[str(a) for a in args]],
        capture_output=True, text=True,
    )
    if proc.returncode != expect:
        print(proc.stdout)
        print(proc.stderr, file=sys.stderr)
        raise SystemExit(
            f"FAIL: {script.name} {' '.join(map(str, args))} exited {proc.returncode}, expected {expect}"
        )


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--skill-dir", default=str(Path(__file__).resolve().parent.parent))
    args = ap.parse_args(argv)
    skill = Path(args.skill_dir).resolve()
    scripts = skill / "scripts"

    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    assert text.startswith("---\n"), "SKILL.md frontmatter missing"
    assert "name: fbr-iris-filing" in text and "description:" in text, "SKILL.md metadata missing"
    for ref in [
        "decisions.md", "evidence.md", "tax-computation.md", "wealth-116.md",
        "iris-map.md", "atl-and-atl-u.md", "audit-trail.md", "year-pack-2026.md",
    ]:
        assert (skill / "references" / ref).is_file(), f"missing reference {ref}"

    run(scripts / "taxcalc.py", "--self-test")
    run(scripts / "check_no_pii.py", skill)
    run(scripts / "check_no_pii.py", "--self-test")

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        ws = tmp / "ws"
        run(scripts / "audit.py", "init", ws)

        src = tmp / "doc.txt"
        src.write_text("synthetic evidence\n", encoding="utf-8")
        run(scripts / "audit.py", "ingest", ws, src)

        snapshot = tmp / "snapshot.md"
        snapshot.write_text("Approval request: submit synthetic return\n", encoding="utf-8")
        run(scripts / "audit.py", "approve", ws,
            "--action", "submit synthetic return",
            "--snapshot", snapshot,
            "--approval-text", "user said yes (synthetic)")
        run(scripts / "audit.py", "log", ws,
            "--actor", "agent", "--action", "note", "--phase", "2",
            "--detail", "synthetic note")
        run(scripts / "audit.py", "verify", ws)

        evidence = ws / "evidence" / "doc.txt"
        evidence.write_text("tampered\n", encoding="utf-8")
        run(scripts / "audit.py", "verify", ws, expect=1)

        evidence.write_text("synthetic evidence\n", encoding="utf-8")
        run(scripts / "audit.py", "verify", ws)
        log = ws / "audit.jsonl"
        lines = log.read_text(encoding="utf-8").splitlines()
        lines[0] = lines[0].replace("ingested doc.txt", "ingested doc.txt (altered)")
        log.write_text("\n".join(lines) + "\n", encoding="utf-8")
        run(scripts / "audit.py", "verify", ws, expect=1)

    print("ALL SELF-CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
