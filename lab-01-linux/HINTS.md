# Подсказки для Lab 01

Попробуй сначала решить задачи сам. Заглядывай сюда, только если застрял.

<details>
<summary>Задача 1: как найти и убить процесс на порту 8080</summary>

```bash
ss -tulpn | grep 8080
# Увидишь PID процесса (например, pid=14)
ps -fp <PID>
kill <PID>
# Запускаем основное приложение в фоне:
nohup python3 /opt/app/server.py >/var/log/app.log 2>&1 &
curl http://localhost:8080
```

</details>

<details>
<summary>Задача 2: как найти удалённый открытый файл</summary>

```bash
lsof +L1
# или
lsof | grep deleted
# Найдёшь PID процесса leak.py и файл /tmp/ghost-cache.bin (deleted)
kill <PID>
```

</details>

<details>
<summary>Задача 3: права на backup.sh и файлы</summary>

1. Посмотри `cat /opt/scripts/backup.sh` — там указан `/etc/app/config.cfg` вместо `/etc/app/config.conf`.
2. Выдай права:
```bash
chmod +x /opt/scripts/backup.sh
chown devops:devops /var/backups/app
chgrp devops /etc/app/config.conf
chmod 640 /etc/app/config.conf
```
3. Проверь от имени `devops`:
```bash
su - devops -c "/opt/scripts/backup.sh"
ls -la /var/backups/app/
```

</details>

<details>
<summary>Задача 4: разбор access.log одной строкой</summary>

Количество 502 (9-я колонка в стандартном формате access.log — статус код):
```bash
awk '$9 == 502 {count++} END {print count}' /var/log/nginx/access.log
```

Топ IP-адресов (1-я колонка):
```bash
awk '{print $1}' /var/log/nginx/access.log | sort | uniq -c | sort -nr | head -n 5
```

Записать ответ:
```bash
cat <<'EOF' > /root/answers/task4.txt
502_COUNT=...
TOP_IP=...
EOF
```

</details>
