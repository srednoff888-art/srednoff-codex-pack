"""Synthetic regression fixture; not an upstream or provider benchmark."""

import asyncio
import unittest


class FlushSnapshotTest(unittest.IsolatedAsyncioTestCase):
    async def check_contract(self, include_pending):
        pending = []
        delivered = []
        started = asyncio.Event()
        permit_delivery = asyncio.Event()
        flush_entered = asyncio.Event()

        async def emit():
            started.set()
            await permit_delivery.wait()
            delivered.append("event")

        async def flush():
            snapshot = tuple(pending)
            flush_entered.set()
            if include_pending:
                await asyncio.gather(*snapshot)
            return tuple(delivered)

        event = asyncio.create_task(emit())
        pending.append(event)
        await started.wait()
        drain = asyncio.create_task(flush())
        try:
            await flush_entered.wait()
            permit_delivery.set()
            return await drain
        finally:
            permit_delivery.set()
            await asyncio.gather(event, drain, return_exceptions=True)

    async def test_flush_contract_detects_missing_pending_wait(self):
        expected = ("event",)
        self.assertEqual(await self.check_contract(False), ())
        self.assertEqual(await self.check_contract(True), expected)
