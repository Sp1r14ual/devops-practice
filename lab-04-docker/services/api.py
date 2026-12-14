import json
import socket
from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        store_ok = False
        try:
            with socket.create_connection(("store", 6379), timeout=2):
                store_ok = True
        except OSError:
            store_ok = False

        status = 200 if store_ok else 503
        body = json.dumps({"api": "ok", "store_reachable": store_ok}).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
