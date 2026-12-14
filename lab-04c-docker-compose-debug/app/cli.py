#!/usr/bin/env python3
import os
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer


def main():
    if sys.argv[1:] != ["--serve"]:
        print(f"ERROR: expected args ['--serve'], got {sys.argv[1:]}", file=sys.stderr, flush=True)
        sys.exit(2)

    secret = os.environ.get("APP_SECRET", "")
    if secret != "topsecret42":
        print(f"ERROR: invalid or missing APP_SECRET (got '{secret}')", file=sys.stderr, flush=True)
        sys.exit(1)

    with open("/etc/app/settings.conf", "r", encoding="utf-8") as f:
        cfg = f.read().strip()

    if "MODE=prod" not in cfg:
        print(f"ERROR: settings.conf must contain MODE=prod (got '{cfg}')", file=sys.stderr, flush=True)
        sys.exit(1)

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            body = b'{"status":"ok","mode":"prod"}\n'
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format, *args):
            return

    print("lab04c-app listening on 0.0.0.0:8000", flush=True)
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()


if __name__ == "__main__":
    main()
