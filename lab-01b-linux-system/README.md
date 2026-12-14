# Lab 01b: Linux — процессы, CRLF, архивы, find и cron

Вторая лаба по Linux. Здесь собраны проблемы, с которыми сталкиваешься на живых серверах не реже, чем с занятыми портами: паразитная нагрузка CPU, Windows-переносы строк (`CRLF`), битые симлинки, тысячи старых файлов и ошибки в `/etc/cron.d/`.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-01b-linux-system
docker compose up -d --build
docker compose exec server bash
```

Проверка прогресса (внутри контейнера):

```bash
/opt/verify.sh
```

---

## Задания

### Задача 1. Остановить паразитный процесс и поднять воркер
1. Посмотри список процессов (`ps aux` / `top`), найди процесс `cpu_spinner.py` и останови его.
2. Запусти полезный сервис `/opt/app/worker.py` в фоне (`nohup python3 /opt/app/worker.py >/var/log/worker.log 2>&1 &`).
3. Убедись, что `curl http://localhost:8080/status` возвращает `worker-ok`.

---

### Задача 2. Битый симлинк и проблема `CRLF` (`^M`)
Попробуй выполнить команду `deploy-check` из терминала — она не работает.
1. Проверь `ls -la /usr/local/bin/deploy-check` — симлинк ведёт на несуществующий файл, хотя рядом в `/opt/tools/` лежит `deploy_check.sh`.
2. После исправления симлинка и выдачи `+x` скрипт всё равно может падать с `bad interpreter` из-за `\r\n` (CRLF).
3. Удали `\r` из `/opt/tools/deploy_check.sh` (например, через `sed -i 's/\r$//'`), сделай файл исполняемым и проверь `deploy-check` -> должно вывести `DEPLOY_CHECK_OK`.

---

### Задача 3. Очистка старых файлов (`find`), распаковка `tar.gz` и `jq`
1. В `/var/spool/jobs/` накопилось 500 старых файлов `tmp_*.job` (старше 7 дней) и 5 нужных `active_*.job` (созданы сегодня). Удали **только** файлы старше 7 дней (`-mtime +7`), не задев `active_*.job`.
2. Распакуй архив `/opt/incoming/release.tar.gz` в директорию `/opt/releases/`.
3. Извлеки поле `version` из `/opt/releases/manifest.json` с помощью `jq` и сохрани только номер версии (без кавычек) в `/root/answers/version.txt`.

---

### Задача 4. Сломанный cron-файл и отсутствующая директория
В `/etc/cron.d/health-report` настроено задание каждые 5 минут запускать `/opt/scripts/health_report.sh`, но:
1. В файлах `/etc/cron.d/*` формат отличается от пользовательского `crontab -e`: после расписания обязательно указывается имя пользователя (`root`). Поправь `/etc/cron.d/health-report`.
2. Запусти `/opt/scripts/health_report.sh` вручную — он упадёт, так как директории `/var/log/reports` не существует. Создай директорию, повторно запусти скрипт и убедись, что в `/var/log/reports/health.log` появилась запись `status=worker-ok`.
