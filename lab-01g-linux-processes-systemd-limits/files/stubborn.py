#!/usr/bin/env python3
"""Упрямый процесс, перехватывающий SIGTERM (нужен SIGKILL / kill -9)."""
import signal
import time

signal.signal(signal.SIGTERM, lambda *_: None)

while True:
    time.sleep(1)
