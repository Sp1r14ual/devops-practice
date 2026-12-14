# Подсказки для Lab 02c

<details>
<summary>Задача 1: upstream app_pool</summary>

```nginx
upstream app_pool {
    server backend-1:9000 max_fails=2 fail_timeout=10s;
    server backend-2:9000 max_fails=2 fail_timeout=10s;
}
```
И в `location /api/`:
```nginx
proxy_pass http://app_pool;
```

</details>

<details>
<summary>Задача 2: limit_req</summary>

Вне `server`:
```nginx
limit_req_zone $binary_remote_addr zone=login_limit:10m rate=2r/s;
```
Внутри `location /login`:
```nginx
limit_req zone=login_limit burst=2 nodelay;
limit_req_status 429;
proxy_pass http://backend-1:9000;
```

</details>

<details>
<summary>Задача 3: allow / deny</summary>

```nginx
location /internal/metrics {
    allow 127.0.0.1;
    deny all;
    proxy_pass http://backend-1:9000;
}
```

</details>

<details>
<summary>Задача 4: gzip</summary>

Внутри `server`:
```nginx
gzip on;
gzip_types application/json text/plain;
gzip_min_length 256;
```

</details>
