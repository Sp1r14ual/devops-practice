#!/bin/bash
set -e
(
    cd /opt/secret_workspace
    WORKER_TOKEN="proc_secret_774" exec python3 /opt/app/mystery_worker.py
) >/dev/null 2>&1 &

python3 /opt/app/batch_calc.py >/dev/null 2>&1 &

exec sleep infinity
