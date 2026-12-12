import unittest
from booking.model import ReservationConfirmed
from billing.model import on_reservation_confirmed

class Test(unittest.TestCase):
    def test_invoice(self):
        self.assertEqual(on_reservation_confirmed(ReservationConfirmed("r1", 200)).amount, 200)
