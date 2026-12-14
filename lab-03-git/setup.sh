#!/bin/bash
set -euo pipefail

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
WORK_DIR="$BASE_DIR/workspace"

rm -rf "$WORK_DIR"
mkdir -p "$WORK_DIR"

git init --bare "$WORK_DIR/remote.git" >/dev/null
git -C "$WORK_DIR/remote.git" symbolic-ref HEAD refs/heads/main

git clone "$WORK_DIR/remote.git" "$WORK_DIR/repo" >/dev/null 2>&1
cd "$WORK_DIR/repo"

git config user.name "DevOps Student"
git config user.email "student@devops.local"
git checkout -b main >/dev/null 2>&1 || true

# Базовые файлы
cat <<'EOF' > app.conf
PORT=8000
TIMEOUT=10
EOF

cat <<'EOF' > db.conf
DB_HOST=postgres.internal
DB_PORT=5432
EOF

git add app.conf db.conf
git commit -m "chore: initial configs" >/dev/null
git push -u origin main >/dev/null 2>&1

# --- Подготовка Задачи 1 (merge-конфликт) ---
git checkout -b feature/ports >/dev/null 2>&1
cat <<'EOF' > app.conf
PORT=8080
TIMEOUT=10
EOF
git add app.conf
git commit -m "feat: change app port to 8080" >/dev/null

git checkout main >/dev/null 2>&1
cat <<'EOF' > app.conf
PORT=8000
TIMEOUT=30
EOF
git add app.conf
git commit -m "perf: increase timeout to 30" >/dev/null
git push origin main >/dev/null 2>&1

# --- Подготовка Задачи 3 (сломанный коммит уже в origin/main) ---
cat <<'EOF' > db.conf
DB_HOST=broken-host-123
DB_PORT=0000
EOF
git add db.conf
git commit -m "bad: break database url" >/dev/null
git push origin main >/dev/null 2>&1

# --- Подготовка Задачи 2 (опечатка + забытый файл в ветке feature/readme) ---
git checkout -b feature/readme >/dev/null 2>&1
echo "# App Docs" > README.md
git add README.md
git commit -m "fix: tyop in docs" >/dev/null
echo "APP_ENV=prod" > ENV.md

# --- Подготовка Задачи 4 (потерянный коммит через reset --hard) ---
git checkout -b feature/metrics main >/dev/null 2>&1
echo "http_requests_total 1" > metrics.txt
git add metrics.txt
git commit -m "feat: add prometheus endpoint" >/dev/null
git reset --hard HEAD~1 >/dev/null

# Возвращаемся в main
git checkout main >/dev/null 2>&1

echo "Стенд Lab 03 готов! Рабочий репозиторий: $WORK_DIR/repo"
