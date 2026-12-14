# Подсказки для Lab 02b

<details>
<summary>Задача 1: client_max_body_size</summary>

```nginx
location /upload {
    client_max_body_size 10m;
    proxy_pass http://backend:9000;
}
```

</details>

<details>
<summary>Задача 2: proxy_read_timeout</summary>

```nginx
location /slow {
    proxy_pass http://backend:9000;
    proxy_read_timeout 10s;
}
```

</details>

<details>
<summary>Задача 3: HTTP -> HTTPS</summary>

Раскомментируй два последних блока `server` в `/etc/nginx/conf.d/default.conf` и выполни `nginx -t && nginx -s reload`.

</details>

<details>
<summary>Задача 4: alias и Cache-Control</summary>

```nginx
location /assets/ {
    alias /var/www/static/;
    add_header Cache-Control "public, max-age=3600";
}
```

</details>
