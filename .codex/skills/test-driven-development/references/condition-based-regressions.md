# Condition-based async regressions

Adapted from Jesse Vincent's MIT Superpowers debugging reference; see
[third-party notices](THIRD_PARTY_NOTICES.md).

Separate synchronization from assertion. Wait for the exact event, queue
submission, or state transition; re-read state on each observation. Register
the listener before the producer can emit, then remove it on success,
timeout and cancellation. Represent a matched condition independently of its
payload: data such as `0`, `false` or the empty string can be valid results.

Preference order:

1. Control the interleaving with a barrier or deferred completion.
2. Await a public event/state signal with a test deadline.
3. If no observable signal exists, bounded polling with a fresh read and
   a useful last-state diagnostic. A deadline is a failure guard, not proof
   elapsed time was necessary.
4. For actual timing contracts, use the native fake clock if suitable,
   explicitly advance it and drain pending work. Do not treat fake-clock
   behavior as proof of OS timer precision or network scheduling.

For an observer-before-producer race, test both orderings separately with
the same expected result or explicitly documented behavior difference.
For a queue drain, force work to arrive after the snapshot before releasing
the initial batch. Reject a test that only waits and observes no failure.
