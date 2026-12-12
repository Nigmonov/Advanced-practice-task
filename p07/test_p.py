import json, os, threading, unittest, urllib.request

@unittest.skipUnless(os.getenv("DATABASE_URL"), "DATABASE_URL yo'q")
class Test(unittest.TestCase):
    def test_api(self):
        import app
        app.init()
        server = app.ThreadingHTTPServer(("127.0.0.1", 0), app.Handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{server.server_port}/reservations"
        body = json.dumps({"guest": "Ali", "check_in": "2027-01-01", "check_out": "2027-01-03"}).encode()
        rid = json.load(urllib.request.urlopen(url, body))["id"]
        self.assertEqual(json.load(urllib.request.urlopen(f"{url}/{rid}"))["guest"], "Ali")
        server.shutdown()
        server.server_close()
