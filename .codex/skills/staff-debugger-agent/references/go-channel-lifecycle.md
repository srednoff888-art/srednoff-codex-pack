# Go: channel lifecycle under cancellation

Adapted from Samuel Berthe, MIT; see [third-party notices](THIRD_PARTY_NOTICES.md).

Draw every potentially blocking edge separately: upstream receive, processing,
downstream send, and join. A cancellation case on the receive does not protect
a blocked send. A context also cannot stop a handler that never observes it.

```go
// Adapted from Samber's cancellation-aware input/output loop.
func forward(ctx context.Context, in <-chan Item, out chan<- Item) {
    for {
        select {
        case <-ctx.Done():
            return
        case item, ok := <-in:
            if !ok {
                return
            }
            select {
            case <-ctx.Done():
                return
            case out <- item:
            }
        }
    }
}
```

- Only the producer that owns the output closes it. With several producers,
  close once from the coordinator after all senders have returned. A buffer
  changes when pressure surfaces, not whether a receiver is required.
- If both select cases are ready, Go does not prioritize cancellation. Document
  whether one last delivery is permitted. For strict no-new-work-after-stop,
  serialize the admission transition with the owner; select order is not a lock.
- A closed receive channel is always ready. Handle `ok == false`; when
  multiplexing other streams, set the local closed channel variable to nil
  to remove that case instead of repeatedly reading its zero value.
- Register WaitGroup work before waiting; never copy a used WaitGroup or
  mutex. If using errgroup, decide whether first-error cancellation or collecting
  every result is the contract. Confirm dependencies and Go version first.

Regression: place a barrier before the output handoff, intentionally start
without a consumer, cancel, and join within a test deadline. Exercise EOF and
two producers separately. Run the project's selected test with `go test -race`
where supported; a clean race run does not exclude deadlock or untested races.

## Keep cancellation and typed causes observable

Use `errors.Is` for sentinel semantics (including context cancellation) and
`errors.As` for a concrete error type. Preserve the chain with `%w` only
when the wrapped cause should remain part of the consumer contract.
With joined errors, several causes can match; distinguish classification
precedence from traversal order and test both orderings when that matters.
Do not use text equality or `==` for a wrapped cause.

The bundled `go test -race references/go_lifecycle_test.go` example
intentionally has no downstream receiver, signals cancellation after the
worker reaches the send boundary, and checks both the typed wrapper and the
underlying cancellation. Race checks require a supported target and suitable
toolchain (including CGO where required); run the normal tests separately.
