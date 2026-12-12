import unittest
from datetime import date
from hotel import DateRange

class Test(unittest.TestCase):
    def test_nights_and_overlap(self):
        a = DateRange(date(2027,1,1), date(2027,1,3))
        self.assertEqual(a.nights, 2)
        self.assertFalse(a.overlaps(DateRange(date(2027,1,3), date(2027,1,4))))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            DateRange(date(2027,1,3), date(2027,1,3))
