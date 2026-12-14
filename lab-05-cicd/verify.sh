#!/bin/bash

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 05: CI/CD пайплайн ==="
echo ""

# Задача 1: юнит-тесты проходят
if python3 -m unittest discover -s "$BASE_DIR/app" -p "test_*.py" >/dev/null 2>&1; then
    pass "Задача 1: юнит-тесты в app/ проходят успешно"
else
    fail "Задача 1: юнит-тесты всё ещё падают (проверь app/main.py)"
fi

# Задача 2a: ci-runner.sh останавливается при ошибках и делает smoke-test
if grep -qE "^set -e" "$BASE_DIR/ci-runner.sh" && grep -q "8084/health" "$BASE_DIR/ci-runner.sh"; then
    pass "Задача 2a: ci-runner.sh настроен на fail-fast (set -e) и содержит smoke-test /health"
else
    fail "Задача 2a: добавь 'set -euo pipefail' и проверку 'curl -f http://localhost:8084/health' в ci-runner.sh"
fi

# Задача 2b: запущен рабочий контейнер lab05-prod и /sum?a=2&b=3 возвращает 5
SUM_RESP=$(curl -s --max-time 2 "http://localhost:8084/sum?a=2&b=3" || true)
if [[ "$SUM_RESP" == *'"result": 5'* ]]; then
    pass "Задача 2b: сервис задеплоен через ci-runner.sh и /sum?a=2&b=3 вернул result=5"
else
    fail "Задача 2b: http://localhost:8084/sum?a=2&b=3 не вернул result=5 (запусти ./ci-runner.sh; получено: '$SUM_RESP')"
fi

# Задача 3: .github/workflows/ci.yml
WF="$BASE_DIR/.github/workflows/ci.yml"
if grep -qE "needs:\s*test" "$WF" && grep -qE "refs/heads/main|github\.event_name\s*==\s*'push'" "$WF" && grep -q "secrets\.DEPLOY_TOKEN" "$WF"; then
    pass "Задача 3: .github/workflows/ci.yml содержит needs: test, условие для main и secrets.DEPLOY_TOKEN"
else
    fail "Задача 3: проверь .github/workflows/ci.yml (нужны needs: test, if для main и secrets.DEPLOY_TOKEN)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1
