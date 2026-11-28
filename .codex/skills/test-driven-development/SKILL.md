---
name: test-driven-development
description: "Use this skill for unit tests, regression tests, red-green-refactor workflow, testable design."
---

# Test Driven Development

## Decisions

- Start with an observable failure or requirement and a test that discriminates correct behavior.
- Keep tests independent of implementation structure; use the existing test framework and smallest useful scope.

## Acceptance

Demonstrate red/green and run neighboring regressions after the change.

## Regression proof

Run the same behavioral assertion on the original and patched revisions with equivalent fixtures and runner options. Record the exact failing case and expected/observed result. A compiler error, missing dependency, unrelated timeout, removed case or new skip is not valid red-green proof. If a clean baseline cannot be reconstructed, state which causal evidence substitutes for it.

Where the runner exports JUnit, run `python scripts/engineering_evidence.py compare-junit baseline.xml patched.xml` from the Srednoff OS package. Require the target test in the recovered list and disclose any unaffected pre-existing skips. Treat the comparison as artifact analysis, not execution attestation.

## Constraints

- Do not add brittle tests that only assert implementation details.
