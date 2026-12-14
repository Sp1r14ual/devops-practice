#!/usr/bin/env python3
"""Тестовый backend-сервис на порту 9000 для Lab 02."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer


class ApiHandler(BaseHTTPRequestHandler):
    def _send_json(self, status_code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/health":
            self._send_json(200, {"status": "ok", "service": "api-backend"})
        elif self.path == "/users":
            self._send_json(200, {"users": ["alice", "bob"]})
        elif self.path == "/whoami":
            self._send_json(
                200,
                {
                    "host": self.headers.get("Host"),
                    "x_real_ip": self.headers.get("X-Real-IP"),
                    "x_forwarded_for": self.headers.get("X-Forwarded-For"),
                },
            )
        else:
            self._send_json(404, {"error": "not found", "path": self.path})

    def log_message(self, format, *args):
        print(f"[backend] {self.address_string()} - {format % args}", flush=True)


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 9000), ApiHandler)
    print("api-backend listening on 0.0.0.0:9000", flush=True)
    server.serve_forever()
