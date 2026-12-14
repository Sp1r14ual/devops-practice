#!/usr/bin/env python3
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

# Имитация долгого старта (прогрев кэша/миграций 4 сек)
time.sleep(4)

with open("/app/data/boot.ok", "w", encoding="utf-8") as f:
    f.write("api-ready\n")


class ApiHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b'{"status":"healthy"}\n')
        else:
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b'{"service":"api"}\n')

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    print("lab04b-api ready on :8000", flush=True)
    HTTPServer(("0.0.0.0", 8000), ApiHandler).serve_forever()
