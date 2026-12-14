#!/bin/bash

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 07c: Kubernetes (InitContainer, ConfigMap Mount, Job, PVC) ==="
echo ""

# Задача 1: checkout-app Ready == 1
INIT_READY=$(kubectl get deploy checkout-app -o jsonpath='{.status.readyReplicas}' 2>/dev/null || echo "0")
if [[ "$INIT_READY" == "1" ]]; then
    pass "Задача 1: initContainer прошёл, checkout-app работает (1/1 Ready)"
else
    fail "Задача 1: checkout-app Ready='$INIT_READY' (ожидалось 1; проверь initContainer в 01-init-wait.yaml)"
fi

# Задача 2: cm-web Ready == 1 и Ingress cm.local отдаёт Custom K8s Page
CM_READY=$(kubectl get deploy cm-web -o jsonpath='{.status.readyReplicas}' 2>/dev/null || echo "0")
BODY=$(curl -s --max-time 3 -H "Host: cm.local" http://localhost:8096/ || true)
if [[ "$CM_READY" == "1" && "$BODY" == *"Custom K8s Page"* ]]; then
    pass "Задача 2: ConfigMap смонтирован в cm-web, Ingress cm.local отдал 'Custom K8s Page'"
else
    fail "Задача 2: cm-web Ready='$CM_READY', ответ cm.local='$BODY' (проверь configMap.name в 02-cm-mount.yaml)"
fi

# Задача 3: Job db-migrate Succeeded == 1
JOB_OK=$(kubectl get job db-migrate -o jsonpath='{.status.succeeded}' 2>/dev/null || echo "0")
if [[ "$JOB_OK" == "1" ]]; then
    pass "Задача 3: Job db-migrate успешно завершена (succeeded=1)"
else
    fail "Задача 3: Job db-migrate не завершена (succeeded='${JOB_OK:-0}'; удали старую Job и примени исправленный манифест)"
fi

# Задача 4: PVC data-pvc Bound и pvc-writer Ready == 1
PVC_PHASE=$(kubectl get pvc data-pvc -o jsonpath='{.status.phase}' 2>/dev/null || echo "Unknown")
PVC_READY=$(kubectl get deploy pvc-writer -o jsonpath='{.status.readyReplicas}' 2>/dev/null || echo "0")
if [[ "$PVC_PHASE" == "Bound" && "$PVC_READY" == "1" ]]; then
    pass "Задача 4: PVC data-pvc в статусе Bound, pvc-writer работает (1/1 Ready)"
else
    fail "Задача 4: PVC status='$PVC_PHASE', pvc-writer Ready='$PVC_READY' (удали старый PVC и примени 04-pvc-writer.yaml с local-path)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1
