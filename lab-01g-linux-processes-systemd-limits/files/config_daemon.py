#!/usr/bin/env python3
"""Демон, который перечитывает /etc/app/daemon.conf по сигналу SIGHUP."""
import signal
import time

STATE_FILE = "/var/run/daemon_mode.txt"
CONF_FILE = "/etc/app/daemon.conf"


def load_config(*_args):
    mode = "unknown"
    try:
        with open(CONF_FILE, "r", encoding="utf-8") as f:
            for line in f:
                if line.startswith("MODE="):
                    mode = line.split("=", 1)[1].strip()
    except OSError:
        pass
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        f.write(mode + "\n")


signal.signal(signal.SIGHUP, load_config)
load_config()

while True:
    time.sleep(1)
