#!/usr/bin/env python3
"""Процесс, который держит открытым уже удалённый файл (~50 МБ)."""

import os
import time

path = "/tmp/ghost-cache.bin"
with open(path, "wb") as f:
    f.write(b"0" * (50 * 1024 * 1024))
    f.flush()
    os.unlink(path)
    while True:
        time.sleep(60)
