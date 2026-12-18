import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import compute
from .web import PAGE
PORT = 15260
DEMO = {"pattern": "2-2-3", "startDate": "2026-12-21", "days": 28, "homeAName": "Casa da Ana", "homeBName": "Casa do Bruno", "holidays": "2026-12-25,2027-01-01", "holidayHome": "B"}
def make_server(port=PORT):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *args): pass
        def _json(self, code, obj):
            body = json.dumps(obj, ensure_ascii=False).encode()
            self.send_response(code); self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
        def do_GET(self):
            if self.path == "/":
                body = PAGE.encode(); self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
            elif self.path == "/api/health": self._json(200, {"ok": True, "agente": "ara1526", "porta": PORT})
            elif self.path == "/api/demo": self._json(200, compute(DEMO))
            else: self._json(404, {"error": "not found"})
        def do_POST(self):
            if self.path != "/api/calendar": self._json(404, {"error": "not found"}); return
            try:
                data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
                self._json(200, compute(data))
            except Exception as e: self._json(400, {"error": str(e)})
    return HTTPServer(("127.0.0.1", port), H)
def serve():
    print(f"ARA 1526 http://127.0.0.1:{PORT}"); make_server().serve_forever()
