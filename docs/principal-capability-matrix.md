# Principal Engineering Capability Matrix

Every mapped skill body was inspected. The disposition records the design
choice from the initial audit; the final column records this checkpoint's
actual file-level coverage and open proof. A workflow is not a runtime
certification. Unattested benchmark and provider claims remain open.

The [upstream component lock](../registry/UPSTREAM_SKILLS_LOCK.json) maps
selected files to canonical skills. It applies to every row using those
canonical skills; other rows gained no upstream component in this phase.
See the [source-by-source review](../UPSTREAM_ENGINEERING_RESEARCH.md)
and [benchmark boundary](../ENGINEERING_BENCHMARK_REPORT.md).

| # | Requested capability | Disposition | Canonical target | File-level result and limits |
|---:|---|---|---|---|
| 1 | `deep-codebase-intelligence` | EXISTING_AND_SUFFICIENT | `codebase-archaeologist-agent` | Input-to-state mapping added |
| 2 | `root-cause-forensics` | EXISTING_AND_SUFFICIENT | `staff-debugger-agent` | Falsifiable hypothesis and first divergence added |
| 3 | `execution-path-tracing` | MERGE_WITH_EXISTING | `staff-debugger-agent` | Ownership trace added |
| 4 | `dependency-graph-analysis` | MERGE_WITH_EXISTING | `principal-architect-agent` | Source-backed graph edges and blind spots added |
| 5 | `blast-radius-analysis` | MERGE_WITH_EXISTING | `production-review` | Impact map and Git scope gate added |
| 6 | `code-invariant-discovery` | MERGE_WITH_EXISTING | `codebase-archaeologist-agent` | Explicit legacy invariants added |
| 7 | `legacy-code-archaeology` | EXISTING_AND_SUFFICIENT | `codebase-archaeologist-agent` | History lookup and characterization added |
| 8 | `minimal-patch-engineering` | EXISTING_AND_SUFFICIENT | `refactoring-coach-agent` | Old/new comparison added |
| 9 | `async-lifecycle-engineering` | EXISTING_NEEDS_UPGRADE | `staff-debugger-agent` | Lifecycle ordering and snapshot fixture added |
| 10 | `race-condition-hunter` | MERGE_WITH_EXISTING | `staff-debugger-agent` | Forced two-flush ordering fixture added |
| 11 | `promise-rejection-safety` | MERGE_WITH_EXISTING | `staff-debugger-agent` | Callback rejection covered synthetically; native JS tests open |
| 12 | `concurrency-correctness` | MERGE_WITH_EXISTING | `staff-debugger-agent` | Two callers and explicit ordering; wider runtime matrix open |
| 13 | `flush-drain-shutdown` | EXISTING_NEEDS_UPGRADE | `staff-debugger-agent` | Pending versus transport shutdown workflow; historical execution open |
| 14 | `streaming-sse-correctness` | EXISTING_NEEDS_UPGRADE | `staff-debugger-agent` | Handler return versus stream completion guidance; SSE fixture open |
| 15 | `cancellation-timeout-propagation` | EXISTING_NEEDS_UPGRADE | `staff-debugger-agent` | Cleanup fixture; Vercel forwarding fixture is synthetic |
| 16 | `resource-leak-detection` | EXISTING_NEEDS_UPGRADE | `performance-sre-agent` | Overload and cleanup method; leak detector not added |
| 17 | `event-delivery-guarantees` | EXISTING_NEEDS_UPGRADE | `backend-engineer-agent` | Per-item ownership; durable-delivery integration proof open |
| 18 | `deadlock-livelock-detection` | MERGE_WITH_EXISTING | `staff-debugger-agent` | Bounded forced schedules; deadlock-specific executable corpus open |
| 19 | `regression-first-engineering` | EXISTING_AND_SUFFICIENT | `test-driven-development` | Same assertion and exact red/green proof workflow added |
| 20 | `red-green-proof` | MERGE_WITH_EXISTING | `test-driven-development` | Hash-bound JUnit target recovery enforced for v2 handoff |
| 21 | `adversarial-test-generation` | MERGE_WITH_EXISTING | `test-architect-agent` | Adverse path method; no exploit or target automation |
| 22 | `boundary-condition-testing` | MERGE_WITH_EXISTING | `test-architect-agent` | Field-presence and error vectors added |
| 23 | `deterministic-async-testing` | EXISTING_NEEDS_UPGRADE | `test-architect-agent` | Barrier-driven fixture passed |
| 24 | `mutation-testing-engineering` | EXISTING_AND_SUFFICIENT | `mutation-testing-strategy` | Existing meaningful surviving-mutant loop; no new runner |
| 25 | `property-based-testing` | EXISTING_AND_SUFFICIENT | `property-based-testing` | Existing invariant/seed/minimization procedure; no new runner |
| 26 | `differential-testing` | MERGE_WITH_EXISTING | `test-architect-agent` | Exact vector comparator added |
| 27 | `fault-injection-engineering` | MERGE_WITH_EXISTING | `test-architect-agent` | In-process rejection/cancellation fixtures; distributed faults open |
| 28 | `integration-harness-engineering` | MERGE_WITH_EXISTING | `test-architect-agent` | Fake transport/clock guidance; portable harness not added |
| 29 | `baseline-failure-classifier` | NEW_IMPLEMENTATION | `scripts/engineering_evidence.py` | JUnit comparison extended to enforce reported totals |
| 30 | `cross-platform-validation` | EXISTING_AND_SUFFICIENT | `cross-language-test-gate` | Existing manifest-driven gates; Windows exercised, Unix unverified locally |
| 31 | `public-api-contract-engineering` | EXISTING_AND_SUFFICIENT | `api-interface-design` | Existing producer/consumer contract with state transition supplement |
| 32 | `backward-compatibility-guardian` | MERGE_WITH_EXISTING | `api-contract-test-generator` | Old-client and old-wire checks added; actual SDK runs open |
| 33 | `cross-sdk-parity` | MERGE_WITH_EXISTING | `cross-language-test-gate` | Exact vector comparison and legacy/unknown cases; multi-SDK execution open |
| 34 | `specification-conformance` | EXISTING_AND_SUFFICIENT | `source-first-api-verifier` | Pinned source/revision guidance inspected and extended |
| 35 | `reserved-field-protection` | MERGE_WITH_EXISTING | `api-contract-test-generator` | Authoritative key collision synthetic fixture |
| 36 | `null-undefined-semantics` | MERGE_WITH_EXISTING | `api-contract-test-generator` | Presence, null, false and zero comparator; legacy field fixture |
| 37 | `protocol-state-machine-engineering` | MERGE_WITH_EXISTING | `api-interface-design` | State and ownership checklist; protocol runner not added |
| 38 | `sdk-version-matrix` | MERGE_WITH_EXISTING | `cross-language-test-gate` | Pinned version pair guidance; support matrix execution open |
| 39 | `mcp-protocol-engineering` | EXISTING_NEEDS_UPGRADE | `source-first-api-verifier` | Pinned MCP state and transport guidance; real runtime matrix open |
| 40 | `feature-flag-evaluation-correctness` | EXISTING_NEEDS_UPGRADE | `api-contract-test-generator` | Three-valued semantics fixture verified against pinned spec |
| 41 | `typed-error-taxonomy` | EXISTING_NEEDS_UPGRADE | `debugging-error-recovery` | Typed taxonomy and synthetic error check |
| 42 | `selective-retry-engineering` | MERGE_WITH_EXISTING | `backend-engineer-agent` | Per-item retry selection fixture |
| 43 | `idempotency-engineering` | MERGE_WITH_EXISTING | `backend-engineer-agent` | Preserve idempotency keys; no system-wide duplicate proof |
| 44 | `partial-failure-recovery` | MERGE_WITH_EXISTING | `backend-engineer-agent` | Partial-success fixture and outcome handling |
| 45 | `error-isolation-boundaries` | MERGE_WITH_EXISTING | `production-review` | Rejecting callback while draining fixture |
| 46 | `handler-chain-preservation` | MERGE_WITH_EXISTING | `production-review` | Existing release review does not cover external handler chain fully |
| 47 | `backpressure-rate-limit-engineering` | EXISTING_NEEDS_UPGRADE | `performance-sre-agent` | Queue limits, cancellation and deadlines guidance added |
| 48 | `performance-regression-analysis` | EXISTING_AND_SUFFICIENT | `performance-optimization` | Existing repeated workload/perf method; no measured new gain |
| 49 | `maintainer-grade-code-review` | EXISTING_AND_SUFFICIENT | `principal-code-reviewer-agent` | Severity and concrete failure schema added |
| 50 | `adversarial-diff-review` | MERGE_WITH_EXISTING | `principal-code-reviewer-agent` | Independent review exercised on current change |
| 51 | `review-thread-resolution` | EXISTING_AND_SUFFICIENT | `pr-review-response-agent` | Existing actionable thread evidence workflow inspected |
| 52 | `semantic-merge-conflict-resolution` | MERGE_WITH_EXISTING | `production-review` | Existing production review still lacks semantic merge regression fixture |
| 53 | `contribution-policy-compliance` | MERGE_WITH_EXISTING | `github-research` | Read contribution policy and competing work before submission |
| 54 | `release-readiness-engineering` | EXISTING_AND_SUFFICIENT | `release-manager-agent` | Prior-release empty range synthetic check and workflow added |
| 55 | `cross-model-code-handoff` | NEW_IMPLEMENTATION | `scripts/engineering_evidence.py` | Git snapshot plus hash-bound reports, fix ancestry and unresolved findings |
| 56 | `independent-model-verification` | EXISTING_NEEDS_UPGRADE | `principal-code-reviewer-agent` | Independent same-model review exercised; cross-provider not run |
| 57 | `blind-engineering-benchmark` | EXISTING_NEEDS_UPGRADE | `benchmarks/run_codex_benchmark.py` | PostHog pins and receipt pair validator; candidate isolation and live run blocked |
| 58 | `model-quality-cost-routing` | BLOCKED_WITH_REASON | `-` | No comparable isolated outcomes to drive a recommendation |
| 59 | `engineering-evidence-verification` | NEW_IMPLEMENTATION | `scripts/engineering_evidence.py` | JUnit structure, path guard and exact vector checks tested |
| 60 | `engineering-failure-memory` | NEW_IMPLEMENTATION | `scripts/engineering_memory.py` | Versioned candidate registry, declared-case validation and reviewed hash ledger; zero promoted |
