#!/bin/bash

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 07b: Kubernetes (Probes, OOMKilled, Pending, Secrets) ==="
echo ""

# Задача 1: probe-web Ready == 2 и Ingress probe.local отдаёт nginx
PROBE_READY=$(kubectl get deploy probe-web -o jsonpath='{.status.readyReplicas}' 2>/dev/null || echo "0")
BODY=$(curl -s --max-time 3 -H "Host: probe.local" http://localhost:8095/ || true)
if [[ "$PROBE_READY" == "2" && "$BODY" == *"Welcome to nginx!"* ]]; then
    pass "Задача 1: readinessProbe исправлен, probe-web Ready=2/2 и Ingress probe.local работает"
else
    fail "Задача 1: probe-web Ready='$PROBE_READY' (ожидалось 2) или Ingress probe.local не ответил (проверь readinessProbe)"
fi

# Задача 2: mem-worker Ready == 1
MEM_READY=$(kubectl get deploy mem-worker -o jsonpath='{.status.readyReplicas}' 2>/dev/null || echo "0")
if [[ "$MEM_READY" == "1" ]]; then
    pass "Задача 2: mem-worker работает без OOMKilled (1/1 Ready)"
else
    fail "Задача 2: mem-worker Ready='$MEM_READY' (ожидалось 1; проверь kubectl describe pod -l app=mem-worker)"
fi

# Задача 3: cpu-worker Ready == 1
CPU_READY=$(kubectl get deploy cpu-worker -o jsonpath='{.status.readyReplicas}' 2>/dev/null || echo "0")
if [[ "$CPU_READY" == "1" ]]; then
    pass "Задача 3: cpu-worker запланирован и работает (1/1 Ready)"
else
    fail "Задача 3: cpu-worker Ready='$CPU_READY' (ожидалось 1; проверь Pending и requests.cpu)"
fi

# Задача 4: secret-reader Ready == 1
SEC_READY=$(kubectl get deploy secret-reader -o jsonpath='{.status.readyReplicas}' 2>/dev/null || echo "0")
if [[ "$SEC_READY" == "1" ]]; then
    pass "Задача 4: secret-reader успешно получил ключ из Secret (1/1 Ready)"
else
    fail "Задача 4: secret-reader Ready='$SEC_READY' (ожидалось 1; проверь secretKeyRef.key)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1
