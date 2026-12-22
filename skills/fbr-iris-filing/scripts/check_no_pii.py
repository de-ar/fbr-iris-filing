#!/usr/bin/env python3
"""Scan a shareable skill folder for personal-data patterns.

Usage: python3 check_no_pii.py [directory] [--self-test]

URLs are stripped before scanning. Flags CNIC / 13-digit runs, other long digit
runs, email addresses, Pakistani mobile numbers and IBANs. Any hit must be
removed from the file, never ignored.
"""
from __future__ import annotations

import argparse
import re
import sys
import tempfile
from pathlib import Path

URL_RE = re.compile(r"https?://\S+")
PATTERNS = {
    "cnic": re.compile(r"(?<!\d)\d{5}-?\d{7}-?\d(?!\d)"),
    "long_digits": re.compile(r"(?<!\d)\d{10,}(?!\d)"),
    "email": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "phone": re.compile(r"(?<!\d)(?:\+92|0092|0)3\d{2}[-\s]?\d{7}(?!\d)"),
    "iban": re.compile(r"\bPK\d{2}[A-Za-z0-9]{16,}\b"),
}
# Metadata injected by `gh skill install` / `npx skills add` into a copy of SKILL.md.
INSTALL_METADATA_RE = re.compile(
    r"^\s+github-(?:path|pinned|ref|repo|repo-id|tree-sha):"
)
SKIP_DIRS = {".git", "__pycache__", "node_modules"}
TEXT_SUFFIXES = {
    ".md", ".txt", ".py", ".json", ".jsonl", ".yaml", ".yml", ".csv",
    ".sh", ".toml", ".xml", ".html", ".js",
}


def scan_text(text: str):
    hits = []
    for lineno, line in enumerate(text.splitlines(), 1):
        if INSTALL_METADATA_RE.match(line):
            continue
        clean = URL_RE.sub("", line)
        for name, rx in PATTERNS.items():
            for m in rx.finditer(clean):
                if name == "long_digits" and len(m.group(0)) == 13:
                    continue  # already reported as cnic
                hits.append((lineno, name, m.group(0)))
    return hits


def scan_dir(root: Path):
    findings = []
    scanned = 0
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix and path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        try:
            raw = path.read_bytes()
        except OSError:
            continue
        if b"\x00" in raw:
            continue
        scanned += 1
        text = raw.decode("utf-8", errors="ignore")
        for lineno, name, value in scan_text(text):
            findings.append((path, lineno, name, value))
    return scanned, findings


def self_test() -> None:
    with tempfile.TemporaryDirectory() as td:
        bad = Path(td) / "bad.md"
        synthetic_cnic = "-".join(["12345", "6789012", "3"])
        synthetic_email = "someone" + "@" + "example.com"
        bad.write_text(f"contact {synthetic_email} id {synthetic_cnic}\n", encoding="utf-8")
        _, hits = scan_dir(Path(td))
        names = {h[2] for h in hits}
        assert "cnic" in names and "email" in names, hits
        good = Path(td) / "good.md"
        synthetic_repo_id = "12345" + "67890"
        good.write_text(
            "clean text\nhttps://example.pk/Docs/202611101511326308File.pdf\n"
            "---\nname: example\nmetadata:\n"
            f'    github-repo-id: "{synthetic_repo_id}"\n---\n',
            encoding="utf-8",
        )
        bad.unlink()
        _, hits = scan_dir(Path(td))
        assert not hits, hits
    print("PII scan self-test OK")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("directory", nargs="?")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args(argv)
    if args.self_test:
        self_test()
        return 0
    root = Path(args.directory) if args.directory else Path(__file__).resolve().parent.parent
    root = root.resolve()
    if not root.is_dir():
        print(f"not a directory: {root}", file=sys.stderr)
        return 2
    scanned, findings = scan_dir(root)
    if findings:
        for path, lineno, name, value in findings[:100]:
            print(f"{path}:{lineno}: {name}: {value}")
        print(f"FAILED: {len(findings)} personal-data hit(s) in {scanned} scanned files",
              file=sys.stderr)
        return 1
    print(f"PII scan OK: {scanned} files scanned in {root}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
