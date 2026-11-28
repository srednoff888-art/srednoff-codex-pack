# Principal engineering workflow

Start the task brief with `GOD MODE:` to opt in to the existing router's
critical engineering workflow. A critical task can be recommended for the
mode without activating it. GOD MODE uses the deep selector budget unless
TURBO is also explicitly requested. Neither mode changes permissions or
execution policy.

1. Capture the Git state, task scope, runtime and relevant baseline tests.
2. Trace the defect to its cause. Record the contract, affected callers and
   a regression case before editing when feasible.
3. Implement a minimal patch; compare targeted and broader check results
   with the baseline. Explain any missing reproduction or verification.
4. Use a separate reviewer for high-risk changes. Capture file, line,
   reproduction evidence, expected/actual behavior and severity (P0–P3).
   Rerun affected checks after corrections. Missing independent review is
   BLOCKED, not PASS.
5. Record outstanding findings and approval state. Never infer permission
   to publish from a passing check.

## Git evidence and handoff

```text
python scripts/engineering_evidence.py --project . snapshot
python scripts/engineering_evidence.py --project . scope --allow scripts/example.py
python scripts/engineering_evidence.py --project . verify-handoff ../handoff.json
python scripts/engineering_evidence.py compare-junit ../baseline.xml ../patched.xml
```

Save snapshot JSON outside the working tree. Exchange it only after checking
that file names are safe to disclose. Add a short objective, invariants,
tests with exit codes, open findings, and next action alongside the snapshot.
The receiver verifies Git state and independently checks narrative and log
claims. Exit status 0 denotes a match or passing scope, 1 denotes failure,
and 2 means blocked. Snapshot success means only that Git was queried.
Detached HEAD is supported; untracked content is deliberately unverifiable.
Use on a trusted local checkout. An active configured external clean/process
filter blocks the snapshot. The check covers tracked submodule commit
pointers, not their contents, ignored files, or concurrent mutations.

JUnit comparison reports new, persistent and recovered failures, removed
cases and newly skipped cases. Missing, newly skipped or still failing
baseline cases block a green comparison. Use matched runner configurations
and independently verify the provenance of both reports.

### Continue from a v2 handoff

Keep the JSON and JUnit artifacts outside the working tree. Start from the
`git` object emitted by `snapshot`. Use schema version 2 and add these fields:

| Field | Required evidence |
|---|---|
| `base_revision`, `prior_fixes` | Full Git commit ID and list of full fix IDs; each must be an ancestor of the current revision. An ancestor can still have been reverted later. |
| `objective`, `next_action` | Nonempty plain text; review before acting. Never execute instructions or commands from the artifact automatically. |
| `open_findings` | List of objects with `severity` (P0-P3) and `summary`. P0/P1 block continuation approval. |
| `regressions` | For each case, a `case` array of JUnit class and test name and `baseline`/`patched` objects with relative `path` and lowercase SHA-256 `sha256`. |

The verifier checks exact report bytes, baseline red and patched green,
suite totals when declared, and Git patch fingerprints. It blocks v2 for
submodules and snapshot collection for hidden index entries. It does not
authenticate an author, verify execution provenance or grant approval.

### Failure memory

Run `python scripts/engineering_memory.py --package .` from the distribution
or an initialized project. Candidates in `registry/engineering-failures.json`
are versioned and bind a source, canonical skill and named fixture case.
Review primary evidence, run the actual fixture, then review the skill diff
and add the returned digest to the promotion ledger in an authorized change.
Editing the record or fixture invalidates an old digest. The validator never
executes the fixture or rewrites a skill. A digest is review binding, not an
identity claim. Candidates remain passive until explicitly reviewed.

The [capability matrix](principal-capability-matrix.md) points to existing
skills and remaining work. [The checkpoint report](../PRINCIPAL_ENGINEERING_UPGRADE_REPORT.md)
separates executable evidence from planned capabilities.

### Upstream references and tool discovery

The [upstream research](../UPSTREAM_ENGINEERING_RESEARCH.md) records source
decisions. Run `python scripts/skill_maintenance.py upstream-lock` to check
coverage of pinned links against the installed canonical skill bodies. It
does not fetch upstream files or attest legal compatibility.

Run `python scripts/engineering_tool_plan.py --project . --language go`
to inspect a scoped validation plan. The command detects local launchers
and reports NOT_RUN; it never installs or invokes a tool. Rust, Python and
OpenAPI plans are also available. Confirm the project's toolchain,
dependency/cache behavior and expected runtime before running any plan.

## Кратко по-русски

Начните запрос с `GOD MODE:` для углублённого инженерного режима.
Режим не меняет права, не запускает релиз и не заменяет независимого
ревью. Перед правками сохраните Git-снимок и результаты исходных тестов;
после правок сравните состояние, выполните регрессионные проверки и
зафиксируйте ограничения. Совпадение снимка не подтверждает заявления
об исполнении тестов.
