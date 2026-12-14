#!/usr/bin/env python3
"""Родитель, порождающий зомби-потомка (не вызывает wait)."""
import os
import time

pid = os.fork()
if pid == 0:
    os._exit(0)

# Родитель не делает os.waitpid(), поэтому потомок остаётся в состоянии Z (zombie)
while True:
    time.sleep(5)
