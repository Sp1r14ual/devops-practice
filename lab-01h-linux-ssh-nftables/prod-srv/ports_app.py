#!/usr/bin/env python3
"""Поднимает два тестовых сервиса: 8080 (разрешить) и 9999 (закрыть nftables)."""
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer


def make_handler(msg: bytes):
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.end_headers()
            self.wfile.write(msg)

        def log_message(self, format, *args):
            return

    return H


if __name__ == "__main__":
    t1 = threading.Thread(target=HTTPServer(("0.0.0.0", 8080), make_handler(b"APP_8080_OK\n")).serve_forever, daemon=True)
    t2 = threading.Thread(target=HTTPServer(("0.0.0.0", 9999), make_handler(b"LEGACY_9999_EXPOSED\n")).serve_forever, daemon=True)
    t1.start()
    t2.start()
    t1.join()
