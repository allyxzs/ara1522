"""Local-only HTTP server (127.0.0.1)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import AGENT, PORT, analyze, demo_input
from .web import PAGE

class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass
    def _send(self, code, body, ctype="application/json"):
        data = body.encode("utf-8") if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)
    def do_GET(self):
        if self.path == "/":
            self._send(200, PAGE, "text/html; charset=utf-8")
        elif self.path == "/api/health":
            self._send(200, json.dumps({"ok": True, "agente": AGENT, "porta": PORT}))
        elif self.path == "/api/demo":
            self._send(200, json.dumps(analyze(demo_input()), ensure_ascii=False, indent=2))
        else:
            self._send(404, "not found", "text/plain")
    def do_POST(self):
        if self.path != "/api/explain":
            self._send(404, "not found", "text/plain")
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length).decode("utf-8"))
            self._send(200, json.dumps(analyze(data), ensure_ascii=False, indent=2))
        except Exception as exc:
            self._send(400, str(exc), "text/plain")

def make_server(port=PORT):
    return ThreadingHTTPServer(("127.0.0.1", port), Handler)

def serve():
    print(f"ARA 1522 Condominium Rules Guide at http://127.0.0.1:{PORT}")
    make_server().serve_forever()
