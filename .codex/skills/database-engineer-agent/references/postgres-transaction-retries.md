# PostgreSQL: invariant tests and retry boundaries

Pin the isolation level and define the invariant before changing locking.
Read Committed gets a new snapshot for each statement; Repeatable Read gives
a transaction-level snapshot but does not prevent every write skew.
Serializable can reject an otherwise valid attempt and must be paired with
a retry design. This guidance is for PostgreSQL, not a portable SQL claim.

## Reproduce write skew deterministically

In an isolated throwaway database, create a fixture of two on-call staff
rows, both enabled. Use two sessions, both at the isolation level under test.

1. Begin both transactions and read the enabled count in each before either
   writes. Assert that both see two.
2. Each disables a different row, simulating a rule that one staff member
   must remain available. Commit both attempts and capture SQLSTATE and the
   final invariant. At Serializable, expect one original attempt to fail
   with serialization failure, possibly before COMMIT. Do not assert which.
3. Retry the aborted request from a fresh transaction. It now sees one and
   must decline the update. Verify committed effects after both sessions
   finish. Repeatable Read needs a separate constraint or lock protocol for
   this cross-row invariant.

## Retry only the transaction you own

- For `40001`, re-run the whole decision on a new transaction, including
  all reads and any decision about whether to write. Use bounded attempts
  and a deadline. Do not continue inside a transaction already aborted.
- Consider `40P01` separately, with a bounded policy and lock-order review.
  Do not classify every unique-constraint or transport error as retryable.
  Connection loss during COMMIT can leave the outcome unknown.
- Put durable idempotency-key registration and the business write in the
  same transaction, with a uniqueness constraint and request fingerprint.
  A duplicate key with different intent is a conflict, not a success.
- For external side effects, commit an outbox record with the business
  write and use a deduplicating consumer. An outbox is not exactly-once
  delivery. Test a duplicate delivery and a timeout after commit separately.
