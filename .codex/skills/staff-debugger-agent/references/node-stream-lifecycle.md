# Node.js: captured work and stream completion

The lifecycle unit is not the returned Response or the created Promise.
Trace handler completion, stream EOF/error, asynchronous capture, and sink
shutdown as separate events. For two calls joining the same flush boundary,
enumerate exactly which producers and sink each waits for.

- Register a rejection handler on background work when the work is accepted,
  not after a later flush snapshots the queue. A discarded promise returned
  by `finally` can reject independently. Attach both cleanup outcomes or
  await and handle the derived promise.
- A snapshot barrier waits on the accepted set at invocation. A loop waiting
  for the live set to become empty has different progress semantics under load.
  Sink flush remains separate; preserve error propagation and callback ordering.
- Use the target runtime's stream contract. On Node classic streams, prefer
  `node:stream/promises.pipeline(..., {signal})` for a pipeline you own.
  A handler return, writable `finish`, readable `end`, and `close`
  are not interchangeable. For SSE, verify terminal chunk, disconnect,
  abort and resource cleanup independently.
- A deterministic drain test opens the first phase, starts drain, registers a
  second phase, then releases only the first. It must observe the first
  drain complete without releasing the second phase. Do not infer timer,
  nextTick, microtask or I/O ordering from one execution on one Node release.

Run the bundled, network-free fixture with
`node --test references/node-flush-snapshot.test.mjs` from this skill directory.
It shows one in-memory boundary, not actual transport delivery.
