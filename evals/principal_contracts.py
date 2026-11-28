"""Installed synthetic contract fixtures, not upstream code or agent results."""

import asyncio
import sys
import unittest


class DrainRaceTest(unittest.IsolatedAsyncioTestCase):
    async def test_concurrent_snapshot_boundaries(self):
        loop = asyncio.get_running_loop()
        early, late = loop.create_future(), loop.create_future()
        pending = {early}
        entered_first, entered_second = asyncio.Event(), asyncio.Event()
        flushed = []

        async def flush(label, entered):
            boundary = tuple(pending)
            entered.set()
            await asyncio.gather(*boundary, return_exceptions=True)
            flushed.append(label)

        first = asyncio.create_task(flush("first", entered_first))
        second = None
        try:
            await asyncio.wait_for(entered_first.wait(), 2)
            pending.add(late)
            second = asyncio.create_task(flush("second", entered_second))
            await asyncio.wait_for(entered_second.wait(), 2)
            early.set_exception(RuntimeError("synthetic callback rejection"))
            await asyncio.wait_for(asyncio.shield(first), 2)
            self.assertEqual(flushed, ["first"])
            self.assertFalse(second.done())
            late.set_result(None)
            await asyncio.wait_for(asyncio.shield(second), 2)
            self.assertEqual(flushed, ["first", "second"])
        finally:
            for gate in (early, late):
                if not gate.done():
                    gate.cancel()
            await asyncio.gather(*(task for task in (first, second) if task), return_exceptions=True)

    async def test_cancellation_reaches_worker_cleanup(self):
        entered, cleaned = asyncio.Event(), asyncio.Event()

        async def worker():
            try:
                entered.set()
                await asyncio.Future()
            finally:
                cleaned.set()

        task = asyncio.create_task(worker())
        try:
            await asyncio.wait_for(entered.wait(), 2)
            task.cancel()
            with self.assertRaises(asyncio.CancelledError):
                await asyncio.wait_for(task, 2)
            self.assertTrue(cleaned.is_set())
        finally:
            if not task.done():
                task.cancel()
                await asyncio.gather(task, return_exceptions=True)


def select_retry(items):
    return [item for item, outcome in items if outcome == "transient"]


def classify_error(code):
    if code == "cancelled":
        return "cancelled"
    if code in {"throttled", "temporarily_unavailable"}:
        return "transient"
    return "terminal" if code == "invalid_input" else "unknown"


def filter_type(payload):
    kind = payload.get("type")
    if kind is None or kind == "":
        return "person"
    return kind if kind in ("person", "cohort", "group", "flag") else "inconclusive"


def sdk_decision(kind, other=True, negate=False):
    if not other:
        return "no-match"
    if kind == "inconclusive":
        return "inconclusive"
    return "no-match" if negate else "match"


class ContractFixtureTest(unittest.TestCase):
    def test_reserved_metadata_is_authoritative(self):
        def event(extra, outcome):
            return {**extra, "outcome": outcome}

        self.assertEqual(event({"outcome": "success", "label": "demo"}, "failure"),
                         {"outcome": "failure", "label": "demo"})
        self.assertNotEqual({**{"outcome": "failure"}, **{"outcome": "success"}},
                            event({"outcome": "success"}, "failure"))

    def test_retry_only_named_transient_outcomes(self):
        batch = [("done", "success"), ("again", classify_error("throttled")),
                 ("invalid", classify_error("invalid_input")), ("uncertain", classify_error("future")),
                 ("cancelled", classify_error("cancelled"))]
        self.assertEqual(select_retry(batch), ["again"])

    def test_legacy_and_future_filter_wire_semantics(self):
        for wire in ({}, {"type": None}, {"type": ""}, {"type": "person"}):
            with self.subTest(wire=wire):
                self.assertEqual(sdk_decision(filter_type(wire)), "match")
        future = filter_type({"type": "future"})
        self.assertEqual(sdk_decision(future, negate=True), "inconclusive")
        self.assertEqual(sdk_decision(future, other=False), "no-match")

    def test_forwarded_route_option_preserves_absent_and_false(self):
        def adapt(config):
            return {"cancel": config["cancel"]} if "cancel" in config else {}

        self.assertEqual([adapt(payload) for payload in ({}, {"cancel": False}, {"cancel": True})],
                         [{}, {"cancel": False}, {"cancel": True}])

    def test_child_config_uses_resolved_profile_not_parent_default(self):
        def child_environment(resolved, inherited):
            return {**inherited, "PROFILE": resolved}

        self.assertEqual(child_environment("selected", {"PROFILE": "default"})["PROFILE"], "selected")

    def test_empty_previous_release_range_emits_no_write(self):
        def choose_write(commits, inferred_release_base):
            if commits:
                return "write"
            return "no-op" if inferred_release_base else "invalid-range"

        self.assertEqual(choose_write([], True), "no-op")
        self.assertEqual(choose_write([], False), "invalid-range")
        self.assertEqual(choose_write(["commit"], True), "write")


if __name__ == "__main__":
    unittest.main(testRunner=unittest.TextTestRunner(stream=sys.stdout))
