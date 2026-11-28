"""Check the pinned PostHog base and pair metadata; never run candidate code."""

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from engineering_evidence import git, read_json


def verify_objects(repo, pin):
    revision = pin["revision"]
    if git(repo, "rev-parse", "--verify", "HEAD").decode().strip() != revision:
        raise ValueError("HEAD is not the pinned baseline")
    if git(repo, "rev-parse", "--verify", "HEAD^{tree}").decode().strip() != pin["tree"]:
        raise ValueError("tree does not match")
    for path, oid in pin["blobs"].items():
        if git(repo, "rev-parse", "--verify", f"HEAD:{path}").decode().strip() != oid:
            raise ValueError("pinned blob does not match")
        git(repo, "cat-file", "-e", f"{oid}^{{blob}}")


def validate_pair(pin, control, enhanced):
    metadata = ("model", "runtime", "reasoning", "environment_sha256", "tools_sha256",
                "prompt_sha256", "oracle_sha256", "isolation_profile_sha256")
    for receipt, arm in ((control, "control"), (enhanced, "enhanced")):
        if receipt["arm"] != arm or receipt["base_revision"] != pin["revision"]:
            raise ValueError("unexpected arm or revision")
        for field in metadata + ("patch_sha256", "session"):
            value = receipt[field]
            if not isinstance(value, str) or not value.strip():
                raise ValueError("missing pair field")
            if field.endswith("_sha256") and not re.fullmatch(r"[0-9a-f]{64}", value):
                raise ValueError("invalid pair digest")
    if control["session"] == enhanced["session"] or any(control[k] != enhanced[k] for k in metadata):
        raise ValueError("non-equivalent pair or reused session")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repository", type=Path)
    parser.add_argument("--pair", type=Path, nargs=2, metavar=("CONTROL", "ENHANCED"))
    args = parser.parse_args()
    if not args.repository and not args.pair:
        parser.error("request at least one check")
    pin = read_json(Path(__file__).with_name("posthog-5842-baseline.json"))
    try:
        if args.repository:
            verify_objects(args.repository, pin)
        if args.pair:
            validate_pair(pin, *(read_json(path) for path in args.pair))
    except (KeyError, OSError, TypeError, ValueError, subprocess.CalledProcessError, RecursionError):
        print(json.dumps({"status": "BLOCKED", "scope": "missing or inconsistent objects or pair metadata"}))
        return 2
    print(json.dumps({"status": "PASS", "git_objects_checked": bool(args.repository),
                      "pair_metadata_checked": bool(args.pair),
                      "scope": "does not attest checkout bytes, isolation, patch contents or scores"}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
