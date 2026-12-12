import unittest
from two_phase import *

class Test(unittest.TestCase):
    def test_abort(self):
        a, b = Participant(), Participant(False)
        self.assertFalse(two_phase_commit([a, b]))
        self.assertEqual((a.state, b.state), ("bekor", "bekor"))
