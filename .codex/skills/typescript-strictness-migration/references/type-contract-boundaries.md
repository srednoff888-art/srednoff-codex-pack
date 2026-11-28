# TypeScript: correlate public types without trusting wire input

Adapted from Seth Hobson's MIT event-map and discriminated-union patterns;
see [third-party notices](THIRD_PARTY_NOTICES.md).

Keep the relationship between a discriminant and its payload. A union of
keys plus an independently unioned payload permits crossed combinations.
For shipped public event objects, prefer a mapped union indexed back by
the event keys:

```typescript
type Events = { sent: { id: string }; failed: { code: number } };
type Message = {
  [K in keyof Events]: { kind: K; data: Events[K] };
}[keyof Events];

const accepted = { kind: "sent", data: { id: "a" } } satisfies Message;
// @ts-expect-error: sent cannot carry a failed payload
const crossed: Message = { kind: "sent", data: { code: 500 } };
```

- Validate untrusted input as `unknown` at the I/O boundary. A generic
  `response.json() as T` only changes the compiler's view. Use a schema
  already maintained by the project or a narrow validated decoder.
- Prove narrowing with a switch and an explicit never branch after decoding.
  For intentionally open protocols, keep unknown variants as a separate arm;
  do not force them through the known union for exhaustiveness.
- In conditional types, `T extends X ? A : B` distributes with a naked
  type parameter. Tuple-wrap both sides when the predicate must apply to
  the union as a whole. Include `never` and an actual mixed union in compile
  fixtures. Avoid deep recursive transforms over unconstrained inputs.
- Test old consumer source against the new emitted declarations and runtime
  separately; include valid cases and a negative `@ts-expect-error` tied
  to one expression. Compare with the pinned compiler and project settings.
  Do not switch on exactOptionalPropertyTypes or noUncheckedIndexedAccess
  across a monorepo just to fix one boundary.
