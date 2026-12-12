import unittest
from payments import Payments

class Test(unittest.TestCase):
    def test_retry(self):
        p = Payments()
        self.assertEqual(p.charge("k", 100), p.charge("k", 100))
        self.assertEqual(p.charges, [100])
        with self.assertRaises(ValueError):
            p.charge("k", 200)
