# Подсказки для Lab 01j

<details>
<summary>Задача 1: /proc/<PID>/environ и cwd</summary>

```bash
PID=$(pgrep -f mystery_worker.py)
tr '\0' '\n' < /proc/$PID/environ | grep WORKER_TOKEN
readlink /proc/$PID/cwd

cat <<'EOF' > /root/answers/proc_ctx.txt
TOKEN=proc_secret_774
CWD=/opt/secret_workspace
EOF
```

</details>

<details>
<summary>Задача 2: renice и nproc</summary>

```bash
BPID=$(pgrep -f batch_calc.py)
renice +15 -p "$BPID"
echo "CPUS=$(nproc)" > /root/answers/cpu.txt
```

</details>

<details>
<summary>Задача 3: /sys/fs/cgroup/memory.max</summary>

```bash
MAX=$(cat /sys/fs/cgroup/memory.max 2>/dev/null || cat /sys/fs/cgroup/memory/memory.limit_in_bytes)
echo "MEM_MAX_BYTES=$MAX" > /root/answers/cgroup_mem.txt
```

</details>

<details>
<summary>Задача 4: oom_score_adj</summary>

```bash
BPID=$(pgrep -f batch_calc.py)
echo 800 > /proc/$BPID/oom_score_adj
```

</details>
