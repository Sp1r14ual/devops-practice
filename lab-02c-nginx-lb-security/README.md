# Lab 02c: Nginx — балансировка (`upstream`), Rate Limiting, ACL и Gzip

Третья лаба по Nginx: учимся балансировать нагрузку на несколько бэкендов, защищать эндпоинты от спама (`429`), закрывать внутренние метрики (`403`) и включать сжатие трафика (`gzip`).

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-02c-nginx-lb-security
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

### Задача 1. Балансировка нагрузки (`upstream`)
Сейчас все запросы `/api/*` уходят только на `backend-1`.  
1. Определи блок `upstream app_pool` с серверами `backend-1:9000` и `backend-2:9000` (желательно с `max_fails=2 fail_timeout=10s;`).
2. В `location /api/` замени `proxy_pass http://backend-1:9000;` на `proxy_pass http://app_pool;`.
3. Выполни несколько раз `curl http://localhost/api/whoami` — ответы должны чередоваться между `"backend":"1"` и `"backend":"2"`.

---

### Задача 2. Защита `/login` через `limit_req` (`429 Too Many Requests`)
1. Вверху файла `/etc/nginx/conf.d/default.conf` (на уровне `http`, вне `server`) задай зону:
   ```nginx
   limit_req_zone $binary_remote_addr zone=login_limit:10m rate=2r/s;
   ```
2. В `location /login` добавь:
   ```nginx
   limit_req zone=login_limit burst=2 nodelay;
   limit_req_status 429;
   ```
3. Проверь серией быстрых запросов — часть должна получить `HTTP 429`.

---

### Задача 3. Ограничение доступа к `/internal/metrics` (`403`)
Эндпоинт `/internal/metrics` не должен торчать наружу!  
Настрой в `location /internal/metrics` правила доступа так, чтобы:
- с `127.0.0.1` (локальный мониторинг/скрипт) отдавался `200 OK`,
- со всех остальных IP (включая хост `http://localhost:8088/internal/metrics`) отдавался `403 Forbidden`.

---

### Задача 4. Gzip-сжатие ответов
Эндпоинт `/big` отдаёт крупный JSON. Включи в блоке `server` сжатие для `application/json`:
```nginx
gzip on;
gzip_types application/json text/plain;
gzip_min_length 256;
```
Убедись: `curl -sI -H "Accept-Encoding: gzip" http://localhost/big` содержит `Content-Encoding: gzip`.
