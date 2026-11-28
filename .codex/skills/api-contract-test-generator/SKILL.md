---
name: api-contract-test-generator
description: "Use this skill for OpenAPI, JSON schema, typed clients, contract tests, compatibility assertions."
---

# API Contract Test Generator

## Task Decisions

1. Derive request/response cases from the pinned schema, including null versus missing, pagination, validation and compatibility boundaries.
2. Test both producer and consumer behavior; do not update golden snapshots simply to accept an unexpected API change.

Use this skill for Programming tasks focused on OpenAPI, JSON schema, typed clients, contract tests, compatibility assertions.

## Compatibility matrix

Pin the old consumer, old/new producer, transport/schema version and expected wire outcomes. Run old-client/new-server before accepting an additive contract; inspect strict unknown-field and enum handling, positional or named arguments, defaults, required/optional distinctions and typed errors. Keep compile-time compatibility checks separate from runtime replay.

Include omitted, null, empty, false and zero as separate vectors unless the pinned contract intentionally equates them. When accepting extension fields, test collisions in both insertion orders: custom metadata must not replace authoritative values unless the API explicitly delegates ownership. Do not update a golden file until the changed behavior is approved.

## Guardrails

- Do not generate tests that assert stale or undocumented behavior as a contract.
- Do not perform destructive, paid, production, publishing, account-changing, or externally visible actions without explicit user confirmation.
- Do not expose secrets, private keys, tokens, cookies, private analytics, personal data, or confidential business data.
- If validation is impossible, state why and provide a concrete manual verification path.
