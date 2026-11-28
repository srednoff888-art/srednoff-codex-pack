---
name: source-first-api-verifier
description: Use when implementing with APIs, SDKs, libraries, frameworks, or project-local contracts that may differ from memory or have changed recently.
---

# Source First API Verifier

## Task Decisions

1. Check the exact installed SDK and current official endpoint/schema before writing an integration.
2. Record a minimal request/response contract and test unsupported fields and failure modes; never infer API support from UI availability.

Use this skill for Programming work focused on check local source, installed package docs, types, and official docs before coding against memory.

## Protocol evidence

For MCP, pin the protocol revision and client/server SDK versions. Compare routing, initialization and notification rules with that revision, not current examples. Verify stream completion, session lifecycle, cancellation and errors separately. A passing mocked tool handler does not prove transport interoperability.

## MCP revision references

For a negotiated 2025-11-25 session, consult the [pinned lifecycle](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/fdc75bd0668db05f5b43e4fc76c2e5aa54296a42/docs/specification/2025-11-25/basic/lifecycle.mdx). Use the matching official specification when the revision differs. Verify initialization, timeout and cancellation using the actual SDK and transport versions; an SDK default timeout is not the protocol contract. For tool design and evaluation ideas, use [Anthropic's MCP builder](https://github.com/anthropics/skills/blob/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/mcp-builder/SKILL.md) as a reference only; reuse the project's own client, test fixtures and authorization model.

## Guardrails

- Do not perform destructive, paid, production, publishing, account-changing, trading, legal, financial, or externally visible actions without explicit confirmation.
- Do not expose secrets, tokens, cookies, private keys, personal data, or confidential business data.
- Do not copy third-party code or assets without license/provenance review.
- If validation is impossible, state why and provide a concrete manual verification path.
