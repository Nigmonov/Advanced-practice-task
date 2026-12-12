import unittest
from read_your_writes import choose, cookie_after_write

class Test(unittest.TestCase):
    def test_after_write_reads_primary(self):
        name, value, _ = cookie_after_write(100)
        self.assertEqual(choose({name: value}, 101), "primary")

    def test_window_ends(self):
        name, value, _ = cookie_after_write(100)
        self.assertEqual(choose({name: value}, 106), "replica")

    def test_no_or_bad_cookie(self):
        for cookies in ({}, {"read_primary_until": "x"}, {"read_primary_until": "999999"}):
            self.assertEqual(choose(cookies, 100), "replica")
