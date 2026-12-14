# Lab 01g: Сигналы, зомби-процессы, `systemd`-юнит, время и лимиты (`ulimit`)

Практика по управлению жизненным циклом процессов в Linux: горячая перезагрузка конфигурации по `SIGHUP`, принудительное снятие `SIGKILL`, диагностика зомби-процессов (`Z`), настройка `systemd`-юнита и лимитов ресурсов.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-01g-linux-processes-systemd-limits
docker compose up -d --build
docker compose exec server bash
```

Проверка: `/opt/verify.sh`

---

## Задания

### Задача 1. Сигналы `SIGHUP` (без рестарта) и `SIGKILL` (`kill -9`)
1. В системе запущен демон `/opt/app/config_daemon.py` с конфигом `/etc/app/daemon.conf` (`MODE=old`).  
   Измени в `/etc/app/daemon.conf` значение на `MODE=reload_ok` и отправь процессу сигнал **`SIGHUP`** (`kill -HUP <PID>`), чтобы демон перечитал конфиг **не меняя своего PID**!
2. Также работает зависший процесс `/opt/app/stubborn.py`, который игнорирует обычный `kill` (`SIGTERM`). Заверши его жёстким сигналом **`SIGKILL`** (`kill -9 <PID>`).

---

### Задача 2. Диагностика зомби-процессов (`Z` / `<defunct>`)
1. Найди процесс в состоянии `Z` (`ps -eo pid,ppid,stat,comm | grep Z`).
2. Запиши `PPID` (идентификатор родительского процесса, который не освобождает потомка) в `/root/answers/zombie_ppid.txt`.
3. Заверши родительский процесс (`kill <PPID>`), чтобы зомби исчез из таблицы процессов.

---

### Задача 3. Конфигурация `systemd`-юнита и лимитов `nofile`
1. Отредактируй `/etc/systemd/system/myapp.service`:
   - `User=devops`
   - `ExecStart=/usr/bin/python3 /opt/app/myapp.py`
   - добавь `Restart=on-failure` и `LimitNOFILE=65536`.
2. Создай файл `/etc/security/limits.d/99-app.conf`, задающий для пользователя `devops` лимит открытых файлов `nofile` равным `65536` (например: `devops soft nofile 65536` и `devops hard nofile 65536`).

---

### Задача 4. Часовой пояс (`UTC`) и диагностика RAM (`free -m`)
1. На серверах в продакшене обычно используют **UTC**. Переключи симлинк `/etc/localtime` на `/usr/share/zoneinfo/UTC` и запиши `UTC` в `/etc/timezone` (проверь `date +%Z` -> `UTC`).
2. Посмотри общий объём оперативной памяти в мегабайтах (`free -m`) и запиши только число в `/root/answers/mem_total.txt`.
