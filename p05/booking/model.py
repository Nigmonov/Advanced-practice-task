from dataclasses import dataclass

@dataclass(frozen=True)
class ReservationConfirmed:  # kontekstlar orasidagi xabar
    reservation_id: str
    amount: int
