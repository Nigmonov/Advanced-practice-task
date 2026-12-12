"""Mehmonxona bron qilish ilovasi, 1-versiya (xotirada saqlanadi)."""
import threading
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Room:
    number: str
    room_type: str


@dataclass
class Reservation:
    id: str
    guest: str
    room: Room
    check_in: date
    check_out: date   # bu tun bandga kirmaydi
    status: str = "Confirmed"

    def overlaps(self, check_in, check_out):
        return self.status == "Confirmed" and check_in < self.check_out and self.check_in < check_out


@dataclass(frozen=True)
class BookingResult:
    status: str                  # "Accepted" yoki "Unavailable"
    reservation_id: str | None = None


class BookingService:
    """Veb-sayt ham, qabulxona ham shu bitta ro'yxatdan foydalanadi."""

    def __init__(self, rooms):
        self.rooms = {r.number: r for r in rooms}
        self.reservations = {}
        self._next_id = 101

    def is_free(self, room_number, check_in, check_out):
        if check_out <= check_in:
            raise ValueError("Ketish sanasi kelishdan keyin bo'lishi kerak")
        if room_number not in self.rooms:
            raise ValueError("Bunday xona yo'q")
        return not any(r.room.number == room_number and r.overlaps(check_in, check_out)
                       for r in self.reservations.values())

    def search(self, check_in, check_out):
        return [n for n in self.rooms if self.is_free(n, check_in, check_out)]

    def book(self, guest, room_number, check_in, check_out):
        if not self.is_free(room_number, check_in, check_out):
            return BookingResult("Unavailable")
        self._before_save()
        rid = f"R{self._next_id}"
        self._next_id += 1
        self.reservations[rid] = Reservation(rid, guest, self.rooms[room_number], check_in, check_out)
        return BookingResult("Accepted", rid)

    def cancel(self, reservation_id):
        reservation = self.find(reservation_id)
        if reservation is None or reservation.status == "Cancelled":
            return False
        reservation.status = "Cancelled"
        return True

    def find(self, reservation_id):
        return self.reservations.get(reservation_id)

    def _before_save(self):
        """Tekshirish va saqlash orasidagi bo'shliq."""


def new_hotel():
    return BookingService([Room("R7", "standard"), Room("R8", "deluxe")])


def race():
    """8-qadam: ikki so'rov ham tekshirib bo'lgach saqlaydi. Xato P09 da tuzatiladi."""
    hotel = new_hotel()
    barrier = threading.Barrier(2)
    hotel._before_save = barrier.wait
    results = []
    threads = [threading.Thread(target=lambda g=g: results.append(
        hotel.book(g, "R7", date(2026, 11, 13), date(2026, 11, 15)))) for g in ("Maya", "Omar")]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return results


if __name__ == "__main__":
    d = lambda day: date(2026, 11, day)
    hotel = new_hotel()
    print("Bo'sh:", hotel.search(d(12), d(14)))
    maya = hotel.book("Maya", "R7", d(12), d(14))
    print("Maya:", maya.status, maya.reservation_id)
    print("Omar:", hotel.book("Omar", "R7", d(13), d(15)).status)
    r = hotel.find(maya.reservation_id)
    print("Ko'rish:", r.guest, r.room.number, r.check_in, r.check_out, r.status)
    print("Bekor qilindi:", hotel.cancel(maya.reservation_id), "| Bo'sh:", hotel.search(d(12), d(14)))
    print("Poyga:", [x.status for x in race()])
