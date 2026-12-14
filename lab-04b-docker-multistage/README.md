# Lab 04b: Docker — Multi-stage build, non-root и `HEALTHCHECK`

Вторая лаба по Docker: делаем компактный и безопасный образ через multi-stage сборку с непривилегированным пользователем, настраиваем `healthcheck` в Compose и чиним права на bind mount.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-04b-docker-multistage
chmod +x setup.sh verify.sh
./setup.sh
docker compose up -d
```

Проверка прогресса:
```bash
./verify.sh
```

---

## Задания

### Задача 1. Multi-stage `Dockerfile` и `USER`
Открой `task1-multistage/Dockerfile`. Сейчас он собирается в один этап на тяжёлом `python:3.12` (~1 ГБ), тащит временный файл `/tmp/build_junk.bin` и работает от `root`.
1. Сделай первый этап `FROM python:3.12 AS builder`, где создаются `/build/app.py` и `/build/version.txt`.
2. Сделай финальный этап `FROM python:3.12-alpine` (или `python:3.12-slim`).
3. Скопируй **только** `/build/app.py` и `/build/version.txt` в `/app/` с помощью `COPY --from=builder`.
4. Создай пользователя `appuser` (в Alpine: `adduser -D appuser`) и переключись на него (`USER appuser`).
5. Собери образ:
   ```bash
   docker build -t lab04b-secure:v1 ./task1-multistage
   ```

---

### Задача 2. `healthcheck` и `condition: service_healthy`
Посмотри `docker compose ps -a` и `docker compose logs worker`.  
Сервис `api` прогревается 4 секунды перед запуском HTTP-сервера, а `worker` стартует мгновенно, не дожидается готовности `api` и падает (`Exited 1`).
1. Добавь в `docker-compose.yml` блок `healthcheck` для сервиса `api` (проверка `http://localhost:8000/health`).
2. Измени `depends_on` у `worker` на ожидание `condition: service_healthy`.

---

### Задача 3. Read-only bind mount
При запуске `api` пытается записать `/app/data/boot.ok`, но в `docker-compose.yml` том `./data:/app/data:ro` смонтирован только для чтения (`:ro`).  
Убери `:ro`, пересоздай контейнеры (`docker compose down && docker compose up -d`) и дождись статуса `healthy`.
