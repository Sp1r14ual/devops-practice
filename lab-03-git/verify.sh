#!/bin/bash

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO="$BASE_DIR/workspace/repo"
REMOTE="$BASE_DIR/workspace/remote.git"

if [ ! -d "$REPO/.git" ]; then
    echo "Репозиторий не найден. Сначала запусти ./setup.sh"
    exit 1
fi

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 03: Git на практике ==="
echo ""

# Задача 1: feature/ports смержен в main, PORT=8080 и TIMEOUT=30
if git -C "$REPO" merge-base --is-ancestor feature/ports main 2>/dev/null; then
    APP_CONF=$(git -C "$REPO" show main:app.conf 2>/dev/null || true)
    if echo "$APP_CONF" | grep -q "^PORT=8080$" && echo "$APP_CONF" | grep -q "^TIMEOUT=30$"; then
        pass "Задача 1: конфликт с feature/ports разрешён верно (PORT=8080, TIMEOUT=30)"
    else
        fail "Задача 1: в main:app.conf ожидаются PORT=8080 и TIMEOUT=30"
    fi
else
    fail "Задача 1: ветка feature/ports ещё не смержена в main"
fi

# Задача 2: feature/readme содержит README.md и ENV.md в одном исправленном коммите (без 'tyop')
COMMIT_COUNT=$(git -C "$REPO" rev-list --count main..feature/readme 2>/dev/null || echo 0)
LAST_MSG=$(git -C "$REPO" log -1 --pretty=%s feature/readme 2>/dev/null || true)
HAS_ENV=$(git -C "$REPO" ls-tree --name-only feature/readme ENV.md 2>/dev/null || true)
if [[ "$COMMIT_COUNT" == "1" && "$HAS_ENV" == "ENV.md" && "$LAST_MSG" != *"tyop"* ]]; then
    pass "Задача 2: коммит в feature/readme исправлен через --amend (1 коммит, ENV.md добавлен, опечатка убрана)"
else
    fail "Задача 2: ожидался 1 коммит поверх main в feature/readme с ENV.md и без 'tyop' (коммитов: $COMMIT_COUNT, msg: '$LAST_MSG')"
fi

# Задача 3: плохой коммит отменён через revert в main и запушен в origin
DB_CONF=$(git -C "$REMOTE" show main:db.conf 2>/dev/null || true)
HAS_BAD_IN_HISTORY=$(git -C "$REMOTE" log main --pretty=%s | grep -Fx "bad: break database url" || true)
HAS_REVERT=$(git -C "$REMOTE" log main --pretty=%s | grep -E "^Revert \"bad: break database url\"" || true)
if echo "$DB_CONF" | grep -q "^DB_HOST=postgres.internal$" && [[ -n "$HAS_BAD_IN_HISTORY" && -n "$HAS_REVERT" ]]; then
    pass "Задача 3: плохой коммит безопасно отменён через git revert и запушен в origin/main"
else
    fail "Задача 3: в origin/main должен быть revert-коммит, восстанавливающий DB_HOST=postgres.internal без переписывания истории"
fi

# Задача 4: feature/metrics содержит потерянный metrics.txt
HAS_METRICS=$(git -C "$REPO" ls-tree --name-only feature/metrics metrics.txt 2>/dev/null || true)
if [[ "$HAS_METRICS" == "metrics.txt" ]]; then
    pass "Задача 4: потерянный коммит с metrics.txt восстановлен в ветке feature/metrics"
else
    fail "Задача 4: в ветке feature/metrics отсутствует файл metrics.txt (проверь git reflog)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1
