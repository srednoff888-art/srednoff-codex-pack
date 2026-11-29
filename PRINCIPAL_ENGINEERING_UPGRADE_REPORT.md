# Principal Engineering Upgrade Report

The follow-up learning subsystem has its own
[EKT implementation report](ENGINEERING_KNOWLEDGE_TRANSFER_REPORT.md).
Prior release evidence below describes the original Principal Engineering Pack.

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

## Continuation from 02beed1

The [60-capability file-level matrix](docs/principal-capability-matrix.md)
now records what each existing skill body provides, what changed, and where
executable proof is still missing. Seventeen canonical skill bodies were
upgraded without adding another catalog or duplicate skill.

| Checkpoint | Evidence now | Remaining |
|---|---|---|
| 0 Baseline | All 60 capability mappings and their existing skill bodies inspected. GitHub queried for all 28 requested PRs; two Rust references did not resolve at their listed repository path. | Full upstream diff/review audit outside the selected examples. |
| 1 Integration | Canonical skill aliases and conditional GOD SDK routing; generated index and inventory refreshed. | Empirical routing remains blocked on measured comparable runs. |
| 2 Core skills | Root-cause forensics, forced scheduling, progress boundaries, red/green, differential review and scope procedures updated. | Real language-specific runtime matrix. |
| 3 Advanced skills | Old/new contract checks, wire parity, selective retries, stable typed errors and release-range handling; local synthetic fixtures. | Actual compatibility checks across SDKs and language versions. |
| 4 Portability | V2 handoff verifies Git state, ancestry, patch fingerprints and hash-bound JUnit regression evidence; versioned candidate memory and explicit review-digest ledger. | Provenance and actual provider integration runs; no candidates promoted. |
| 5 Gates | JUnit suite-total reconciliation, exact JSON vector comparators, red/green and unresolved P0/P1 gating, index fail-closed guards. | Root-cause correctness and authorization need trusted evidence/review. |
| 6 Benchmarks | Eight synthetic contract tests, pinned PostHog base and offline pair validation. | Actual historical build and model comparison: existing grader imports candidate code in its own process, so no isolated trial was claimed or run. |
| 7 Deployment | Existing package copy paths carry skill, script, fixture and registry; CI/doctor checks added. An isolated Windows project initialized from 02beed1 then applied 30 updates; its two generated cache files were preserved and its installed memory and fixture suite passed. | Unix runtime and installed provider validation beyond local tests. |
| 8 Review | Separate same-model agent reported two P1 and three P2 findings; targeted fixes cover all five. | No release or remote changes. |

### Source Evidence

GitHub API confirmed PostHog #5842 was merged and based on the requested
`02d707e4898bcf5921ee8b353bd08c07b3ce58df`. The returned commit tree
matches the pinned tree; downloaded blob bytes for five files were hashed
independently using the Git blob format and matched all pinned IDs. That is
object-level validation, not a cloned/installed/running historical package.

