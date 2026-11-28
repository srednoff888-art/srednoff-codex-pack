import asyncio
import unittest


@unittest.skipUnless(hasattr(asyncio, "TaskGroup"), "Python 3.11+ required")
class TaskGroupOwnershipTest(unittest.IsolatedAsyncioTestCase):
    async def test_group_waits_for_sibling_cleanup_on_child_failure(self):
        started = asyncio.Event()
        cleaned = asyncio.Event()

        async def worker():
            started.set()
            try:
                await asyncio.Future()
            finally:
                cleaned.set()

        async def failing_child():
            await started.wait()
            raise LookupError("fixture")

        async def supervise():
            async with asyncio.TaskGroup() as group:
                group.create_task(worker())
                group.create_task(failing_child())

        with self.assertRaises(ExceptionGroup) as caught:
            await asyncio.wait_for(supervise(), timeout=2)
        self.assertEqual([type(error) for error in caught.exception.exceptions], [LookupError])
        self.assertTrue(cleaned.is_set())


if __name__ == "__main__":
    unittest.main()
