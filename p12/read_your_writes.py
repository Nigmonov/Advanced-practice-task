"""O'qish qaysi bazaga borishini hal qiladi."""
import time

COOKIE = "read_primary_until"
WINDOW = 5


def cookie_after_write(now=None):
    """Har bir yozishdan keyin javobga qo'yiladi: (nom, qiymat, max_age)."""
    now = time.time() if now is None else now
    return COOKIE, str(now + WINDOW), WINDOW


def choose(cookies, now=None):
    now = time.time() if now is None else now
    try:
        until = float(cookies.get(COOKIE, 0))
    except ValueError:
        return "replica"
    # oynadan uzoqroq qiymat soxta hisoblanadi
    return "primary" if now < until <= now + WINDOW else "replica"
