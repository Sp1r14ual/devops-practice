#!/usr/bin/env python3
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

BACKEND_ID = os.environ.get("BACKEND_ID", "0")


class BackendHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/api/"):
            self._send(200, f'{{"backend":"{BACKEND_ID}","path":"{self.path}"}}\n'.encode())
        elif self.path == "/login":
            self._send(200, b'{"login":"ok"}\n')
        elif self.path == "/internal/metrics":
            self._send(200, b'secret_internal_requests 42\n', ctype="text/plain")
        elif self.path == "/big":
            payload = ('{"items":[' + ",".join(f'{{"id":{i},"name":"item-{i}"}}' for i in range(60)) + "]}\n").encode()
            self._send(200, payload)
        else:
            self._send(404, b'{"error":"not found"}\n')

    def _send(self, code, body, ctype="application/json"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 9000), BackendHandler).serve_forever()
