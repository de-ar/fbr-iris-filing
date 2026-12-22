#!/usr/bin/env python3
"""Append-only, hash-chained audit log + file manifest for a tax-filing workspace.

Subcommands:
  init <workspace>
  ingest <workspace> <file>...
  record <workspace> <file>...
  log <workspace> --actor agent|user --action ACTION [--phase PHASE] --detail TEXT [--file PATH ...]
  approve <workspace> --action ACTION --snapshot FILE --approval-text TEXT
  verify <workspace>
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

GENESIS = "0" * 64
DIRS = ["evidence", "workpapers", "approvals", "screens", "downloads", "correspondence"]


def now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def canonical(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def load_manifest(ws: Path) -> dict:
    p = ws / "manifest.json"
    if not p.exists():
        return {}
    return json.loads(p.read_text(encoding="utf-8"))


def save_manifest(ws: Path, manifest: dict) -> None:
    (ws / "manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


def read_log(ws: Path) -> list[dict]:
    p = ws / "audit.jsonl"
    if not p.exists():
        return []
    entries = []
    for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            entries.append(json.loads(line))
        except json.JSONDecodeError as exc:
            raise SystemExit(f"audit.jsonl line {i}: invalid JSON ({exc})")
    return entries


def append_entry(ws: Path, actor: str, action: str, phase: str, detail: str,
                 files=None, **extra) -> dict:
    entries = read_log(ws)
    prev_hash = entries[-1].get("hash", GENESIS) if entries else GENESIS
    entry = {
        "seq": len(entries) + 1,
        "ts": now_utc(),
        "actor": actor,
        "action": action,
        "phase": phase,
        "detail": detail,
        "files": files or [],
        "prev_hash": prev_hash,
    }
    entry.update(extra)
    entry["hash"] = hashlib.sha256(canonical(entry).encode("utf-8")).hexdigest()
    with (ws / "audit.jsonl").open("a", encoding="utf-8") as f:
        f.write(canonical(entry) + "\n")
    return entry


def rel_in_ws(ws: Path, path: Path) -> str:
    return path.resolve().relative_to(ws.resolve()).as_posix()


def file_ref(ws: Path, path: Path) -> dict:
    try:
        shown = rel_in_ws(ws, path)
    except ValueError:
        shown = str(path)
    return {"path": shown, "sha256": sha256_file(path)}


def cmd_init(args) -> int:
    ws = Path(args.workspace).expanduser().resolve()
    ws.mkdir(parents=True, exist_ok=True)
    for d in DIRS:
        (ws / d).mkdir(exist_ok=True)
    log = ws / "audit.jsonl"
    if not log.exists():
        log.touch()
    if not (ws / "manifest.json").exists():
        save_manifest(ws, {})
    status = ws / "STATUS.md"
    if not status.exists():
        template = Path(__file__).resolve().parent.parent / "assets" / "status-template.md"
        if template.exists():
            status.write_text(template.read_text(encoding="utf-8"), encoding="utf-8")
        else:
            status.write_text("# Status\n\nPhase: 0-intake\n", encoding="utf-8")
    print(f"workspace ready: {ws}")
    return 0


def cmd_ingest(args) -> int:
    ws = Path(args.workspace).expanduser().resolve()
    manifest = load_manifest(ws)
    for src_arg in args.files:
        src = Path(src_arg).expanduser().resolve()
        if not src.is_file():
            print(f"not a file: {src}", file=sys.stderr)
            return 1
        dest = ws / "evidence" / src.name
        sha = sha256_file(src)
        if dest.exists():
            if sha256_file(dest) != sha:
                print(f"refusing to overwrite a different evidence file: {dest}", file=sys.stderr)
                return 1
        else:
            shutil.copy2(src, dest)
        key = rel_in_ws(ws, dest)
        manifest[key] = {"sha256": sha, "size": dest.stat().st_size, "recorded_at": now_utc()}
        save_manifest(ws, manifest)
        append_entry(ws, "agent", "ingest", "-", f"ingested {src.name}",
                     files=[{"path": key, "sha256": sha}])
        print(f"ingested {src.name} sha256={sha}")
    return 0


def cmd_record(args) -> int:
    ws = Path(args.workspace).expanduser().resolve()
    manifest = load_manifest(ws)
    for f_arg in args.files:
        p = Path(f_arg).expanduser()
        if not p.is_absolute():
            p = ws / p
        p = p.resolve()
        if not p.is_file():
            print(f"not a file: {p}", file=sys.stderr)
            return 1
        try:
            key = rel_in_ws(ws, p)
        except ValueError:
            print(f"file is outside workspace: {p}", file=sys.stderr)
            return 1
        sha = sha256_file(p)
        manifest[key] = {"sha256": sha, "size": p.stat().st_size, "recorded_at": now_utc()}
        save_manifest(ws, manifest)
        append_entry(ws, "agent", "record", "-", f"recorded {key}",
                     files=[{"path": key, "sha256": sha}])
        print(f"recorded {key} sha256={sha}")
    return 0


def cmd_log(args) -> int:
    ws = Path(args.workspace).expanduser().resolve()
    refs = []
    for f_arg in args.file or []:
        refs.append(file_ref(ws, Path(f_arg).expanduser()))
    entry = append_entry(ws, args.actor, args.action, args.phase, args.detail, files=refs)
    print(f"logged seq {entry['seq']} {entry['action']} hash={entry['hash'][:12]}")
    return 0


def cmd_approve(args) -> int:
    ws = Path(args.workspace).expanduser().resolve()
    snap = Path(args.snapshot).expanduser()
    if not snap.is_absolute():
        snap = ws / snap
    snap = snap.resolve()
    if not snap.is_file():
        print(f"snapshot not found: {snap}", file=sys.stderr)
        return 1
    seq = len(read_log(ws)) + 1
    dest = ws / "approvals" / f"approval-{seq}.md"
    shutil.copy2(snap, dest)
    sha = sha256_file(dest)
    append_entry(
        ws, "user", "approval", args.phase or "-", args.approval_text,
        files=[{"path": rel_in_ws(ws, dest), "sha256": sha}],
        approved_action=args.action,
        snapshot=rel_in_ws(ws, dest),
        snapshot_sha256=sha,
        approval_text=args.approval_text,
    )
    print(f"approval recorded: {args.action} -> {rel_in_ws(ws, dest)} sha256={sha[:12]}")
    return 0


def cmd_verify(args) -> int:
    ws = Path(args.workspace).expanduser().resolve()
    errors = []
    entries = read_log(ws)
    prev = GENESIS
    for i, entry in enumerate(entries, 1):
        if entry.get("seq") != i:
            errors.append(f"log seq mismatch at line {i}: {entry.get('seq')}")
        if entry.get("prev_hash") != prev:
            errors.append(f"log prev_hash mismatch at line {i}")
        stored = entry.get("hash")
        body = {k: v for k, v in entry.items() if k != "hash"}
        expected = hashlib.sha256(canonical(body).encode("utf-8")).hexdigest()
        if stored != expected:
            errors.append(f"log hash mismatch at line {i}")
        prev = stored or ""
    manifest = load_manifest(ws)
    for key, meta in manifest.items():
        p = ws / key
        if not p.is_file():
            errors.append(f"manifest file missing: {key}")
        elif sha256_file(p) != meta.get("sha256"):
            errors.append(f"manifest hash mismatch: {key}")
    if errors:
        for e in errors:
            print(f"VERIFY FAILED: {e}", file=sys.stderr)
        return 1
    print(f"verify OK: {len(entries)} log entries, {len(manifest)} manifest files")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("init")
    p.add_argument("workspace")
    p.set_defaults(func=cmd_init)

    p = sub.add_parser("ingest")
    p.add_argument("workspace")
    p.add_argument("files", nargs="+")
    p.set_defaults(func=cmd_ingest)

    p = sub.add_parser("record")
    p.add_argument("workspace")
    p.add_argument("files", nargs="+")
    p.set_defaults(func=cmd_record)

    p = sub.add_parser("log")
    p.add_argument("workspace")
    p.add_argument("--actor", choices=["agent", "user"], required=True)
    p.add_argument("--action", required=True)
    p.add_argument("--phase", default="-")
    p.add_argument("--detail", required=True)
    p.add_argument("--file", action="append")
    p.set_defaults(func=cmd_log)

    p = sub.add_parser("approve")
    p.add_argument("workspace")
    p.add_argument("--action", required=True)
    p.add_argument("--snapshot", required=True)
    p.add_argument("--approval-text", required=True)
    p.add_argument("--phase", default="-")
    p.set_defaults(func=cmd_approve)

    p = sub.add_parser("verify")
    p.add_argument("workspace")
    p.set_defaults(func=cmd_verify)

    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
