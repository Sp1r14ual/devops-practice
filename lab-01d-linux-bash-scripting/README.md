# Lab 01d: Автоматизация на Bash (переменные, кавычки, потоки, циклы, `trap`)

Практика по написанию надёжных Bash-скриптов: работа с аргументами, экранирование кавычек, разделение `stdout`/`stderr`, циклы `while read`, функции, `trap` и переменные окружения.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-01d-linux-bash-scripting
docker compose up -d --build
docker compose exec server bash
```

Проверка: `/opt/verify.sh`

---

## Задания

### Задача 1. Аргументы, кавычки и пробелы в именах файлов
Открой `/opt/scripts/greet.sh`:
1. Если первый аргумент `$1` не передан (пуст), скрипт должен вывести ошибку в `stderr` и завершиться с кодом `1` (`[ -z "${1:-}" ] && exit 1`).
2. Исправь `echo 'Hello, $NAME!'` — одинарные кавычки подавляют раскрытие переменных, нужны двойные.
3. Оберни `$REPORT` в двойные кавычки (`cat "$REPORT"`), чтобы не ломалось на пробеле в `daily summary.txt`.

---

### Задача 2. Разделение потоков (`stdout` и `stderr`)
Скрипт `/opt/scripts/split_streams.sh` запускает `noisy_job.py`.  
Настрой перенаправление так, чтобы обычный вывод (`1>`) попадал в `/var/log/job.out`, а ошибки (`2>`) — в `/var/log/job.err`.

---

### Задача 3. Функции, цикл `while read` и `trap`
Открой `/opt/scripts/check_targets.sh`:
1. Опиши функцию `cleanup() { rm -f "$LOCK"; }` и зарегистрируй `trap cleanup EXIT`, чтобы lock-файл удалялся при любом выходе из скрипта.
2. Добавь цикл чтения `/etc/app/targets.txt`:
   ```bash
   while IFS=: read -r name status; do
       log_item "$name" "$status"
   done < /etc/app/targets.txt
   ```
3. Запусти `/opt/scripts/check_targets.sh` и проверь `/var/log/targets_ok.txt`.

---

### Задача 4. Глобальная переменная окружения (`export`)
Создай файл `/etc/profile.d/app_env.sh` со строкой:
```bash
export APP_ENV=staging
```
Проверь в новой login-сессии: `bash -lc 'echo $APP_ENV'`.
