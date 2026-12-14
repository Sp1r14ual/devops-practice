# Lab 04: Docker & Docker Compose Troubleshooting

Здесь ты на практике отработаешь всё из Блока 4: кэш слоёв и `.dockerignore`, диагностику `Exited (1)` и `Exited (137)` (OOM), `named volumes` и сетевую изоляцию в Compose.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-04-docker
chmod +x setup.sh verify.sh
./setup.sh
docker compose up -d
```

Посмотреть состояние контейнеров:

```bash
docker compose ps -a
```

Проверить выполнение всех заданий:

```bash
./verify.sh
```

---

## Задания

### Задача 1. Оптимизация `Dockerfile` и `.dockerignore`
В папке `task1-dockerfile/` лежат `Dockerfile`, `app.py`, `requirements.txt`, а `./setup.sh` создал большой файл `big_dump.bin` (10 МБ) и файл секретов `.env`.

Сейчас:
- образ собирается на тяжелом `python:3.12` (~1 ГБ),
- `COPY . .` стоит до `pip install`, из-за чего при каждом изменении `app.py` зависимости качаются заново,
- в образ попадают `big_dump.bin` и `.env`.

**Что нужно сделать:**
1. Заменить базовый образ на `python:3.12-slim` (или `alpine`).
2. Сначала скопировать `requirements.txt` и установить зависимости (`pip install --no-cache-dir -r requirements.txt`), и только потом `COPY . .`.
3. Создать `task1-dockerfile/.dockerignore`, исключив `big_dump.bin` и `.env`.
4. Собрать образ с тегом `lab04-app:optimized`:
   ```bash
   docker build -t lab04-app:optimized ./task1-dockerfile
   ```

---

### Задача 2. Диагностика упавших контейнеров (`Exited 1` и `Exited 137`)
После `docker compose up -d` два контейнера сразу падают (`docker compose ps -a`):

- **`lab04-worker-crash`** завершается с кодом `1`. Загляни в логи (`docker compose logs worker-crash`) и добавь недостающую переменную в `docker-compose.yml`.
- **`lab04-mem-hog`** завершается с кодом `137`. Проверь причину через `docker inspect lab04-mem-hog --format '{{.State.OOMKilled}} {{.State.ExitCode}}'` и увеличь `mem_limit` до `128m` в `docker-compose.yml`.

Примени изменения: `docker compose up -d`.

---

### Задача 3. `Named volume` и сетевая изоляция
1. **Хранение данных (`store`):** подключи к сервису `store` именованный том `redis_data:/data` и опиши `volumes: redis_data:` внизу `docker-compose.yml`.
2. **Сети (`frontend` → `api` → `store`):** сейчас `http://localhost:8083/api/` возвращает `502`, потому что `frontend` сидит в `public_net`, а `api` — только в `private_net`.
   - Подключи `api` к **обеим** сетям (`public_net` и `private_net`).
   - `frontend` должен остаться **только** в `public_net` (без прямого доступа к базе `store` в `private_net`!).

После правок перезапусти стек: `docker compose up -d` и проверь `curl http://localhost:8083/api/`.
