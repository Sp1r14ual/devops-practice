#!/bin/bash
set -euo pipefail

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
WS="$BASE_DIR/workspace"
REMOTE="$WS/remote.git"
REPO="$WS/repo"

rm -rf "$WS"
mkdir -p "$WS"

git init --bare -b main "$REMOTE" >/dev/null
git clone "$REMOTE" "$REPO" >/dev/null 2>&1

cd "$REPO"
git config user.name "DevOps Student"
git config user.email "student@example.com"

# Базовый коммит в main
cat <<'EOF' > cache.conf
CACHE_TTL=30
MAX_CONN=50
EOF
cat <<'EOF' > auth.conf
TOKEN_CHECK=loose
EOF
cat <<'EOF' > ui.conf
THEME=light
EOF
cat <<'EOF' > parser.py
def parse():
    return "v0"
EOF
git add .
git commit -m "chore: initial project config" >/dev/null
git push -u origin main >/dev/null 2>&1

# Задача 1: ветка feature/cache меняет CACHE_TTL=120
git checkout -b feature/cache >/dev/null 2>&1
cat <<'EOF' > cache.conf
CACHE_TTL=120
MAX_CONN=50
EOF
git add cache.conf
git commit -m "feat: increase cache ttl to 120" >/dev/null

# Задача 2: ветка hotfix/auth (1 лишний WIP коммит + 1 нужный fix)
git checkout main >/dev/null 2>&1
git checkout -b hotfix/auth >/dev/null 2>&1
echo "experimental=true" > oauth_wip.txt
git add oauth_wip.txt
git commit -m "wip: experimental oauth refactor" >/dev/null

cat <<'EOF' > auth.conf
TOKEN_CHECK=strict
EOF
git add auth.conf
git commit -m "fix: null pointer in token check" >/dev/null

# Задача 3: ветка feature/ui + спрятанный stash
git checkout main >/dev/null 2>&1
git checkout -b feature/ui >/dev/null 2>&1
cat <<'EOF' > ui.conf
THEME=dark
EOF
git stash push -m "wip: dark theme" >/dev/null

# Задача 4: ветка feature/cleanup с 3 мелкими коммитами
git checkout main >/dev/null 2>&1
git checkout -b feature/cleanup >/dev/null 2>&1
cat <<'EOF' > parser.py
def parse():
    return "step1"
EOF
git add parser.py
git commit -m "feat: add parser" >/dev/null

echo "# wip 1" >> parser.py
git add parser.py
git commit -m "wip 1" >/dev/null

echo "FINAL_LINE = 'done'" >> parser.py
git add parser.py
git commit -m "wip 2" >/dev/null

# Продвигаем main вперёд (создаёт конфликт с feature/cache для rebase)
git checkout main >/dev/null 2>&1
cat <<'EOF' > cache.conf
CACHE_TTL=60
MAX_CONN=100
EOF
git add cache.conf
git commit -m "perf: raise MAX_CONN to 100" >/dev/null
git push origin main >/dev/null 2>&1

echo "Стенд Lab 03b готов! Перейди в рабочую копию:"
echo "  cd $REPO"
