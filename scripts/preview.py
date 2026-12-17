#!/usr/bin/env python3
"""Local preview: serves the built site the way the live server does.

    npm run build && python3 scripts/preview.py [port]

Clean addresses (/about) map to the exported files (about.html) and /api is
passed to the forms service when one is running on FORMS_PORT (default 8791).
"""
import http.client
import os
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "dist", "client")
FORMS_PORT = int(os.environ.get("FORMS_PORT", "8791"))


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def log_message(self, *args):
        pass

    def proxy(self):
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else None
        connection = http.client.HTTPConnection("127.0.0.1", FORMS_PORT, timeout=60)
        headers = {key: value for key, value in self.headers.items() if key.lower() not in ("host", "connection")}
        headers["X-Real-IP"] = self.client_address[0]
        try:
            connection.request(self.command, self.path, body=body, headers=headers)
            response = connection.getresponse()
            data = response.read()
        except OSError:
            self.send_error(502, "The forms service is not running")
            return
        self.send_response(response.status)
        for key, value in response.getheaders():
            if key.lower() not in ("transfer-encoding", "connection"):
                self.send_header(key, value)
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        if self.path.startswith("/api/"):
            return self.proxy()
        self.send_error(405)

    def do_GET(self):
        if self.path.startswith("/api/"):
            return self.proxy()
        path = self.path.split("?")[0].split("#")[0]
        full = os.path.join(ROOT, path.lstrip("/"))
        if path != "/" and not os.path.exists(full) and os.path.exists(full.rstrip("/") + ".html"):
            self.path = path.rstrip("/") + ".html"
        elif path != "/" and not os.path.exists(full):
            self.path = "/404.html"
            return self.send_page(404)
        return super().do_GET()

    def send_page(self, status):
        with open(os.path.join(ROOT, self.path.lstrip("/")), "rb") as handle:
            data = handle.read()
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 4173
    print("Preview at http://127.0.0.1:%d" % port)
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
