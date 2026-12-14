import os
import sys
import time

token = os.environ.get("API_TOKEN", "").strip()
if not token:
    print("ERROR: API_TOKEN environment variable is required!", file=sys.stderr, flush=True)
    sys.exit(1)

print("worker started successfully", flush=True)
while True:
    time.sleep(30)
