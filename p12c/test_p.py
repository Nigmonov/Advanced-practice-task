import unittest
from saga import *

class Test(unittest.TestCase):
    def test_compensation_and_conflict(self):
        db = setup()
        create(db, "r1")
        process(db, lambda rid: False)
        self.assertEqual(db.execute("SELECT status FROM res").fetchone()[0], "bekor")
        with self.assertRaises(RuntimeError):
            set_status(db, "r1", "tasdiqlangan", 1)
