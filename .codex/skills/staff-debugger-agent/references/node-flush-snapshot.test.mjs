import assert from 'node:assert/strict';
import test from 'node:test';

function deferred() {
  let resolve;
  let reject;
  const promise = new Promise((accept, fail) => {
    resolve = accept;
    reject = fail;
  });
  return { promise, resolve, reject };
}

test('snapshot flush ignores later work and handles accepted rejection', { timeout: 2000 }, async () => {
  const pending = new Set();
  const early = deferred();
  const late = deferred();
  const sent = [];

  function register(promise, name) {
    const safe = promise.then(() => sent.push(name), () => sent.push(`${name}:failed`));
    pending.add(safe);
    void safe.then(() => pending.delete(safe));
  }

  async function flush() {
    await Promise.all([...pending]);
    return [...sent];
  }

  register(early.promise, 'early');
  const first = flush();
  register(late.promise, 'late');
  const second = flush();
  early.reject(new Error('fixture'));
  try {
    assert.deepEqual(await first, ['early:failed']);
    assert.equal(pending.size, 1);
  } finally {
    late.resolve();
  }
  assert.deepEqual(await second, ['early:failed', 'late']);
});
