"""POST /reservations, GET /reservations/{id}. DATABASE_URL kerak."""
import json, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import psycopg

SCHEMA = """CREATE TABLE IF NOT EXISTS reservations(
 id SERIAL PRIMARY KEY, guest TEXT NOT NULL,
 check_in DATE NOT NULL, check_out DATE NOT NULL CHECK (check_out > check_in))"""

def db():
    return psycopg.connect(os.environ["DATABASE_URL"])

def init():
    with db() as c:
        c.execute(SCHEMA)

def create(data):
    with db() as c:
        return c.execute("INSERT INTO reservations(guest,check_in,check_out) VALUES(%s,%s,%s) RETURNING id",
                         (data["guest"], data["check_in"], data["check_out"])).fetchone()[0]

def get(rid):
    with db() as c:
        row = c.execute("SELECT guest,check_in::text,check_out::text FROM reservations WHERE id=%s", (rid,)).fetchone()
    return row and dict(zip(("guest", "check_in", "check_out"), row))

class Handler(BaseHTTPRequestHandler):
    def reply(self, code, body):
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(body).encode())

    def do_POST(self):
        if self.path != "/reservations":
            return self.reply(404, {"error": "topilmadi"})
        try:
            data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            self.reply(201, {"id": create(data)})
        except (KeyError, TypeError, ValueError, psycopg.DataError, psycopg.IntegrityError):
            self.reply(400, {"error": "noto'g'ri so'rov"})

    def do_GET(self):
        head, _, rid = self.path.rpartition("/")
        found = get(int(rid)) if head == "/reservations" and rid.isdecimal() else None
        self.reply(200 if found else 404, found or {"error": "topilmadi"})

if __name__ == "__main__":
    init()
    ThreadingHTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
