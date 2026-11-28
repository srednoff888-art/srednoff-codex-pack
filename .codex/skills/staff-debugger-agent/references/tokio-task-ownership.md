# Tokio: cancellation, ownership, and queue boundaries

Adapted from Seth Hobson's MIT Tokio patterns, see [third-party notices](THIRD_PARTY_NOTICES.md).

1. Identify whether cancellation drops a borrowed future, aborts a task, or
   only stops waiting on a JoinHandle. Dropping a JoinHandle detaches the
   task; dropping a JoinSet aborts its tracked tasks. For graceful shutdown,
   signal first, drain/join, then explicitly abort remaining async work if
   policy allows. A running spawn_blocking closure needs cooperative stop.
2. In tokio::select!, audit each losing branch. If restarting drops
   partial progress, move the progress into caller-owned state and persist it
   across awaits. Treat read_exact/write_all in a recurrent select as suspect;
   verify the exact pinned API's cancellation contract. Test cancellation
   after consuming part of a logical record, not only before the first byte.
3. When a value must survive cancellation of a bounded channel send, wait for
   capacity before moving the value, then commit through the permit. Define
   who owns retries and distinguish "accepted" from "processed".
4. Separate a task's JoinError (panic or abort) from its own Result error.
   Do not flatten them into the same retry class. Do not hold a synchronous
   mutex guard across await; if the operation must span an await, inspect
   lock order, ownership and contention before switching mutex types.
5. Prefer scoped borrowing when work can remain in the same task.
   `tokio::spawn` requires suitable Send and 'static captures; 'static in
   this bound does not mean the task runs forever. Don't add Arc or clone
   solely to suppress a diagnostic without identifying the intended owner.

Use separate tests for cancellation before work, while blocked on capacity,
and after acceptance. Test with a bounded channel of capacity one and explicit
barriers. A passing clean shutdown is not evidence that aborted work had no
side effect. Check production features and runtime before enabling Tokio's
test-time controls or a Loom model.

## Borrowed inputs and thread bounds

- Decide if the lifetime constraint is borrowed-input validity or a task's
  ability to outlive the caller. If the task need not outlive the caller,
  await the future in that scope. If it does, transfer owned input; an
  annotation cannot extend a borrow.
- Audit values kept live across every await in a spawned future. Keep a
  non-Send local in a smaller lexical block if it is only needed before
  suspension. For intentional thread affinity, use the project's local
  executor pattern; do not assert Send to conceal it.
- Send allows transfer; Sync means shared references are Send. Arc does not
  make a non-thread-safe payload safe. Prefer safe ownership and locks;
  do not introduce unsafe trait implementations to fix these diagnostics.
- In select, a disabled branch expression may still be evaluated. Avoid
  starting work in the construction expression when the guard is false;
  put the side effect inside the future. Do not assume select arms run on
  different threads or that biased polling is fair.

The bundled std-only test separates a borrowed projection from work moved
into an owned thread. Run `rustc --test references/rust_ownership.rs -o PATH`
with an output path outside shipped resources, then run that binary.
It does not test Tokio runtime behavior.
