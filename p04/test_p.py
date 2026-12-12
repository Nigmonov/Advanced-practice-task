import unittest
from before import price
from after import stay_price, RoomType

class Test(unittest.TestCase):
    def test_same_behaviour(self):
        for code, kind in ((1, RoomType.STANDARD), (2, RoomType.LUXE)):
            for vip in (False, True):
                self.assertEqual(price(code, 3, vip), stay_price(kind, 3, vip))
