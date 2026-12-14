#!/usr/bin/env python3
"""Мини-сервис для Lab 05."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse


def add(a: int, b: int) -> int:
    # Намеренный баг: сейчас вычитает вместо сложения!
    return a - b


class AppHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/health":
            body = json.dumps({"status": "ok"}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif parsed.path == "/sum":
            qs = parse_qs(parsed.query)
            a = int(qs.get("a", ["0"])[0])
            b = int(qs.get("b", ["0"])[0])
            body = json.dumps({"result": add(a, b)}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8000), AppHandler).serve_forever()
