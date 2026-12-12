import unittest
from cache import SearchCache

class Test(unittest.TestCase):
    def test_cache(self):
        calls, now = [], [0]
        c = SearchCache(lambda k: calls.append(k) or len(calls), 10, lambda: now[0])
        self.assertEqual((c.search("a"), c.search("a")), (1, 1))
        now[0] = 11
        self.assertEqual(c.search("a"), 2)
        c.invalidate()
        self.assertEqual(c.search("a"), 3)
