import os
import psycopg

def db():
    return psycopg.connect(os.environ["DATABASE_URL"])

def setup(free):
    with db() as c:
        c.execute("DROP TABLE IF EXISTS stock")
        c.execute("CREATE TABLE stock(room_type TEXT PRIMARY KEY, free INT CHECK (free >= 0))")
        c.execute("INSERT INTO stock VALUES('lux', %s)", (free,))

def take(room_type):
    """Tekshirish va kamaytirish bitta atomik so'rovda: oxirgi xona ikki marta sotilmaydi."""
    with db() as c:
        cur = c.execute("UPDATE stock SET free = free - 1 WHERE room_type = %s AND free > 0", (room_type,))
        return cur.rowcount == 1