| Source inspected | Practical rule exercised locally |
|---|---|
| [PostHog #5842 and snapshot review](https://github.com/PostHog/posthog-js/pull/5842#discussion_r4672729276) | A flush bounded by accepted work must not wait on later work; count two independently staged callers and one rejected callback. |
| [PostHog SDK spec #251, maintainer follow-up](https://github.com/PostHog/sdk-specs/pull/251#discussion_r4705643591) | Preserve missing/null/empty legacy values under this pinned spec; unknown is not false, including under negation. |
| [PostHog #5843, open](https://github.com/PostHog/posthog-js/pull/5843) | Verify that user-provided keys cannot replace authoritative metadata. Treat the PR as a proposal. |
| [Elastic esdiag #470](https://github.com/elastic/esdiag/pull/470) and [#483, open](https://github.com/elastic/esdiag/pull/483) | Retry only per-item transient results; separate typed failure from mutable display text. |
| [Elastic #4245](https://github.com/elastic/elastic-package/pull/4245) and [#4258 feedback, open](https://github.com/elastic/elastic-package/pull/4258#discussion_r4693044980) | Assert effective config when the inherited default differs; pin runner environment in the test. |
| [Sentry #2478 follow-up](https://github.com/getsentry/toolkit/pull/2478#discussion_r4708533370) | An empty inferred range must leave the release untouched; test no write, not just output text. |
| [Vercel #17856, open](https://github.com/vercel/vercel/pull/17856) | Verify cancellation configuration crosses the adapter and preserve absent versus explicit false. This does not prove production cancellation. |

No upstream code was copied into the fixtures; all local examples model
contracts or negative examples, not the complete upstream implementations.

### Reproducible Checks

- `python -m unittest discover -s tests`: 70 passed, 1 Unix-only skip (exit 0).
- `python -m unittest discover -s benchmarks -p 'test_*.py'`: 19 passed (exit 0).
- `python evals/principal_contracts.py`: 8 passed under Windows PowerShell
  5.1 and in the upgraded project (exit 0). An initial doctor integration
  run failed because Windows PowerShell treated unittest's default stderr
  progress as a terminating native error; the installed entrypoint now uses
  stdout and preserves unittest's exit status.
- Skill index, quality report, maintenance inventory freshness, memory
  validator and `git diff --check`: exit 0. No approved memory candidates.
- Final Windows PowerShell `doctor -RunEvals`: exit 0, 48 OK, 0 FAIL,
  1 unchanged old-session warning (17 of 39 entries missing instructions).
  Selector 61/61, security fixtures 18/18, legacy quality modes 5/5 and
  conditional GOD MODE routing passed.
- Selector smoke with deep/max 6 selected the intended staff debugger and
  cross-language gate. Bounded native profile selected 6 of max 8 skills
  (7,221 characters of SKILL.md bodies; no token or ROI claim).

## Upstream-first continuation

Five existing skills now select focused, pinned upstream methodologies.
The [upstream inventory](UPSTREAM_ENGINEERING_RESEARCH.md) and
[file lock](registry/UPSTREAM_SKILLS_LOCK.json) distinguish full path review
from repository-level discovery; no duplicate skill, external reviewer or
third-party installer was activated. The existing GOD MODE router adds
MCP and CI workflows only when relevant. The optional tool planner detects
manifest-scoped commands without running them.

The Python oracle now requires a pinned local Linux Docker image, keeps
expected values outside candidate execution, and does not fall back to a
host process evaluating source. The [benchmark evidence](ENGINEERING_BENCHMARK_REPORT.md)
records what was verified. A separate agent-side boundary is still required
for blind comparisons. No Docker daemon or WSL distro was available here.

Independent review identified three priority issues: agent-side environment
exposure, candidate file validation races, and incorrect attribution of
runtime failures. The pilot now uses an environment allowlist, prohibits
local candidate execution in its instructions, requires Linux descriptor-
relative reads, and records runtime failures as BLOCKED rather than scored
candidate defects. Host/agent isolation remains unverified; the pilot stays
non-publishable. Also added missing-file and input-immutability contract
checks and lock-to-skill-link coverage; updated the pilot commands.

Local validation: Windows clean-install suite, benchmark regressions,
selector, quality modes, upstream lock and generated catalog freshness.
A disposable project initialized from `7f13d71` applied 15 file updates,
preserved both generated profile caches, and passed the installed
upstream lock validator. No global installation changed.

- Final local Python suites: 73 application tests passed / 1 Unix-only skip;
  25 benchmark tests passed / 2 Linux-or-Docker skips.
- Re-fetched pinned GitHub file bytes and independently matched SHA-256 for
  13/13 components. Final doctor: 49 OK, 0 FAIL, 1 unchanged old-session
  warning; selector 61/61, security fixtures 18/18, quality modes 5/5 and
  conditional GOD MODE passed.
- TypeScript MCP async brief: 6 selected skill entrypoints of max 8,
  including the protocol verifier, debugger and TDD; 12,688 entrypoint
  characters. This is not measured model context or token savings.
- Release evidence is still incomplete: no verified live Docker boundary,
  isolated agent-side runtime, historical PostHog build, or live provider
  comparison. No release or remote changes were authorized in this phase.

## Engineering intelligence continuation

Four existing engineering skills and the database specialist now ship
task-local playbooks, not just upstream links. Topics: Go blocked channel
handoff, Tokio task/future ownership, Node stream and Promise completion,
Python TaskGroup/queue cleanup, TypeScript event/payload correlation,
PostgreSQL write skew and retry ownership, and deterministic condition-based
tests. See the [immutable component lock](registry/UPSTREAM_SKILLS_LOCK.json)
for exact source and license scope. Adapted MIT material carries local
third-party notices. No upstream scripts, hooks, dependencies or agents
were installed or run. Benchmark infrastructure was not changed.

Language/risk routing reuses the existing selector and preserves the
negative cases for an ordinary Go phrase and a TypeScript UI label edit.
A disposable profile installed the updated native skills with their
resources. Codex CLI 0.171.0-alpha.13.2 app-server `skills/list` found
all five updated entries enabled from that project's `.agents/skills`.
This is runtime discovery evidence, not model effectiveness evidence.

- Verified all 8 new upstream hashes again against pinned GitHub files;
  the resulting lock contains 21 components.
- Doctor: 49 OK, 0 FAIL, 1 unchanged old-session warning. Selector 61/61,
  security fixtures 18/18, legacy quality modes and GOD MODE passed.
- Windows core suite: 75 passed, one Unix-only skip. Existing benchmark
  suite: 25 passed, two Linux/Docker skips; no benchmark infrastructure
  changed. Node and Python examples each passed from the installed copies.
- Go, Rust and TypeScript compiler checks and PostgreSQL runtime schedules
  were not run here: local compiler/client tools were not found. No claim
  of added Kotlin/JVM, C/C++, compiler, fuzzing or formal-verification coverage.

## Specialist continuation from abe5ef8

Reused four canonical skills for Rust/Go ownership and errors, TypeScript
public contracts, Kotlin/JVM and C/C++ lifetime diagnostics, and stateful
properties/coverage-guided testing. The lock records ten additional pinned
primary references; no upstream executable, restricted C++ text, or new
runtime dependency was shipped. New local fixtures are independently authored.

- Go 1.25.5: the original documented forwarding snippet passed an extracted
  cancellation test; the new typed-error cancellation test passed ten
  runs. Race build blocked by missing `gcc` for cgo. All five fuzz seeds
  passed; the local 5-second CRLF campaign reported 180,780 executions
  without a property failure.
- TypeScript 5.9.3: original block type-checked; new example compiled with
  strict, exact optional and unchecked-index settings and ran on Node 24.
  Removing negative assertions produced precisely TS2322 and TS2345.
- Node checked 364 FIFO traces and rejected the LIFO mutation. The native
  Codex app-server found all four selected skills in a disposable project;
  the TypeScript runtime and FIFO fixtures ran from installed copies.
- Rust, Kotlin/JVM and C/C++ fixtures were not compiled: local toolchains
  not found. No claim about sanitizer runs, real JVM diagnostics, SDK
  compatibility across releases, or race-free behavior.
- 75 core tests and 25 existing benchmark tests passed; 3 platform skips.
  Doctor: 49 OK, 0 FAIL, 1 unchanged old-session warning. Benchmark/Docker
  and orchestration files unchanged. No push or release.
