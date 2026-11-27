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

The [capability matrix](principal-capability-matrix.md) points to existing
skills and remaining work. [The checkpoint report](../PRINCIPAL_ENGINEERING_UPGRADE_REPORT.md)
separates executable evidence from planned capabilities.

## Кратко по-русски

Начните запрос с `GOD MODE:` для углублённого инженерного режима.
Режим не меняет права, не запускает релиз и не заменяет независимого
ревью. Перед правками сохраните Git-снимок и результаты исходных тестов;
после правок сравните состояние, выполните регрессионные проверки и
зафиксируйте ограничения. Совпадение снимка не подтверждает заявления
об исполнении тестов.
