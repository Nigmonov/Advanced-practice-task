import unittest
from helper import CAPACITY, book

class Test(unittest.TestCase):
    def test_capacity(self):
        bookings = []
        results = [book(bookings, i) for i in range(CAPACITY + 1)]
        self.assertEqual(results[-1], "to'la")
        self.assertEqual(len(bookings), CAPACITY)
