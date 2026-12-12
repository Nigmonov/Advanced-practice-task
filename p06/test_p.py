import unittest
from inventory import Inventory
from reservations import reserve

class Test(unittest.TestCase):
    def test_reserve(self):
        inv = Inventory({"lux": 1})
        self.assertEqual(reserve(inv, "Ali", "lux"), "Ali:lux")
        with self.assertRaises(ValueError):
            reserve(inv, "Vali", "lux")
