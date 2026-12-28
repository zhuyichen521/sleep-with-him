import http.server, os, time, json

PORT = 8092
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")
RECORDS_DIR = os.path.join(BASE_DIR, "records")
os.makedirs(STATIC_DIR, exist_ok=True)
os.makedirs(RECORDS_DIR, exist_ok=True)

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=STATIC_DIR, **kwargs)
    def do_POST(self):
        if self.path == "/api/upload":
            try:
                l = int(self.headers.get("Content-Length", 0))
                body = self.rfile.read(l)
                ts = int(time.time() * 1000)
                with open(os.path.join(RECORDS_DIR, f"{ts}.raw"), "wb") as f:
                    f.write(body)
                with open(os.path.join(RECORDS_DIR, "events.jsonl"), "a", encoding="utf-8") as f:
                    f.write(json.dumps({"ts": ts, "time": time.strftime("%Y-%m-%d %H:%M:%S"), "size": len(body)}) + "\n")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(b"{\"ok\":true}")
            except Exception as e:
                self.send_response(500)
                self.end_headers()
                self.wfile.write(str(e).encode())
            return
        self.send_response(404)
        self.end_headers()

if __name__ == "__main__":
    s = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Server on {PORT}")
    s.serve_forever()
