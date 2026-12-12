import threading

class Payments:
    """Idempotentlik kaliti: qayta urinish ikkinchi marta pul yechmaydi."""
    def __init__(self):
        self.done, self.charges, self.lock = {}, [], threading.Lock()

    def charge(self, key, amount):
        with self.lock:
            if key in self.done:
                old_amount, receipt = self.done[key]
                if old_amount != amount:
                    raise ValueError("Kalit boshqa so'rov uchun ishlatilgan")
                return receipt
            self.charges.append(amount)
            receipt = len(self.charges)
            self.done[key] = (amount, receipt)
            return receipt
