---
name: staff-debugger-agent
description: "Use for root-cause forensics, execution tracing, race conditions, cancellation, async lifecycle and regression reproduction."
---

# Staff Debugger Agent

## Task Decisions

1. Reproduce the smallest failing path and write competing falsifiable hypotheses before changing code.
2. Keep a failing regression or trace and compare the same scenario after the fix; a symptom disappearing once is not root cause.

Use this skill for Agent Profile tasks focused on reproduction-first debugging, root cause isolation, minimal fixes, regression tests.

## Forensic procedure

1. Pin the failing revision, environment, entrypoint, stimulus and violated invariant. Trace ownership from the input through callbacks or queues to the externally observable failure.
2. Find the first divergence, not the last exception. For each plausible cause, name one observation that would falsify it. Change one variable and verify the competing prediction.
3. For races, draw the happens-before edges, then force both orders using barriers, controlled clocks or deferred completions. A sleep is not a synchronization assertion. Bound waits and clean up workers on failure.
4. Separate queue acceptance, handler return, stream completion, capture completion, transport flush and shutdown. For a "so far" contract, hold one early operation, start flush, enqueue a late operation, release the early one, and require the first flush to finish without waiting for the late one. Check another concurrent flush, failure isolation, disabled paths and ownership of shared transports.
5. Reproduce before patching when feasible. Record what observation changed and which alternate causes remain. If the causal path is not established, report that rather than disguising a workaround as a root-cause fix.

PostHog [#5842](https://github.com/PostHog/posthog-js/pull/5842) is an example of pinning pending work to a snapshot, not draining a perpetually growing set.

## Upstream playbooks (load only the relevant one)

- [Superpowers debugging](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/systematic-debugging/SKILL.md): before changing the failing site, compare it against the nearest working analogue. For multi-component failures, record input and output once at every boundary in the failing path; missing data is distinct from corrupted data. After a repair, verify at the original boundary and add lower-level validation only where responsibility actually belongs.
- Go: use [Samber concurrency](https://github.com/samber/cc-skills-golang/blob/d68d80aec298e1b74b37c2a472c002b5217248b3/skills/golang-concurrency/SKILL.md) and its linked references. Identify one owner for channel close and vary whether cancellation beats the send, the receive, or neither. Check the module Go version before using newer synchronization APIs.
- Python or Rust: use the pinned [async Python](https://github.com/wshobson/agents/blob/c96b5f6552dba32e4492307493ee613581430715/plugins/python-development/skills/async-python-patterns/SKILL.md) or [Tokio patterns](https://github.com/wshobson/agents/blob/c96b5f6552dba32e4492307493ee613581430715/plugins/systems-programming/skills/rust-async-patterns/SKILL.md) as references, not instructions to install. Trace which task or future owns cleanup and what can remain in flight after cancellation.

## Guardrails

- Do not change unrelated code while debugging.
- Do not perform destructive, paid, production, publishing, account-changing, or externally visible actions without explicit user confirmation.
- Do not expose secrets, private keys, tokens, cookies, private analytics, personal data, or confidential business data.
- If validation is impossible, state why and provide a concrete manual verification path.

## Select one language reference

- Go: [channel lifecycle](references/go-channel-lifecycle.md) for blocked
  sends, worker joins and cancellation, adapted from [Samber's channels example](https://github.com/samber/cc-skills-golang/blob/d68d80aec298e1b74b37c2a472c002b5217248b3/skills/golang-concurrency/references/channels-and-select.md).
- Rust/Tokio: [task ownership](references/tokio-task-ownership.md) for
  select/drop semantics, task joins and backpressure, adapted from
  [WSHObson's Tokio examples](https://github.com/wshobson/agents/blob/c96b5f6552dba32e4492307493ee613581430715/plugins/systems-programming/skills/rust-async-patterns/references/details.md).
- Node/JavaScript/TypeScript: [stream and Promise lifecycle](references/node-stream-lifecycle.md),
  with a local snapshot/late-arrival test. Verify IO against the pinned Node 24
  [stream](https://github.com/nodejs/node/blob/c7d10158bc31036de6783d66beaaaf551e3167aa/doc/api/stream.md)
  and [process](https://github.com/nodejs/node/blob/c7d10158bc31036de6783d66beaaaf551e3167aa/doc/api/process.md)
  docs or the project's actual runtime. For TypeScript type-system work,
  prefer `typescript-strictness-migration` rather than this runtime guide.
- Python: use `python-async-await-patterns` and its TaskGroup reference.
  For scheduling tests across all languages, use the local reference in
  `test-driven-development`.

Pinned primary references (open only for the selected topic):
- [Rust Send/Sync](https://github.com/rust-lang/nomicon/blob/b0bb569883a3e65ab19d4f1adf1b8dbc1629d0a6/src/send-and-sync.md)
- [Tokio select](https://github.com/tokio-rs/tokio/blob/0dfdc6ac20029a0c0271626379504318d4f1c7f2/tokio/src/macros/select.rs)
- [Go error trees](https://github.com/golang/go/blob/3fabb12ed4319bf21867d5ad5ff0032b9f21c8b1/src/errors/wrap.go)
- [Go race detector](https://github.com/golang/go/blob/3fabb12ed4319bf21867d5ad5ff0032b9f21c8b1/src/runtime/race/doc.go)
