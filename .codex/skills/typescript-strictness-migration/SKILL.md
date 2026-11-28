---
name: typescript-strictness-migration
description: "Use this skill for TypeScript strict mode, noImplicitAny, type narrowing, migration sequencing, typed APIs."
---

# Typescript Strictness Migration

## Task Decisions

1. Scope stricter settings to a package or boundary and replace unsafe casts with runtime validation or useful type constraints.
2. Test emitted/runtime behavior and public type compatibility; do not hide remaining errors behind broad suppressions.

Use this skill for Programming tasks focused on TypeScript strict mode, noImplicitAny, type narrowing, migration sequencing, typed APIs.

## Guardrails

- Do not silence type errors with broad any or unchecked assertions unless justified.
- Do not perform destructive, paid, production, publishing, account-changing, or externally visible actions without explicit user confirmation.
- Do not expose secrets, private keys, tokens, cookies, private analytics, personal data, or confidential business data.
- If validation is impossible, state why and provide a concrete manual verification path.

When changing typed event payloads, exported API shapes or conditional
types, use the local [type contract playbook](references/type-contract-boundaries.md),
adapted from [WSHObson's worked examples](https://github.com/wshobson/agents/blob/c96b5f6552dba32e4492307493ee613581430715/plugins/javascript-typescript/skills/typescript-advanced-types/references/details.md).
Runtime decoding and compiler tests prove different properties.

Pinned primary references (open only for the selected topic):
- [TypeScript 5.9 built-in types](https://github.com/microsoft/TypeScript/blob/c63de15a992d37f0d6cec03ac7631872838602cb/src/lib/es5.d.ts)
