#!/bin/bash
set -e
python3 /opt/app/cpu_spinner.py >/dev/null 2>&1 &
exec sleep infinity
