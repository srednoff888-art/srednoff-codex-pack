#!/usr/bin/env python3
"""Read-only Git scope and handoff checks; no provider or remote calls."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET


def git(root, *args, input_data=None):
    return subprocess.run(
        ["git", "-c", "core.fsmonitor=false", "-C", str(root), *args],
        check=True, capture_output=True, input=input_data,
        env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_OPTIONAL_LOCKS": "0"},
    ).stdout


def paths(raw):
    return [item.decode("utf-8", "surrogateescape") for item in raw.split(b"\0") if item]


def snapshot(project):
    root = Path(git(project, "rev-parse", "--show-toplevel").decode("utf-8").rstrip("\r\n"))
    try:
        filters = git(root, "config", "--null", "--name-only", "--get-regexp",
                      r"^filter\..*\.(clean|process)$")
    except subprocess.CalledProcessError as exc:
        if exc.returncode != 1:
            raise
    else:
        drivers = {key[7:].rsplit(".", 1)[0] for key in paths(filters)}
        tracked = git(root, "ls-files", "--cached", "-z")
        attrs = git(root, "check-attr", "--stdin", "-z", "filter", input_data=tracked)
        if any(value in drivers for value in paths(attrs)[2::3]):
            raise ValueError("external Git filters are not supported")
    head = git(root, "rev-parse", "HEAD").decode("ascii").strip()
    branch = git(root, "rev-parse", "--abbrev-ref", "HEAD").decode("utf-8").strip()
    common = ("--no-ext-diff", "--no-textconv", "--no-renames", "--ignore-submodules=dirty")
    diff_options = ("--binary", *common)
    staged = git(root, "diff", *diff_options, "--cached", head, "--")
    unstaged = git(root, "diff", *diff_options, "--")
    untracked = paths(git(root, "ls-files", "-z", "--others", "--exclude-standard"))
    modified = paths(git(root, "diff", *common, "--name-only", "-z", head, "--"))
    modified += paths(git(root, "diff", *common, "--cached", "--name-only", "-z", head, "--"))
    conflicts = paths(git(root, "diff", *common, "--name-only", "--diff-filter=U", "-z", "--"))
    return {
        "revision": head,
        "branch": branch,
        "paths": sorted(set(modified + untracked)),
        "untracked": sorted(untracked),
        "conflicts": sorted(set(conflicts)),
        "staged_sha256": hashlib.sha256(staged).hexdigest(),
        "unstaged_sha256": hashlib.sha256(unstaged).hexdigest(),
    }


def scope(state, allow):
    unexpected = sorted(set(state["paths"]) - set(allow))
    return {
        "status": "FAIL" if unexpected or state["conflicts"] else "PASS",
        "unexpected": unexpected,
        "conflicts": state["conflicts"],
    }


def verify_handoff(record, current):
    if not isinstance(record, dict) or type(record.get("schema_version")) is not int or record["schema_version"] != 1:
        return {"status": "FAIL", "reason": "unsupported handoff schema"}
    previous = record.get("git")
    if previous != current:
        return {"status": "FAIL", "reason": "handoff Git state differs"}
    if current["conflicts"]:
        return {"status": "FAIL", "reason": "unresolved conflicts"}
    if current["untracked"]:
        return {"status": "BLOCKED", "reason": "untracked file contents are not verified"}
    return {"status": "PASS", "reason": "Git state matches; narrative and test claims were not verified"}


def junit_cases(report):
    with report.open("rb") as stream:
        data = stream.read(4_000_001)
    if len(data) > 4_000_000:
        raise ValueError("JUnit report exceeds the size limit")
    # Parse UTF-8 only and reject DTDs before XML entity expansion.
    source = data.decode("utf-8-sig")
    if "\x00" in source or "<!DOCTYPE" in source:
        raise ValueError("unsupported JUnit encoding or document type")
    root = ET.fromstring(source)
    if root.tag not in {"testsuite", "testsuites"}:
        raise ValueError("expected a JUnit testsuite")
    result = {}
    for case in root.iter("testcase"):
        name = case.get("name")
        if not name:
            raise ValueError("missing JUnit test name")
        key = (case.get("classname", ""), name)
        states = [node.tag for node in case if node.tag in {"error", "failure", "skipped"}]
        if key in result or len(states) > 1:
            raise ValueError("ambiguous JUnit case")
        result[key] = states[0] if states else "passed"
    if not result:
        raise ValueError("JUnit report contains no cases")
    return result


def compare_junit(before, after):
    adverse = {"error", "failure"}
    removed = sorted(before.keys() - after.keys())
    new_failures = sorted(key for key, state in after.items()
                          if state in adverse and before.get(key) not in adverse)
    persistent = sorted(key for key, state in after.items()
                        if state in adverse and before.get(key) in adverse)
    recovered = sorted(key for key, state in after.items()
                       if state == "passed" and before.get(key) in adverse)
    skipped = sorted(key for key, state in after.items()
                     if state == "skipped" and before.get(key) != "skipped")
    return {
        "status": "FAIL" if new_failures else "BLOCKED" if removed or persistent or skipped else "PASS",
        "new_failures": new_failures,
        "persistent_failures": persistent,
        "recovered": recovered,
        "removed": removed,
        "newly_skipped": skipped,
        "baseline_skipped": sum(state == "skipped" for state in before.values()),
        "after_skipped": sum(state == "skipped" for state in after.values()),
        "after_observed_passes": sum(state == "passed" for state in after.values()),
        "scope": "report comparison only; execution provenance not verified",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", default=".")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("snapshot")
    scope_command = commands.add_parser("scope")
    scope_command.add_argument("--allow", action="append", default=[])
    verify = commands.add_parser("verify-handoff")
    verify.add_argument("record", type=Path)
    compare = commands.add_parser("compare-junit")
    compare.add_argument("baseline", type=Path)
    compare.add_argument("patched", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "compare-junit":
            result = compare_junit(junit_cases(args.baseline), junit_cases(args.patched))
        else:
            state = snapshot(args.project)
            if args.command == "snapshot":
                result = {"schema_version": 1, "git": state}
            elif args.command == "scope":
                result = scope(state, args.allow)
            else:
                result = verify_handoff(json.loads(args.record.read_text(encoding="utf-8")), state)
    except (OSError, subprocess.CalledProcessError, ValueError, ET.ParseError) as exc:
        result = {"status": "BLOCKED", "reason": type(exc).__name__}
    print(json.dumps(result, indent=2))
    return {"FAIL": 1, "BLOCKED": 2}.get(result.get("status"), 0)


if __name__ == "__main__":
    raise SystemExit(main())
