# Lab 02: Сети и Nginx («Почему прод отдаёт 502 и 404?»)

В этой лабе у нас два контейнера в одной Docker-сети (`webnet`):
- `proxy` — Nginx на 80-м порту (проброшен на хост как `http://localhost:8081`).
- `api-backend` — Python API-сервис в соседнем контейнере.

Твоя задача — диагностировать проблемы с проксированием в `/etc/nginx/conf.d/default.conf`, опираясь на логи Nginx и сетевые утилиты, и привести всё в рабочее состояние.

## Быстрый старт

Сначала останови предыдущую лабу (если ещё запущена):

```bash
cd /home/sp1r14ual/devops-practice/lab-01-linux && docker compose down
```

Затем подними Lab 02 и зайди в контейнер `proxy`:

```bash
cd /home/sp1r14ual/devops-practice/lab-02-nginx
docker compose up -d --build
docker compose exec proxy bash
```

После правок конфига `/etc/nginx/conf.d/default.conf` всегда проверяй синтаксис и мягко перезагружай Nginx:

```bash
nginx -t && nginx -s reload
```

Проверить выполнение всех заданий (внутри `proxy`):

```bash
/opt/verify.sh
```

---

## Задания

### Задача 1. `502 Bad Gateway` на `/api/health`
Выполни запрос `curl -i http://localhost/api/health` — Nginx отдаёт `502 Bad Gateway`.

**Что нужно сделать:**
1. Посмотреть `/var/log/nginx/error.log` и понять, почему Nginx получил ошибку (`Connection refused`).
2. Проверить через DNS/сеть, по какому имени и порту доступен контейнер `api-backend` (подсказка: `getent hosts api-backend` / `dig api-backend` и `curl http://api-backend:9000/api/health`).
3. Исправить `proxy_pass` в `/etc/nginx/conf.d/default.conf` и применить конфиг.
4. Убедиться, что `curl http://localhost/api/health` возвращает `{"status": "ok", "service": "api-backend"}`.

---

### Задача 2. `404 Not Found` на `/v1/users`
Бэкенд умеет отдавать список пользователей по пути `/users`, но внешний URL в Nginx должен остаться `/v1/users`.  
Сейчас `curl -i http://localhost/v1/users` возвращает `404` с телом `{"error": "not found", "path": "/v1/users"}`.

**Что нужно сделать:**
Понять, почему на бэкенд уходит префикс `/v1/`, и исправить директиву `proxy_pass` в `location /v1/` (без создания отдельного эндпоинта на бэкенде!), чтобы `curl http://localhost/v1/users` возвращал `200 OK` с пользователями.

---

### Задача 3. Проброс заголовков клиента (`/whoami`)
Выполни:

```bash
curl -H "Host: my-app.local" http://localhost/whoami
```

Сейчас бэкенд видит `"host": "api-backend:9000"`, а `"x_real_ip"` и `"x_forwarded_for"` равны `null`.  
В реальном проде из-за этого бэкенд не знает реальный IP пользователя (в логах везде IP балансировщика) и неверно формирует ссылки/редиректы.

**Что нужно сделать:**
Настроить в `location /whoami` передачу заголовков `Host`, `X-Real-IP` и `X-Forwarded-For` через `proxy_set_header`.

---

### Задача 4. Виртуальный хост (`server_name`)
На одном Nginx часто живут несколько сайтов на одном порту `80`, различаясь по заголовку `Host`.

**Что нужно сделать:**
Раскомментировать и настроить второй блок `server` в `/etc/nginx/conf.d/default.conf` так, чтобы:
- `curl http://localhost/` по-прежнему отдавал `Nginx is up!`
- `curl -H "Host: status.local" http://localhost/` отдавал `status-page-ok`
