#!/usr/bin/env python3
import time
from http.server import BaseHTTPRequestHandler, HTTPServer


class BackendHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self._send(200, b'{"status":"ok"}\n')
        elif self.path == "/slow":
            time.sleep(3)
            self._send(200, b'{"report":"ready","took":"3s"}\n')
        else:
            self._send(404, b'{"error":"not found"}\n')

    def do_POST(self):
        if self.path == "/upload":
            length = int(self.headers.get("Content-Length", "0"))
            _ = self.rfile.read(length)
            self._send(200, f'{{"uploaded_bytes":{length}}}\n'.encode("utf-8"))
        else:
            self._send(404, b'{"error":"not found"}\n')

    def _send(self, code, body):
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 9000), BackendHandler).serve_forever()
