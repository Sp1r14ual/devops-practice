#!/usr/bin/env python3
"""API-сервис: по ошибке слушает только loopback 127.0.0.1."""
from http.server import BaseHTTPRequestHandler, HTTPServer

# Задача 2: сервис слушает 127.0.0.1, из-за чего недоступен из соседнего контейнера!
BIND_HOST = "127.0.0.1"
BIND_PORT = 8000


class ApiHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"OK\n")
        elif self.path == "/redirect-health":
            self.send_response(302)
            self.send_header("Location", "/health")
            self.end_headers()
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    print(f"Starting API on {BIND_HOST}:{BIND_PORT}", flush=True)
    HTTPServer((BIND_HOST, BIND_PORT), ApiHandler).serve_forever()
