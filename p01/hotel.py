"""Biznes so'zlari bilan yozilgan qoidalar."""
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class DateRange:  # yashash muddati
    check_in: date
    check_out: date

    def __post_init__(self):
        if self.check_out <= self.check_in:
            raise ValueError("Ketish sanasi kelishdan keyin bo'lishi kerak")

    @property
    def nights(self):
        return (self.check_out - self.check_in).days

    def overlaps(self, other):
        return self.check_in < other.check_out and other.check_in < self.check_out
