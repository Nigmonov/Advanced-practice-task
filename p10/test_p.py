import asyncio, unittest
from worker import run_bounded

class Test(unittest.IsolatedAsyncioTestCase):
    async def test_limit(self):
        active, peak = 0, 0
        async def send(x):
            nonlocal active, peak
            active += 1
            peak = max(peak, active)
            await asyncio.sleep(0.01)
            active -= 1
        self.assertEqual(len(await run_bounded(range(10), send)), 10)
        self.assertEqual(peak, 3)
