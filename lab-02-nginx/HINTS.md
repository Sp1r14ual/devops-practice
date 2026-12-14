# Подсказки для Lab 02

Попробуй сначала разобраться сам через `curl -v` и `tail -n 20 /var/log/nginx/error.log`.

<details>
<summary>Задача 1: 502 Bad Gateway на /api/health</summary>

Посмотри ошибку в логе:
```bash
tail -n 20 /var/log/nginx/error.log
```
Увидишь `connect() failed (111: Connection refused) while connecting to upstream, upstream: "http://127.0.0.1:8000/api/health"`.
В Docker Compose каждый сервис доступен по имени сервиса в сети `webnet`. Проверяем:
```bash
getent hosts api-backend
curl http://api-backend:9000/api/health
```
В `location /api/` замени на:
```nginx
proxy_pass http://api-backend:9000;
```

</details>

<details>
<summary>Задача 2: разница proxy_pass со слэшем и без слэша</summary>

В Nginx:
- `proxy_pass http://api-backend:9000;` (без URI-пути в конце) передаёт исходный путь целиком (`/v1/users`).
- `proxy_pass http://api-backend:9000/;` (со слэшем `/` в конце) заменяет совпавший префикс `location /v1/` на `/`, поэтому на бэкенд приходит `/users`!

</details>

<details>
<summary>Задача 3: стандартные proxy_set_header в Nginx</summary>

Внутри `location /whoami`:
```nginx
location /whoami {
    proxy_pass http://api-backend:9000;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
}
```

</details>

<details>
<summary>Задача 4: отдельный server для status.local</summary>

```nginx
server {
    listen 80;
    server_name status.local;

    location / {
        return 200 "status-page-ok\n";
    }
}
```
После редактирования:
```bash
nginx -t && nginx -s reload
```

</details>
