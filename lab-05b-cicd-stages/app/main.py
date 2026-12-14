#!/usr/bin/env python3
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

# Задача 1: Убери захардкоженный секрет и читай API_TOKEN из переменной окружения!
API_TOKEN = "hardcoded-prod-secret-999"


def get_health_status():
    token = os.environ.get("API_TOKEN", "")
    if not token or token == "hardcoded-prod-secret-999":
        return 500, '{"status":"misconfigured"}\n'
    return 200, '{"status":"ok"}\n'


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            code, body = get_health_status()
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(body.encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
