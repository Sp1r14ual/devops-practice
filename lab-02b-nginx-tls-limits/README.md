# Lab 02b: Nginx — TLS/HTTPS, лимиты (`413`), таймауты (`504`) и статика (`alias`)

Продолжение темы Nginx. Разбираем 4 классических проблемы продакшена: отклонение больших загрузок (`413`), обрыв медленных отчётов (`504`), подключение TLS-сертификата с редиректом и разницу между `root` и `alias`.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-02b-nginx-tls-limits
docker compose up -d --build
docker compose exec proxy bash
```

После правок `/etc/nginx/conf.d/default.conf`:
```bash
nginx -t && nginx -s reload
```

Проверка прогресса (внутри `proxy`):
```bash
/opt/verify.sh
```

---

## Задания

### Задача 1. `413 Request Entity Too Large` на `/upload`
Отправь файл 2 МБ на эндпоинт `/upload`:
```bash
dd if=/dev/zero bs=1M count=2 | curl -i --data-binary @- http://localhost/upload
```
По умолчанию в Nginx `client_max_body_size` равен `1m`. Увеличь лимит до `10m` для `/upload` (или на уровне `server`).

---

### Задача 2. `504 Gateway Timeout` на `/slow`
Выполни `curl -i http://localhost/slow`. Бэкенд генерирует отчёт 3 секунды, но Nginx обрывает соединение через 1 секунду и отдаёт `504`.  
Увеличь `proxy_read_timeout` в `location /slow` (например, до `10s`).

---

### Задача 3. HTTPS (TLS) и `301` редирект для `secure.local`
Self-signed сертификаты уже лежат в `/etc/nginx/ssl/server.crt` и `/etc/nginx/ssl/server.key`.  
Раскомментируй и проверь в `/etc/nginx/conf.d/default.conf` оба блока `server` для `secure.local`:
1. Порт `80` должен возвращать `301` редирект на `https://$host$request_uri`.
2. Порт `443 ssl` должен принимать TLS-трафик и проксировать на `http://backend:9000`.
Проверь:
```bash
curl -I -H "Host: secure.local" http://localhost/health
curl -k --resolve secure.local:443:127.0.0.1 https://secure.local/health
```

---

### Задача 4. Статика: `root` vs `alias` и `Cache-Control`
Файл `app.js` лежит в `/var/www/static/app.js`, но `curl -i http://localhost/assets/app.js` возвращает `404`!  
1. Замени `root /var/www/static;` на `alias /var/www/static/;` (обрати внимание на закрывающий слэш!).
2. Добавь заголовок кэширования: `add_header Cache-Control "public, max-age=3600";`.
