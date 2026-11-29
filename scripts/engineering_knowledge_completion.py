"""Opt-in completion receipts using Git evidence, not chat or tool transcripts."""

import argparse
from datetime import date
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys

from engineering_evidence import git, repository_root, snapshot, unique_object
from engineering_knowledge import database, fingerprint, identity_digest, private_root, require_id


def project_id(root):
    return hashlib.sha256(os.fsencode(os.path.normcase(root))).hexdigest()


def complete(conn, root, key, *, hook=False):
    row = conn.execute("SELECT base,competency FROM completion_task WHERE project=?", (key,)).fetchone()
    if row is None:
        return {"status": "IDLE"}
    base, competency = row
    if hook:
        state = snapshot(root)
        if state["paths"] or state["revision"] == base:
            return {"status": "WAITING_FOR_COMMIT"}
    identity = fingerprint(root, base)
    if hook:
        final_state = snapshot(root)
        if final_state["paths"] or final_state["revision"] != identity["revision"]:
            return {"status": "WAITING_FOR_COMMIT"}
    changed = tuple(identity["paths"])
    if not any(Path(path).suffix.lower() not in {".md", ".rst", ".txt"} for path in changed):
        if changed:
            conn.execute("DELETE FROM completion_task WHERE project=?", (key,))
        return {"status": "NOT_APPLICABLE", "reason": "no engineering change in bounded range"}
    binding = identity_digest(identity)
    lesson_id = hashlib.sha256(f"completion:v1:{key}:{binding}:{competency}".encode()).hexdigest()
    mode = "deep" if len(changed) > 8 else "standard"
    artifact = {
        "schema_version": 1, "source": "git-completion", "git": identity,
        "facts": {
            "affected_paths": list(changed[:64]), "path_count": len(changed),
            "before_revision": base, "after_revision": identity["revision"],
            "verification": "Git diff identity only; no tests were executed by the completion handler.",
        },
        "unknown": ["user impact", "root cause", "runtime behavior", "chosen trade-offs", "test outcomes"],
        "practice": {
            "invariant": "Identify the externally observable contract and an input that distinguishes the revisions.",
            "regression": "Design a failing-before/passing-after assertion. State one competing cause and a falsifying observation.",
            "interview": "In English, explain the change in three minutes. Separate what Git establishes from what needs test evidence.",
            "vocabulary": ["invariant", "regression", "trade-off", "verification"],
        },
    }
    # Keep source bodies, diffs and transcripts out of persistent learning state.
    artifact["git"] = {field: val for field, val in identity.items() if field != "paths"}
    conn.execute("INSERT OR IGNORE INTO lesson VALUES (?, ?, ?, ?, ?, NULL, ?, ?, '[]')",
                 (lesson_id, competency, binding, mode, date.today().isoformat(), identity["revision"], base))
    conn.execute("INSERT OR IGNORE INTO completion_artifact VALUES (?, ?)",
                 (lesson_id, json.dumps(artifact, ensure_ascii=True)))
    conn.execute("DELETE FROM completion_task WHERE project=?", (key,))
    return {"status": "GENERATED", "id": lesson_id, "mode": mode}


def stop_project(stream):
    raw = stream.read(131073)
    if len(raw) > 131072:
        return None
    event = json.loads(raw, object_pairs_hook=unique_object)
    if (not isinstance(event, dict) or event.get("hook_event_name") != "Stop"
            or event.get("stop_hook_active") is not False or not isinstance(event.get("cwd"), str)):
        return None
    cwd = Path(event["cwd"])
    return cwd if cwd.is_absolute() and cwd.is_dir() else None


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--home", type=Path, default=Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex"))
    commands = parser.add_subparsers(dest="action", required=True)
    begin = commands.add_parser("begin")
    begin.add_argument("--competency", default="regression-design")
    begin.add_argument("--base", help="Explicit pre-task ancestor when adopting an existing task")
    commands.add_parser("complete")
    commands.add_parser("cancel")
    commands.add_parser("stop")
    show = commands.add_parser("show")
    show.add_argument("id")
    args = parser.parse_args(argv)
    try:
        if args.action == "stop":
            args.project = stop_project(sys.stdin)
            if args.project is None:
                return 0
        root = repository_root(args.project).resolve()
        key = project_id(root)
        store = private_root(args.home, root)
        if args.action == "stop" and not (store / "progress.sqlite3").is_file():
            return 0
        with database(store) as conn:
            if args.action == "begin":
                state = snapshot(root)
                if state["paths"] and not args.base:
                    raise ValueError("use an explicit base to adopt a dirty workspace")
                base = args.base or state["revision"]
                fingerprint(root, base)
                competency = require_id(args.competency)
                conn.execute("INSERT INTO completion_task VALUES (?, ?, ?)", (key, base, competency))
                result = {"status": "ARMED", "base": base}
            elif args.action == "cancel":
                conn.execute("DELETE FROM completion_task WHERE project=?", (key,))
                result = {"status": "CANCELED"}
            elif args.action == "show":
                row = conn.execute("SELECT body FROM completion_artifact WHERE lesson=?", (args.id,)).fetchone()
                if row is None:
                    raise ValueError("unknown completion artifact")
                result = json.loads(row[0])
            else:
                result = complete(conn, root, key, hook=args.action == "stop")
        if args.action != "stop":
            print(json.dumps(result, ensure_ascii=True))
        return 0
    except (OSError, ValueError, sqlite3.Error, subprocess.SubprocessError) as exc:
        if args.action == "stop":
            print("EKT completion skipped; use explicit complete to inspect the result.", file=sys.stderr)
        else:
            print(json.dumps({"status": "FAIL", "error_type": type(exc).__name__}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
