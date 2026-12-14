#!/bin/bash

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 07: Kubernetes (k3d) ==="
echo ""

# Задача 1: web-app Ready == 2
WEB_READY=$(kubectl get deploy web-app -o jsonpath='{.status.readyReplicas}' 2>/dev/null || echo "0")
if [[ "$WEB_READY" == "2" ]]; then
    pass "Задача 1: Deployment web-app запущен (2/2 реплики Ready)"
else
    fail "Задача 1: web-app Ready=$WEB_READY (ожидалось 2; проверь kubectl get pods и kubectl describe)"
fi

# Задача 2: api-worker Ready == 1
API_READY=$(kubectl get deploy api-worker -o jsonpath='{.status.readyReplicas}' 2>/dev/null || echo "0")
if [[ "$API_READY" == "1" ]]; then
    pass "Задача 2: Deployment api-worker работает без CrashLoopBackOff (1/1 Ready)"
else
    fail "Задача 2: api-worker Ready=$API_READY (ожидалось 1; проверь kubectl logs deploy/api-worker)"
fi

# Задача 3: Service web-svc имеет Endpoints
EP_IP=$(kubectl get endpoints web-svc -o jsonpath='{.subsets[0].addresses[0].ip}' 2>/dev/null || true)
if [[ -n "$EP_IP" ]]; then
    pass "Задача 3: Service web-svc привязан к подам (Endpoint IP: $EP_IP)"
else
    fail "Задача 3: у Service web-svc пустые Endpoints (проверь selector в Service и labels у подов)"
fi

# Задача 4: Ingress lab.local отвечает 200 OK
BODY=$(curl -s --max-time 3 -H "Host: lab.local" http://localhost:8085/ || true)
if [[ "$BODY" == *"Welcome to nginx!"* ]]; then
    pass "Задача 4: Ingress web-ingress направляет трафик на web-svc и отдаёт Welcome to nginx!"
else
    fail "Задача 4: http://localhost:8085/ с Host: lab.local не вернул страницу Nginx (проверь Ingress)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1
