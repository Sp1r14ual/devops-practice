#!/bin/bash

PASS=0
FAIL=0

pass() { echo "[PASS] $1"; PASS=$((PASS + 1)); }
fail() { echo "[FAIL] $1"; FAIL=$((FAIL + 1)); }

echo "=== Проверка Lab 01j: Ресурсы Linux (/proc, renice, cgroups, OOM) ==="
echo ""

# Задача 1: WORKER_TOKEN и CWD из /proc/<PID>
CTX="/root/answers/proc_ctx.txt"
TOK=$(grep -E "^TOKEN=" "$CTX" 2>/dev/null | cut -d= -f2 | tr -d ' \r' || true)
CWD=$(grep -E "^CWD=" "$CTX" 2>/dev/null | cut -d= -f2 | tr -d ' \r' || true)
if [[ "$TOK" == "proc_secret_774" && "$CWD" == "/opt/secret_workspace" ]]; then
    pass "Задача 1: контекст процесса из /proc/<PID>/environ и cwd найден верно"
else
    fail "Задача 1: в $CTX ожидались TOKEN=proc_secret_774 и CWD=/opt/secret_workspace (сейчас '$TOK', '$CWD')"
fi

# Задача 2: batch_calc.py имеет nice >= 10 и cpu.txt содержит nproc
BPID=$(pgrep -f "/opt/app/batch_calc.py" | head -n1 || true)
BNICE=$(ps -o ni= -p "$BPID" 2>/dev/null | tr -d ' ' || echo "0")
EXP_CPU=$(nproc)
ANS_CPU=$(grep -E "^CPUS=" /root/answers/cpu.txt 2>/dev/null | cut -d= -f2 | tr -d ' \r' || true)
if [[ -n "$BPID" && "$BNICE" -ge 10 && "$ANS_CPU" == "$EXP_CPU" ]]; then
    pass "Задача 2: приоритет batch_calc.py понижен (NI=$BNICE), nproc=$EXP_CPU записан"
else
    fail "Задача 2: проверь renice >= 10 для batch_calc.py (сейчас NI=$BNICE) и CPUS=$EXP_CPU в /root/answers/cpu.txt (сейчас '$ANS_CPU')"
fi

# Задача 3: cgroup_mem.txt содержит точный лимит памяти контейнера в байтах (из /sys/fs/cgroup/memory.max)
EXP_CGROUP=$(cat /sys/fs/cgroup/memory.max 2>/dev/null || cat /sys/fs/cgroup/memory/memory.limit_in_bytes 2>/dev/null || echo "")
ANS_CG=$(grep -E "^MEM_MAX_BYTES=" /root/answers/cgroup_mem.txt 2>/dev/null | cut -d= -f2 | tr -d ' \r' || true)
if [[ -n "$EXP_CGROUP" && "$ANS_CG" == "$EXP_CGROUP" ]]; then
    pass "Задача 3: лимит памяти cgroups ($EXP_CGROUP байт) прочитан верно"
else
    fail "Задача 3: в /root/answers/cgroup_mem.txt ожидалось MEM_MAX_BYTES=$EXP_CGROUP (сейчас '$ANS_CG')"
fi

# Задача 4: oom_score_adj у batch_calc.py >= 500
OOM_ADJ=$(cat "/proc/${BPID}/oom_score_adj" 2>/dev/null || echo "0")
if [[ -n "$BPID" && "$OOM_ADJ" -ge 500 ]]; then
    pass "Задача 4: для batch_calc.py выставлен oom_score_adj=$OOM_ADJ (OOM-приоритет повышен)"
else
    fail "Задача 4: проверь /proc/$BPID/oom_score_adj >= 500 (сейчас '$OOM_ADJ')"
fi

echo ""
echo "Итого: $PASS пройдено, $FAIL не пройдено."
[ "$FAIL" -eq 0 ] && exit 0 || exit 1
