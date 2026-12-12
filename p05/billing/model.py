from dataclasses import dataclass

@dataclass
class Invoice:
    reference: str
    amount: int

def on_reservation_confirmed(event) -> Invoice:
    """Hisob-kitob bron klassini emas, faqat xabarni biladi."""
    return Invoice(event.reservation_id, event.amount)
