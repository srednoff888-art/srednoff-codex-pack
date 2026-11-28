---
name: cross-language-test-gate
description: Use before finishing programming work in any language or framework to pick the right validation gates.
---

# Cross Language Test Gate

## Task Decisions

1. Discover manifests and existing CI commands for each changed language; select the smallest type/build/unit/integration gates covering the contract.
2. Report which changed surfaces were exercised and which toolchains were unavailable; one language's tests do not validate another runtime.

Use this skill for Programming work focused on choose and run the right lint, typecheck, unit, integration, build, and manual validation commands by stack.

## SDK parity

Run the same serialized inputs through version-pinned SDK adapters. Compare externally observable results, not language-specific internals. Keep false/no-match distinct from inconclusive, and compare decoded values and failures as well as happy-path results. Require explicit spec justification for SDK-specific exceptions.

Use `python scripts/engineering_evidence.py compare-vectors expected.json actual.json` from the OS package for exact JSON semantics. In [PostHog SDK spec #251](https://github.com/PostHog/sdk-specs/pull/251), maintainer follow-ups preserve omitted/null/empty legacy inputs while deferring unsupported types. Check both composition with a decisive sibling and behavior under negation. Do not infer conformance of an SDK you did not execute.

## Guardrails

- Do not perform destructive, paid, production, publishing, account-changing, trading, legal, financial, or externally visible actions without explicit confirmation.
- Do not expose secrets, tokens, cookies, private keys, personal data, or confidential business data.
- Do not copy third-party code or assets without license/provenance review.
- If validation is impossible, state why and provide a concrete manual verification path.
