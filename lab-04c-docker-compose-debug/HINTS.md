# Подсказки для Lab 04c

<details>
<summary>Задача 2: заменить директорию на файл</summary>

```bash
rm -rf config/settings.conf
echo "MODE=prod" > config/settings.conf
```

</details>

<details>
<summary>Задачи 1, 3, 4: исправленный docker-compose.yml</summary>

```yaml
services:
  app:
    build: ./app
    container_name: lab04c-app
    ports:
      - "8090:8000"
    env_file:
      - ./app.env
    volumes:
      - ./config/settings.conf:/etc/app/settings.conf:ro
    command: ["--serve"]
    restart: unless-stopped

  debug-tools:
    image: python:3.12-alpine
    container_name: lab04c-debug
    profiles: ["debug"]
    ports:
      - "8090:8000"
    command: ["python3", "-m", "http.server", "8000"]
```

Затем пересоздай стек (и убери старый `lab04c-debug`, если он успел создаться):
```bash
docker compose down --remove-orphans
docker compose up -d --build
```

</details>
