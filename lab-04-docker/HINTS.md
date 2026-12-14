# Подсказки для Lab 04

<details>
<summary>Задача 1: оптимальный Dockerfile и .dockerignore</summary>

`task1-dockerfile/.dockerignore`:
```text
big_dump.bin
.env
```

`task1-dockerfile/Dockerfile`:
```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python3", "app.py"]
```

Сборка: `docker build -t lab04-app:optimized ./task1-dockerfile`

</details>

<details>
<summary>Задача 2 и 3: фрагменты docker-compose.yml</summary>

```yaml
  worker-crash:
    ...
    environment:
      - API_TOKEN=lab04-secret

  mem-hog:
    ...
    mem_limit: 128m

  store:
    ...
    volumes:
      - redis_data:/data
    networks:
      - private_net

  api:
    ...
    networks:
      - public_net
      - private_net
```

И в самом низу `docker-compose.yml`:
```yaml
volumes:
  redis_data:
```

</details>
