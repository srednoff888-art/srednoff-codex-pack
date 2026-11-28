# Stateful properties, coverage-guided fuzzing, and replay

Choose a correctness oracle before picking a generator. A round trip
can hide a shared encoder/decoder error; anchor it with independently
known wire values or a different small reference algorithm. Confirm the
oracle detects a benign implementation mutation.

- Build valid structures by construction; don't reject almost all inputs
  using assumptions. Separate structured valid cases, boundary cases and
  malformed inputs. For a state machine, generate actions with
  preconditions based on the model, then compare observable state after
  each transition. Use a small model that does not reuse production
  implementation decisions. Include duplicate, empty and terminal states.
- Run property generation and coverage-guided fuzzing as distinct
  evidence. A seed corpus run is not an exploration run. Normalize external
  state and reset it for each iteration; make the target repeatable and
  bound input size and execution time. Keep a minimized case as a named
  regression and replay it on the original and fixed versions.
- For an existing Go fuzz target, first run ordinary `go test` to exercise
  seeds, then use `go test -run='^$' -fuzz='^FuzzName$' -fuzztime=15s`
  in its package when supported. Record elapsed budget and which target
  ran. For an existing FuzzTest harness apply the project's supported
  domains and test flags. Do not provision a new engine just to claim coverage.

Run `node --test references/stateful-queue.test.mjs` for bounded exhaustive
checking of a toy FIFO against an independent model and a mutation.
It is not a fuzzer or a claim about any target's security.
For a coverage-guided example, copy `line_endings_fuzz_test.go` into a
scratch directory, then run ordinary `go test line_endings_fuzz_test.go`
and `go test -run='^$' -fuzz='^FuzzCountCRLF$' -fuzztime=5s -parallel=1
line_endings_fuzz_test.go`. The bounded example compares a single-pass
counter with the independent standard-library subsequence count.
