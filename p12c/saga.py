import sqlite3

def setup():
    db = sqlite3.connect(":memory:")
    db.executescript("""CREATE TABLE res(id TEXT PRIMARY KEY, status TEXT, version INT);
    CREATE TABLE outbox(id INTEGER PRIMARY KEY, res_id TEXT, sent INT DEFAULT 0);""")
    return db

def create(db, rid):
    with db:  # bron va xabar bitta tranzaksiyada (outbox)
        db.execute("INSERT INTO res VALUES(?, 'kutilmoqda', 1)", (rid,))
        db.execute("INSERT INTO outbox(res_id) VALUES(?)", (rid,))

def set_status(db, rid, status, version):
    with db:  # to'qnashuv: eski versiya bilan yozib bo'lmaydi
        cur = db.execute("UPDATE res SET status=?, version=version+1 WHERE id=? AND version=?",
                         (status, rid, version))
        if cur.rowcount != 1:
            raise RuntimeError("Versiya to'qnashuvi")

def process(db, pay):
    """Saga: to'lov o'tmasa, bron bekor qilinadi (kompensatsiya).
    pay(rid) takroriy chaqiruvga chidamli bo'lishi shart."""
    for oid, rid in db.execute("SELECT id, res_id FROM outbox WHERE sent=0").fetchall():
        status = "tasdiqlangan" if pay(rid) else "bekor"
        version = db.execute("SELECT version FROM res WHERE id=?", (rid,)).fetchone()[0]
        set_status(db, rid, status, version)
        with db:
            db.execute("UPDATE outbox SET sent=1 WHERE id=?", (oid,))
