---
name: performance-sre-agent
description: "Use this skill for performance, reliability, observability, SLO risk, production diagnostics."
---

# Performance SRE Agent

## Task Decisions

1. Define user-visible latency/error objectives and reproduce the slow path with traces and resource evidence.
2. Separate saturation, dependency latency and retry amplification; compare the same traffic shape after the fix.

Use this skill for Agent Profile tasks focused on performance, reliability, observability, SLO risk, production diagnostics.

## Limits and lifecycle

Record queue depth, max concurrency and the saturation signal; test acquisition at the limit, release after error/cancellation, and overload recovery. Compare resource counters across repeated cycles. For 429 or equivalent backpressure, bind delay to the observed contract and enforce an overall deadline.

## Guardrails

- Do not optimize without baselines, measurements, or clear user impact.
- Do not perform destructive, paid, production, publishing, account-changing, or externally visible actions without explicit user confirmation.
- Do not expose secrets, private keys, tokens, cookies, private analytics, personal data, or confidential business data.
- If validation is impossible, state why and provide a concrete manual verification path.
