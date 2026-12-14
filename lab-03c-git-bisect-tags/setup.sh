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

# Скрипт проверки для bisect
cat <<'EOF' > test_calc.sh
#!/bin/bash
RES=$(python3 calc.py)
[ "$RES" = "90" ]
EOF
chmod +x test_calc.sh

cat <<'EOF' > calc.py
print(90)
EOF
cat <<'EOF' > .gitignore
*.log
EOF
git add calc.py test_calc.sh .gitignore
git commit -m "init: working calc and test" >/dev/null

# Несколько хороших коммитов
for i in 1 2 3 4; do
    echo "# step $i" >> notes.txt
    git add notes.txt
    git commit -m "chore: docs step $i" >/dev/null
done

# Поломка на коммите c6 (culprit!)
cat <<'EOF' > calc.py
print(80)
EOF
git add calc.py
git commit -m "refactor: optimize discount formula" >/dev/null
CULPRIT_HASH=$(git rev-parse HEAD)
echo "$CULPRIT_HASH" > "$WS/.expected_culprit"

# Ещё несколько коммитов после поломки (включая случайно закоммиченный .env)
echo "DB_PASS=super_secret_123" > .env
git add .env
git commit -m "chore: add local env file by mistake" >/dev/null

for i in 5 6 7 8 9; do
    echo "# step $i" >> notes.txt
    git add notes.txt
    git commit -m "feat: module update $i" >/dev/null
done

git push -u origin main >/dev/null 2>&1

# Задача 4: создаём потерянный коммит в detached HEAD и возвращаемся на main
git checkout --detach HEAD >/dev/null 2>&1
echo "RECOVERY_KEY=ok" > important.conf
git add important.conf
git commit -m "feat: save important config" >/dev/null
git checkout main >/dev/null 2>&1

echo "Стенд Lab 03c готов! Перейди в рабочую копию:"
echo "  cd $REPO"
