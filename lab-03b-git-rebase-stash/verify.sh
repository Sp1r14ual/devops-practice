#!/bin/bash

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO="$BASE_DIR/workspace/repo"

if [ ! -d "$REPO/.git" ]; then
    echo "Репозиторий не найден. Сначала запусти ./setup.sh"
    exit 1
fi

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 03b: Git (rebase, cherry-pick, stash, reset --soft) ==="
echo ""

# Задача 1: feature/cache перебазирована на main без merge-коммитов, CACHE_TTL=120, MAX_CONN=100
CACHE_CONF=$(git -C "$REPO" show feature/cache:cache.conf 2>/dev/null || true)
MERGES=$(git -C "$REPO" rev-list --merges main..feature/cache 2>/dev/null || true)
if git -C "$REPO" merge-base --is-ancestor main feature/cache 2>/dev/null && [[ -z "$MERGES" ]] \
   && echo "$CACHE_CONF" | grep -q "^CACHE_TTL=120$" && echo "$CACHE_CONF" | grep -q "^MAX_CONN=100$"; then
    pass "Задача 1: feature/cache перебазирована на main (CACHE_TTL=120, MAX_CONN=100)"
else
    fail "Задача 1: проверь git rebase main в feature/cache (ожидаются CACHE_TTL=120 и MAX_CONN=100 без merge-коммитов)"
fi

# Задача 2: cherry-pick только fix-коммита в main
AUTH_CONF=$(git -C "$REPO" show main:auth.conf 2>/dev/null || true)
HAS_WIP=$(git -C "$REPO" ls-tree --name-only main oauth_wip.txt 2>/dev/null || true)
if echo "$AUTH_CONF" | grep -q "^TOKEN_CHECK=strict$" && [[ -z "$HAS_WIP" ]]; then
    pass "Задача 2: нужный fix-коммит перенесён в main через cherry-pick без oauth_wip.txt"
else
    fail "Задача 2: в main:auth.conf ожидается TOKEN_CHECK=strict и отсутствие oauth_wip.txt"
fi

# Задача 3: stash применён и закоммичен в feature/ui
UI_CONF=$(git -C "$REPO" show feature/ui:ui.conf 2>/dev/null || true)
STASH_CNT=$(git -C "$REPO" stash list | wc -l)
if echo "$UI_CONF" | grep -q "^THEME=dark$" && [[ "$STASH_CNT" -eq 0 ]]; then
    pass "Задача 3: stash извлечён и закоммичен в feature/ui (THEME=dark)"
else
    fail "Задача 3: проверь feature/ui:ui.conf (ожидается THEME=dark) и что stash применён (stash count=$STASH_CNT)"
fi

# Задача 4: feature/cleanup сквошнута в 1 коммит поверх (общего предка с) main, parser.py содержит FINAL_LINE
# Считаем коммиты в feature/cleanup, которых нет в исходном предке, или через merge-base
BASE_COMMIT=$(git -C "$REPO" merge-base main feature/cleanup 2>/dev/null || true)
CNT=$(git -C "$REPO" rev-list --count "${BASE_COMMIT}..feature/cleanup" 2>/dev/null || echo 0)
PARSER=$(git -C "$REPO" show feature/cleanup:parser.py 2>/dev/null || true)
if [[ "$CNT" == "1" ]] && echo "$PARSER" | grep -q "FINAL_LINE = 'done'"; then
    pass "Задача 4: ветка feature/cleanup объединена в 1 коммит с сохранением кода parser.py"
else
    fail "Задача 4: в feature/cleanup ожидается 1 коммит поверх точки ответвления с FINAL_LINE = 'done' (сейчас коммитов: $CNT)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1
