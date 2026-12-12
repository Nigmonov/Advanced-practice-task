import os, unittest
from concurrent.futures import ThreadPoolExecutor

@unittest.skipUnless(os.getenv("DATABASE_URL"), "DATABASE_URL yo'q")
class Test(unittest.TestCase):
    def test_last_room(self):
        import booking
        booking.setup(1)
        with ThreadPoolExecutor(8) as pool:
            results = list(pool.map(booking.take, ["lux"] * 20))
        self.assertEqual(sum(results), 1)
