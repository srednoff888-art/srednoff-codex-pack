# Principal Engineering Upgrade Report

## Baseline

- Active implementation checkout: `codex/november-os-refresh`, clean at
  `9adc22a9a69cc9bd34e6684849ee9f4ce160557b`, matching public upstream HEAD.
  The launch folder is not a Git repository. The commercial checkout is
  separate and excluded.
- Windows, Git 2.54.0.windows.1, Python 3.13.14, PowerShell 7.6.9;
  Windows PowerShell also exercised the mode eval script.
- Repository inventory: 416 tracked SKILL.md files. Startup reported 422
  discovered skills and a 4,500-record script-only kernel. These are distinct
  counts. A bounded native profile was generated; no broad library activated.
- Initial Python suite: exit 0, 56 passed, one Unix-only test skipped.
- [Codex upstream](https://github.com/srednoff888-art/srednoff-os) and
  [Claude upstream](https://github.com/srednoff888-art/srednoff-os-for-claude)
  inspected read-only. Claude HEAD was
  `d529213735d5ed2cf4c8cb80c4c43ce5ce788263`. Its separate registry,
  doctor/evals, routers and benchmark entrypoint are not imported or claimed
  compatible. No upstream changes.

## Checkpoints

| # | State | Evidence / follow-up |
|---|---|---|
| 0 | Partial | Git/tool/test baseline captured; [60-row audit](docs/principal-capability-matrix.md); complete file-level and historical PR audit remains open. |
| 1 | Partial | Reuse Python test discovery, existing PowerShell routers and current skills. Registry integration beyond mode-specific routing remains open. |
| 2 | Partial | Synthetic pending-event flush test; reuse existing codebase, debugging and TDD skills. Wider language fixtures not run. |
| 3 | Partial | Contract/reliability/review candidates mapped, not reimplemented or independently proved sufficient. |
| 4 | Partial | Git snapshot, patch fingerprint and verification. No provider adapter verification, empirical model routing, or failure-memory promotion. |
| 5 | Partial | Explicit GOD MODE and domain propagation, compatibility evals, scope and JUnit comparison. Root-cause, report provenance and human-approval gates remain procedural. |
| 6 | Partial | Synthetic fixture and existing harness tests pass. No isolated model trial or historical repository execution. |
| 7 | Partial | Existing test discovery picks up new suites; Windows bootstrap tests ran. New installed-runtime and Linux/macOS compatibility not certified. |
| 8 | Not release-ready | Local changes only; no push, deployment, version bump or release. |

## Design and Evidence

- `scripts/srednoff-os-mode-router.ps1` and the domain router expose the
  explicit GOD command, a non-activating recommendation, current deep/TURBO
  budgets, three existing workflow packs and an extended gate list.
- `scripts/engineering_evidence.py` validates scope or stale Git handoff
  state. It emits paths and hashes, not raw diffs, secrets, or logs. Ignored
  and untracked file content and test claims are not attested. No provider
  calls, new dependencies, changes to hooks, or authorization escalations.
  JUnit comparison distinguishes new and persistent failures, recoveries,
  removals and skips; it is not execution attestation.
- Independent same-model reviewer identified three issues: critical gates
  not applied to neutral briefs, suppressed tracked gitlink changes, and
  externally configured Git filters. Fixed them and ran focused regressions.
- `tests/test_engineering_evidence.py` exercises scoped staged and untracked
  changes, stale content and invalid schema. `scripts/test-srednoff-os-quality-modes.ps1`
  exercises legacy and GOD routing.
- `benchmarks/test_principal_flush_fixture.py` checks a synthetic async
  contract with and without a wait for pending delivery; no sleep ordering.
  GitHub metadata for [PostHog #5842](https://github.com/PostHog/posthog-js/pull/5842)
  reports MERGED and base `02d707e4898bcf5921ee8b353bd08c07b3ce58df`.
  The historical source snapshot, hidden-test isolation and other PR candidates
  are not validated by this fixture.
- `docs/principal-engineering.md` and `.agent/PLANS.md` document usage and
  link this checkpoint; no new duplicate skill bodies.

## Validation

| Command | Exit | Outcome |
|---|---:|---|
| `python -m unittest discover -s tests` | 0 | 62 passed, one Unix-only skip (before the two JUnit comparison tests) |
| `python -m unittest discover -s tests -p test_engineering_evidence.py -v` | 0 | 8 passed on final evidence code, including both JUnit tests |
| `python -m unittest discover -s benchmarks -p 'test_*.py' -v` | 0 | 10 passed, including synthetic flush contract |
| `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/test-srednoff-os-quality-modes.ps1` | 0 | All five legacy fixtures and new mode/domain checks; initial invocation without process-local policy override was denied |
| Matrix link check | 0 | All 60 rows present and all declared targets resolve |
| `git diff --check` | 0 | No whitespace errors in tracked diff at validation |
| `scripts/srednoff-os-doctor.ps1 -ProjectPath . -RunEvals` | 0 | 46 OK, 0 FAIL, 1 WARN: 17 of 39 old session entries lack Srednoff instructions; no bulk sync performed |

No claims about token savings, cost, model quality gains or production
readiness. Resume with verifiable evidence states and contract checks, then
provider/benchmark isolation and portability coverage. Do not promote
unverified historical anecdotes into rules.
