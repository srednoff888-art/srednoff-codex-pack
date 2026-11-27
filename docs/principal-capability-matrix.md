# Principal Engineering Capability Matrix

This is a routing and audit inventory, not a test or implementation claim.
Names in the last column refer to existing local skills unless a path is
shown. MERGE denotes a consolidation target, not a completed rewrite.
NEW_IMPLEMENTATION denotes the Git-state or JUnit comparison component;
handoff narrative, provenance and execution attestation are not verified.
Empirical model routing (58) awaits comparable, measured provider results;
failure memory (60) has no validated promotion mechanism in this checkpoint.
Existing skills marked sufficient cover the procedure, not every runtime.

| # | Requested capability | Disposition | Canonical target or reuse candidate |
|---:|---|---|---|
| 1 | `deep-codebase-intelligence` | EXISTING_AND_SUFFICIENT | `codebase-archaeologist-agent` |
| 2 | `root-cause-forensics` | EXISTING_AND_SUFFICIENT | `staff-debugger-agent` |
| 3 | `execution-path-tracing` | MERGE_WITH_EXISTING | `staff-debugger-agent` |
| 4 | `dependency-graph-analysis` | MERGE_WITH_EXISTING | `principal-architect-agent` |
| 5 | `blast-radius-analysis` | MERGE_WITH_EXISTING | `production-review` |
| 6 | `code-invariant-discovery` | MERGE_WITH_EXISTING | `codebase-archaeologist-agent` |
| 7 | `legacy-code-archaeology` | EXISTING_AND_SUFFICIENT | `codebase-archaeologist-agent` |
| 8 | `minimal-patch-engineering` | EXISTING_AND_SUFFICIENT | `refactoring-coach-agent` |
| 9 | `async-lifecycle-engineering` | EXISTING_NEEDS_UPGRADE | `staff-debugger-agent` |
| 10 | `race-condition-hunter` | MERGE_WITH_EXISTING | `staff-debugger-agent` |
| 11 | `promise-rejection-safety` | MERGE_WITH_EXISTING | `staff-debugger-agent` |
| 12 | `concurrency-correctness` | MERGE_WITH_EXISTING | `staff-debugger-agent` |
| 13 | `flush-drain-shutdown` | EXISTING_NEEDS_UPGRADE | `staff-debugger-agent` |
| 14 | `streaming-sse-correctness` | EXISTING_NEEDS_UPGRADE | `api-contract-test-generator` |
| 15 | `cancellation-timeout-propagation` | EXISTING_NEEDS_UPGRADE | `staff-debugger-agent` |
| 16 | `resource-leak-detection` | EXISTING_NEEDS_UPGRADE | `performance-sre-agent` |
| 17 | `event-delivery-guarantees` | EXISTING_NEEDS_UPGRADE | `backend-engineer-agent` |
| 18 | `deadlock-livelock-detection` | MERGE_WITH_EXISTING | `staff-debugger-agent` |
| 19 | `regression-first-engineering` | EXISTING_AND_SUFFICIENT | `test-driven-development` |
| 20 | `red-green-proof` | MERGE_WITH_EXISTING | `test-driven-development` |
| 21 | `adversarial-test-generation` | MERGE_WITH_EXISTING | `test-architect-agent` |
| 22 | `boundary-condition-testing` | MERGE_WITH_EXISTING | `test-architect-agent` |
| 23 | `deterministic-async-testing` | EXISTING_NEEDS_UPGRADE | `test-architect-agent` |
| 24 | `mutation-testing-engineering` | EXISTING_AND_SUFFICIENT | `mutation-testing-strategy` |
| 25 | `property-based-testing` | EXISTING_AND_SUFFICIENT | `property-based-testing` |
| 26 | `differential-testing` | MERGE_WITH_EXISTING | `test-architect-agent` |
| 27 | `fault-injection-engineering` | MERGE_WITH_EXISTING | `test-architect-agent` |
| 28 | `integration-harness-engineering` | MERGE_WITH_EXISTING | `test-architect-agent` |
| 29 | `baseline-failure-classifier` | NEW_IMPLEMENTATION | `scripts/engineering_evidence.py` |
| 30 | `cross-platform-validation` | EXISTING_AND_SUFFICIENT | `cross-language-test-gate` |
| 31 | `public-api-contract-engineering` | EXISTING_AND_SUFFICIENT | `api-interface-design` |
| 32 | `backward-compatibility-guardian` | MERGE_WITH_EXISTING | `api-contract-test-generator` |
| 33 | `cross-sdk-parity` | MERGE_WITH_EXISTING | `cross-language-test-gate` |
| 34 | `specification-conformance` | EXISTING_AND_SUFFICIENT | `source-first-api-verifier` |
| 35 | `reserved-field-protection` | MERGE_WITH_EXISTING | `api-contract-test-generator` |
| 36 | `null-undefined-semantics` | MERGE_WITH_EXISTING | `api-contract-test-generator` |
| 37 | `protocol-state-machine-engineering` | MERGE_WITH_EXISTING | `api-interface-design` |
| 38 | `sdk-version-matrix` | MERGE_WITH_EXISTING | `cross-language-test-gate` |
| 39 | `mcp-protocol-engineering` | EXISTING_NEEDS_UPGRADE | `source-first-api-verifier` |
| 40 | `feature-flag-evaluation-correctness` | EXISTING_NEEDS_UPGRADE | `api-contract-test-generator` |
| 41 | `typed-error-taxonomy` | EXISTING_NEEDS_UPGRADE | `debugging-error-recovery` |
| 42 | `selective-retry-engineering` | MERGE_WITH_EXISTING | `backend-engineer-agent` |
| 43 | `idempotency-engineering` | MERGE_WITH_EXISTING | `backend-engineer-agent` |
| 44 | `partial-failure-recovery` | MERGE_WITH_EXISTING | `backend-engineer-agent` |
| 45 | `error-isolation-boundaries` | MERGE_WITH_EXISTING | `production-review` |
| 46 | `handler-chain-preservation` | MERGE_WITH_EXISTING | `production-review` |
| 47 | `backpressure-rate-limit-engineering` | EXISTING_NEEDS_UPGRADE | `performance-sre-agent` |
| 48 | `performance-regression-analysis` | EXISTING_AND_SUFFICIENT | `performance-optimization` |
| 49 | `maintainer-grade-code-review` | EXISTING_AND_SUFFICIENT | `principal-code-reviewer-agent` |
| 50 | `adversarial-diff-review` | MERGE_WITH_EXISTING | `principal-code-reviewer-agent` |
| 51 | `review-thread-resolution` | EXISTING_AND_SUFFICIENT | `pr-review-response-agent` |
| 52 | `semantic-merge-conflict-resolution` | MERGE_WITH_EXISTING | `production-review` |
| 53 | `contribution-policy-compliance` | MERGE_WITH_EXISTING | `github-research` |
| 54 | `release-readiness-engineering` | EXISTING_AND_SUFFICIENT | `release-manager-agent` |
| 55 | `cross-model-code-handoff` | NEW_IMPLEMENTATION | `scripts/engineering_evidence.py` |
| 56 | `independent-model-verification` | EXISTING_NEEDS_UPGRADE | `principal-code-reviewer-agent` |
| 57 | `blind-engineering-benchmark` | EXISTING_NEEDS_UPGRADE | `benchmarks/run_codex_benchmark.py` |
| 58 | `model-quality-cost-routing` | BLOCKED_WITH_REASON | `-` |
| 59 | `engineering-evidence-verification` | NEW_IMPLEMENTATION | `scripts/engineering_evidence.py` |
| 60 | `engineering-failure-memory` | BLOCKED_WITH_REASON | `-` |
