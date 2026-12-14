#!/usr/bin/env python3
import sys
import time
import urllib.request

try:
    with urllib.request.urlopen("http://api:8000/health", timeout=2) as resp:
        if resp.status != 200:
            raise RuntimeError(f"Unexpected status {resp.status}")
    print("Worker connected to healthy API!", flush=True)
except Exception as exc:
    print(f"FATAL: API is not ready yet: {exc}", file=sys.stderr, flush=True)
    sys.exit(1)

while True:
    time.sleep(30)
