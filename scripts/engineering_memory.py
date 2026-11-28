"""Validate opt-in engineering failure evidence without loading it into prompts."""

import argparse
import ast
import hashlib
import json
from pathlib import Path
import re

from engineering_evidence import local_file, read_json


def validate(root, catalog, approvals):
    if (type(catalog["schema_version"]) is not int or catalog["schema_version"] != 1
            or type(approvals["schema_version"]) is not int or approvals["schema_version"] != 1):
        raise ValueError("unsupported memory schema")
    waiting, promoted, used, fixtures = [], [], set(), {}
    decisions = approvals["reviewed_hashes"]
    if not isinstance(decisions, dict) or not isinstance(catalog["failures"], list):
        raise ValueError("invalid catalog")
    for entry in catalog["failures"]:
        key = entry["id"]
        version = entry["version"]
        if not re.fullmatch(r"[a-z][a-z0-9-]{2,63}", key) or type(version) is not int or version < 1:
            raise ValueError("invalid record identity")
        if key in used:
            raise ValueError("duplicate failure")
        used.add(key)
        for field in ("pattern", "trigger", "consequence", "detection", "prevention"):
            if not isinstance(entry[field], str) or not entry[field].strip():
                raise ValueError("empty failure field")
        if not isinstance(entry["sources"], list) or not entry["sources"] or not all(
            re.fullmatch(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/pull/\d+(#discussion_r\d+)?", source)
            for source in entry["sources"]
        ):
            raise ValueError("expected GitHub PR evidence")
        skill = entry["skill"]
        if not re.fullmatch(r"[a-z0-9-]+", skill):
            raise ValueError("invalid canonical skill")
        for directory in (".codex/skills", ".codex/srednoff-os/library", "skills", "srednoff-os/library"):
            try:
                local_file(root, f"{directory}/{skill}/SKILL.md")
                break
            except ValueError:
                continue
        else:
            raise ValueError("canonical skill not found")
        fixture = entry["fixture"]
        if not re.fullmatch(r"evals/[a-z0-9_]+\.py", fixture):
            raise ValueError("invalid regression fixture path")
        fixture_path = local_file(root, fixture)
        case = entry["case"]
        if not isinstance(case, str) or not re.fullmatch(r"[A-Za-z_]\w*\.test_\w+", case, re.ASCII):
            raise ValueError("invalid regression case")
        if fixture_path not in fixtures:
            with fixture_path.open("rb") as stream:
                body = stream.read(1_000_001)
            if len(body) > 1_000_000:
                raise ValueError("oversize fixture")
            body = body.replace(b"\r\n", b"\n")
            tree = ast.parse(body)
            cases = {f"{cls.name}.{method.name}" for cls in tree.body if isinstance(cls, ast.ClassDef)
                     for method in cls.body if isinstance(method, (ast.FunctionDef, ast.AsyncFunctionDef))}
            fixtures[fixture_path] = hashlib.sha256(body).digest(), cases
        fixture_sha, cases = fixtures[fixture_path]
        if case not in cases:
            raise ValueError("fixture case not found")
        payload = json.dumps(entry, sort_keys=True, ensure_ascii=True, separators=(",", ":")).encode()
        digest = hashlib.sha256(payload + fixture_sha).hexdigest()
        if key in decisions:
            if decisions[key] != digest:
                raise ValueError("stale promotion review")
            promoted.append(key)
        else:
            waiting.append({"id": key, "review_digest": digest})
    if decisions.keys() - used:
        raise ValueError("promotion for an unknown failure")
    return {"status": "PASS", "review_required": waiting, "promoted": promoted,
            "scope": "structure and review binding only; no rules applied or reviewer identity attested"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        memory = args.package / "registry" / "engineering-failures.json"
        reviews = args.package / "registry" / "engineering-failure-promotions.json"
        result = validate(args.package, read_json(memory), read_json(reviews))
    except (KeyError, TypeError, ValueError, OSError, RecursionError, SyntaxError) as exc:
        result = {"status": "FAIL", "reason": str(exc) if type(exc) is ValueError else type(exc).__name__}
    print(json.dumps(result, indent=2))
    return int(result["status"] != "PASS")


if __name__ == "__main__":
    raise SystemExit(main())
