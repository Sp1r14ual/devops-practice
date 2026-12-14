#!/bin/bash
set -e
python3 /opt/internal_app.py >/dev/null 2>&1 &
exec sleep infinity

