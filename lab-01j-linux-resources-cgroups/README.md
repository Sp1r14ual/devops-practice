# Lab 01j: Диагностика ресурсов Linux (`/proc/<PID>`, `renice`, `cgroups`, OOM)

Комплексная миссия «Сервер задыхается»: разбираем контекст запущенного процесса в `/proc`, управляем приоритетами CPU (`renice`), читаем реальные лимиты памяти контейнера из **cgroups** и настраиваем приоритет жертвы для **OOM Killer** (`oom_score_adj`).

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-01j-linux-resources-cgroups
docker compose up -d --build
docker compose exec server bash
```

Проверка: `/opt/verify.sh`

---

## Задания

### Задача 1. Контекст процесса через `/proc/<PID>`
Найди PID процесса `mystery_worker.py` (`pgrep -af mystery_worker`).
1. Прочитай его переменные окружения через `/proc/<PID>/environ` (`tr '\0' '\n' < /proc/<PID>/environ`) и найди значение `WORKER_TOKEN`.
2. Узнай рабочую директорию процесса (`ls -l /proc/<PID>/cwd` или `readlink /proc/<PID>/cwd`).
3. Запиши результат в `/root/answers/proc_ctx.txt`:
   ```text
   TOKEN=<значение>
   CWD=<путь>
   ```

---

### Задача 2. CPU: `load average`, `nproc` и `renice`
1. Посмотри загрузку и ядра: `uptime`, `/proc/loadavg` и `nproc`.
2. Найди PID процесса `batch_calc.py` и снизь его приоритет на `+15`, чтобы он не мешал важным сервисам (`renice +15 -p <PID>`).
3. Запиши число доступных ядер в `/root/answers/cpu.txt`:
   ```text
   CPUS=<число_из_nproc>
   ```

---

### Задача 3. Оперативная память (`free -m`) и `cgroups`
В `docker-compose.yml` этому контейнеру задано ограничение `mem_limit: 256m`.
1. Выполни `free -m` и обрати внимание на разницу между столбцами `free` и `available` (память с учётом кэша, который ядро может освободить).
2. Посмотри жёсткий лимит памяти **cgroups** прямо из файловой системы ядра:
   ```bash
   cat /sys/fs/cgroup/memory.max
   ```
3. Запиши полученное число байт (`268435456` для 256 MiB) в `/root/answers/cgroup_mem.txt`:
   ```text
   MEM_MAX_BYTES=<число>
   ```

---

### Задача 4. OOM Killer (`oom_score_adj`) и `vmstat`
1. Посмотри сводку CPU, swap и I/O (`vmstat 1 3`).
2. Чтобы при нехватке памяти ядро в первую очередь завершало второстепенный `batch_calc.py`, увеличь его `oom_score_adj` до `800`:
   ```bash
   echo 800 > /proc/<BPID>/oom_score_adj
   ```
   Проверь `cat /proc/<BPID>/oom_score` до и после изменения.
