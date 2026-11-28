# Kotlin/JVM: coroutine lifetime and production diagnostics

- Select `coroutineScope` when sibling failure invalidates the whole result;
  select `supervisorScope` only for genuinely independent children and
  make each failure observable. With a supervisor, a failed `async` needs
  an `await` or an explicit failure policy. Do not detach work just to make a
  parent return sooner.
- Cancellation is cooperative. Retain `CancellationException` after
  cleanup; blocking JVM calls may need an interruptible adapter supported
  by that library. A dispatcher switch alone does not guarantee interruption.
- Use the same TestCoroutineScheduler for injected test dispatchers.
  StandardTestDispatcher queues newly launched work; `runCurrent` advances
  ready tasks, not virtual time. Virtual time cannot advance work dispatched
  onto a real executor. Avoid sleeps to model ownership; use a signal and
  `cancelAndJoin`. Keep work intended to outlive the test in an explicit
  test background scope, not in a leaked production scope.
- For an authorized local JVM, use `jcmd PID Thread.print -l` to compare
  thread states and owners across two samples. A thread parked on an idle
  scheduler is not itself a coroutine leak. Use the project's coroutine
  dump tooling when available, then link suspended jobs to their parent,
  dispatcher and waiting resource. Use JFR for a bounded contention or
  allocation capture when supported; redact identifiers before sharing.

The bundled `CoroutineOwnershipTest.kt` uses the project's existing
`kotlin-test` and `kotlinx-coroutines-test` dependencies. Add it to the
test source set only when those dependencies are already present. A virtual
scheduler test does not prove race freedom on a multi-threaded dispatcher.
