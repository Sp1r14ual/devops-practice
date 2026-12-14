#!/bin/bash

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
WS="$BASE_DIR/workspace"
REPO="$WS/repo"
REMOTE="$WS/remote.git"

if [ ! -d "$REPO/.git" ]; then
    echo "Репозиторий не найден. Сначала запусти ./setup.sh"
    exit 1
fi

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 03c: Git (bisect, .gitignore, tags, detached HEAD) ==="
echo ""

# Задача 1: CULPRIT.txt содержит верный хэш, bisect завершён
EXPECTED=$(cat "$WS/.expected_culprit" 2>/dev/null | tr -d ' \r\n')
ACTUAL=$(cat "$REPO/CULPRIT.txt" 2>/dev/null | tr -d ' \r\n' || true)
if [ -f "$REPO/.git/BISECT_LOG" ]; then
    fail "Задача 1: сессия git bisect не завершена (выполни git bisect reset)"
elif [[ -n "$ACTUAL" && "${EXPECTED#"$ACTUAL"}" != "$EXPECTED" && ${#ACTUAL} -ge 7 ]]; then
    pass "Задача 1: проблемный коммит найден через git bisect ($ACTUAL)"
else
    fail "Задача 1: в $REPO/CULPRIT.txt ожидался хэш проблемного коммита (сейчас: '${ACTUAL:-пусто}')"
fi

# Задача 2: .env удалён из git-индекса main, но остался на диске и добавлен в .gitignore
ENV_TRACKED=$(git -C "$REPO" ls-tree --name-only main .env 2>/dev/null || true)
if [[ -z "$ENV_TRACKED" ]] && [ -f "$REPO/.env" ] && grep -qxF ".env" "$REPO/.gitignore"; then
    pass "Задача 2: .env удалён из tracking (git rm --cached), сохранён локально и добавлен в .gitignore"
else
    fail "Задача 2: проверь что .env удалён из ветки main (tracked='$ENV_TRACKED'), файл .env остался на диске и прописан в .gitignore"
fi

# Задача 3: аннотированный тег v1.2.0 запушен в origin и .env там нет
TAG_TYPE=$(git -C "$REMOTE" cat-file -t v1.2.0 2>/dev/null || true)
REMOTE_ENV=$(git -C "$REMOTE" ls-tree --name-only main .env 2>/dev/null || true)
if [[ "$TAG_TYPE" == "tag" && -z "$REMOTE_ENV" ]]; then
    pass "Задача 3: аннотированный тег v1.2.0 и очищенный main запушены в origin"
else
    fail "Задача 3: в origin ожидается аннотированный тег v1.2.0 (type='$TAG_TYPE') и main без .env"
fi

# Задача 4: ветка feature/recovery содержит important.conf
HAS_IMP=$(git -C "$REPO" ls-tree --name-only feature/recovery important.conf 2>/dev/null || true)
if [[ "$HAS_IMP" == "important.conf" ]]; then
    pass "Задача 4: коммит из detached HEAD спасён в ветку feature/recovery"
else
    fail "Задача 4: ветка feature/recovery с файлом important.conf не найдена (проверь git reflog)"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1
