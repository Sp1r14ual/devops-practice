#!/usr/bin/env python3
"""Фоновый расчётный процесс, которому нужно снизить приоритет (renice +15) и повысить oom_score_adj."""
import time

while True:
    _ = sum(i * i for i in range(2000))
    time.sleep(0.1)
