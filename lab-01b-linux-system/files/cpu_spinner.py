#!/usr/bin/env python3
"""Паразитный процесс, создающий нагрузку на CPU."""
import time

while True:
    _ = sum(i * i for i in range(5000))
    time.sleep(0.05)
