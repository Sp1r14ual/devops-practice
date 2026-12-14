#!/bin/bash

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 05b: CI/CD (Lint, Secrets, Versioning, Matrix) ==="
echo ""

# Задача 1: нет hardcoded-prod-secret в main.py, .env.ci заполнен и в .gitignore
if grep -q "hardcoded-prod-secret" "$BASE_DIR/app/main.py"; then
    fail "Задача 1: в app/main.py всё ещё захардкожен секрет"
elif ! grep -qE "^API_TOKEN=.+" "$BASE_DIR/.env.ci" || ! grep -qxF ".env.ci" "$BASE_DIR/.gitignore"; then
    fail "Задача 1: заполни API_TOKEN в .env.ci и оставь .env.ci в .gitignore"
else
    pass "Задача 1: секрет убран из кода и вынесен в .env.ci (в .gitignore)"
fi

# Задача 2: pipeline.sh имеет set -e, проверку секрета, --env-file .env.ci, smoke-test и рабочий контейнер
VER=$(cat "$BASE_DIR/VERSION" | tr -d ' \r\n')
HEALTH=$(curl -s --max-time 2 http://localhost:8091/health || true)
if grep -qE "^set -e" "$BASE_DIR/pipeline.sh" \
   && grep -q -- "--env-file" "$BASE_DIR/pipeline.sh" \
   && grep -q "8091/health" "$BASE_DIR/pipeline.sh" \
   && docker image inspect "lab05b-app:${VER}" >/dev/null 2>&1 \
   && [[ "$HEALTH" == *'"status":"ok"'* ]]; then
    pass "Задача 2: pipeline.sh собирает lab05b-app:${VER}, деплоит с .env.ci и /health отвечает ok"
else
    fail "Задача 2: проверь pipeline.sh (set -euo pipefail, --env-file .env.ci, smoke-test 8091/health) и запусти ./pipeline.sh (health='$HEALTH')"
fi

# Задача 3: .github/workflows/release.yml
WF="$BASE_DIR/.github/workflows/release.yml"
if grep -qE '"v\*"|'\''v\*'\''' "$WF" \
   && grep -q "matrix:" "$WF" \
   && grep -q "3.11" "$WF" && grep -q "3.12" "$WF" \
   && grep -qE "needs:\s*test" "$WF" \
   && grep -q "actions/upload-artifact@v4" "$WF"; then
    pass "Задача 3: release.yml настроен (tags v*, matrix 3.11/3.12, needs: test, upload-artifact@v4)"
else
    fail "Задача 3: проверь .github/workflows/release.yml (tags v*, matrix 3.11/3.12, needs: test, actions/upload-artifact@v4)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1
