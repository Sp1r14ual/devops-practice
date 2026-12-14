#!/usr/bin/env python3
import json
from http.server import BaseHTTPRequestHandler, HTTPServer


class WhoamiHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        payload = json.dumps({
            "service": "external-api",
            "path": self.path,
            "client_ip": self.client_address[0],
        }).encode("utf-8") + b"\n"
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8080), WhoamiHandler).serve_forever()

