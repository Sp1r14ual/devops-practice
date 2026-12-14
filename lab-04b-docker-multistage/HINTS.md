# Подсказки для Lab 04b

<details>
<summary>Задача 1: Multi-stage Dockerfile</summary>

```dockerfile
FROM python:3.12 AS builder
WORKDIR /build
COPY app.py /build/app.py
RUN dd if=/dev/zero of=/tmp/build_junk.bin bs=1M count=15 status=none \
    && echo "build-1.0.0" > /build/version.txt

FROM python:3.12-alpine
RUN adduser -D appuser
WORKDIR /app
COPY --from=builder /build/app.py /app/app.py
COPY --from=builder /build/version.txt /app/version.txt
USER appuser
CMD ["python3", "/app/app.py"]
```

</details>

<details>
<summary>Задачи 2 и 3: healthcheck + rw volume</summary>

В `docker-compose.yml`:
```yaml
services:
  api:
    image: python:3.12-alpine
    container_name: lab04b-api
    ports:
      - "8089:8000"
    volumes:
      - ./services/api.py:/app/api.py:ro
      - ./data:/app/data
    command: ["python3", "/app/api.py"]
    healthcheck:
      test: ["CMD", "python3", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"]
      interval: 2s
      timeout: 2s
      retries: 5
      start_period: 2s

  worker:
    image: python:3.12-alpine
    container_name: lab04b-worker
    depends_on:
      api:
        condition: service_healthy
    volumes:
      - ./services/worker.py:/app/worker.py:ro
    command: ["python3", "/app/worker.py"]
```

</details>
