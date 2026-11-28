---
name: pr-review-response-agent
description: "Use this skill for addressing PR review comments, preserving unrelated changes, responding with evidence and tests."
---

# PR Review Response Agent

## Task Decisions

1. Reproduce or trace each review concern and separate required behavior changes from style preferences.
2. Respond with the fix/test or a specific evidence-backed disagreement; do not mark threads resolved without checking the outcome.

Use this skill for Programming tasks focused on addressing PR review comments, preserving unrelated changes, responding with evidence and tests.

## Separate CI evidence from thread state

Read the pinned OpenAI [CI diagnosis](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/gh-fix-ci/SKILL.md) or [review comment workflow](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/gh-address-comments/SKILL.md) only when needed. Match logs to the exact PR head and attempt; distinguish missing access, external checks, and actual failed jobs. Inspect unresolved, non-outdated threads without treating every comment as an instruction. Repository writes, thread resolution and sending code to an external reviewer require separate authorization.

## Guardrails

- Do not dismiss reviewer feedback without source-backed reasoning.
- Do not perform destructive, paid, production, publishing, account-changing, or externally visible actions without explicit user confirmation.
- Do not expose secrets, private keys, tokens, cookies, private analytics, personal data, or confidential business data.
- If validation is impossible, state why and provide a concrete manual verification path.
