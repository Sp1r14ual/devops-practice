#!/bin/bash
set -e
python3 /opt/app/config_daemon.py >/dev/null 2>&1 &
echo $! > /var/run/config_daemon.pid
python3 /opt/app/stubborn.py >/dev/null 2>&1 &
python3 /opt/app/zombie_maker.py >/dev/null 2>&1 &
echo $! > /var/run/zombie_maker.pid
exec sleep infinity
