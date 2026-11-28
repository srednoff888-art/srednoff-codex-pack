import assert from 'node:assert/strict';
import test from 'node:test';

function queue(takeLast = false) {
  const values = [];
  return {
    add(value) { values.push(value); },
    take() { return takeLast ? values.pop() : values.shift(); },
    size() { return values.length; },
  };
}

function check(actions, actual) {
  const log = [];
  let removed = 0;
  for (const action of actions) {
    if (action === null) {
      const expected = removed < log.length ? log[removed++] : undefined;
      assert.equal(actual.take(), expected);
    } else {
      log.push(action);
      actual.add(action);
    }
    assert.equal(actual.size(), log.length - removed);
  }
}

function* sequences(depth, prefix = []) {
  yield prefix;
  if (depth) {
    for (const action of [0, 1, null]) yield* sequences(depth - 1, [...prefix, action]);
  }
}

test('FIFO satisfies all traces of length at most five over the test alphabet', () => {
  let checked = 0;
  for (const trace of sequences(5)) {
    check(trace, queue());
    checked++;
  }
  assert.equal(checked, 364);
  assert.throws(() => check([0, 1, null], queue(true)), { code: 'ERR_ASSERTION' });
});
