#!/usr/bin/env python3
"""Фоновый воркер: запускается из /opt/secret_workspace с секретом WORKER_TOKEN в environ."""
import time

while True:
    time.sleep(60)
