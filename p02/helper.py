"""Kuzatiladigan kichik jarayon. Qiymatlar sun'iy."""
import os
import time
import tracemalloc

CAPACITY = 3


def book(bookings, student):
    """Bronlar sig'im doirasida qoladi."""
    if len(bookings) >= CAPACITY:
        return "to'la"
    bookings.append(student)
    return "qabul qilindi"


def report(stage, start):
    used, _ = tracemalloc.get_traced_memory()
    print(f"[{stage}] PID={os.getpid()}  CPU={time.process_time():.3f}s  "
          f"o'tgan vaqt={time.perf_counter() - start:.3f}s  Python xotirasi={used / 1024:.0f} KB", flush=True)


def main():
    start = time.perf_counter()
    tracemalloc.start()
    report("ishga tushdi", start)

    bookings = []
    for student in ("T1", "T2", "T3", "T4"):
        print(student, book(bookings, student))
    values = list(range(1_000_000))
    report("xotira band qilindi", start)

    sum(n * n for n in values)
    report("CPU ishladi", start)

    input("Jarayonni Task Manager / Activity Monitor / ps da toping, so'ng Enter bosing... ")
    report("kutishdan keyin", start)


if __name__ == "__main__":
    main()
    print("Jarayon tugadi. Endi PID ro'yxatda yo'qligini tekshiring.")
