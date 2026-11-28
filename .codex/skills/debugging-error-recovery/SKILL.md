---
name: debugging-error-recovery
description: "Use this skill for reproduction, root cause isolation, logs, minimal fixes, regression protection."
---

# Debugging Error Recovery

## Decisions

- Reproduce a failure and isolate its triggering input, state, environment, and minimal code path.
- Separate cause from symptoms; preserve errors and cancellation instead of masking them with broad catches.

## Acceptance

Add a regression for the reproduction and exercise recovery after failure.

## Typed failure discrimination

Test transport failure, decoded application failure and context cancellation independently. Preserve the wrapped cause and machine-readable type. When equality or text changes across versions, classify by the stable public error contract; only named transient classes are retryable.

## Constraints

- Do not patch symptoms before proving the failure mode.
