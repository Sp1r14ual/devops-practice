# Lab 01c: Сетевая диагностика в Linux (`ss`, `getent`, `nc`, `curl`)

В этой лабе два контейнера в общей Docker-сети (`lab01c-net`):
- `client` — диагностическая нода (куда мы заходим через `bash`).
- `api` (имя сервиса / `hostname` в сети: `api-svc`) — Python API на порту `8000`.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-01c-linux-network
docker compose up -d --build
docker compose exec client bash
```

Проверка прогресса (внутри `client`):

```bash
/opt/verify.sh
```

---

## Задания

### Задача 1. Ложная запись в `/etc/hosts`
Внутри `client` выполни `curl -v http://api-svc:8000/health`. Обрати внимание, к какому IP-адресу пытается подключиться `curl` (`127.0.0.1` вместо IP контейнера `api`!).  
Проверь `/etc/hosts` и `dig api-svc` / `getent hosts api-svc`. Удали ошибочную строку для `api-svc` из `/etc/hosts`.

---

### Задача 2. Сервис слушает `127.0.0.1` вместо `0.0.0.0`
После исправления `/etc/hosts` запрос `curl -v http://api-svc:8000/health` всё ещё падает с `Connection refused`!  
1. Зайди во второй терминал и проверь сокеты внутри контейнера `api`:
   ```bash
   docker compose exec api ss -tlnp
   ```
   Ты увидишь `127.0.0.1:8000` — это значит, сервис принимает подключения **только с localhost внутри своего контейнера**.
2. Исправь `BIND_HOST` в файле `api/api.py` (на хосте или в контейнере) на `"0.0.0.0"` и перезапусти сервис:
   ```bash
   docker compose restart api
   ```
3. Убедись, что из `client` команда `curl http://api-svc:8000/health` возвращает `OK`.

---

### Задача 3. Флаги `curl` и редиректы (`302 Found`)
Скрипт `/opt/scripts/check_api.sh` внутри `client` проверяет эндпоинт `/redirect-health`, который возвращает `302 Found` с заголовком `Location: /health`.  
Сейчас скрипт ничего не выводит, потому что `curl` по умолчанию не следует за редиректами.  
Добавь флаги `-f` (падать на 4xx/5xx) и `-L` (следовать за редиректами) в `/opt/scripts/check_api.sh` и проверь его запуск.

---

### Задача 4. `Connection refused` vs `Connection timed out`
Внутри `client` проверь два адреса через `nc` (netcat) с таймаутом 2 секунды:
```bash
nc -zv -w 2 api-svc 9999
nc -zv -w 2 10.255.255.1 80
```
Определи, где возникает `refused` (хост доступен, но порт никто не слушает), а где `timeout` (пакеты теряются / фаервол дропает трафик), и запиши результат в `/root/answers/net_diag.txt`:
```text
PORT_9999=refused
BLACKHOLE=timeout
```
