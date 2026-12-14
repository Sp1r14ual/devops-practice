#!/usr/bin/env python3
import sys

print("INFO: job started")
print("INFO: processed 42 records")
print("ERROR: transient timeout on node-2", file=sys.stderr)
