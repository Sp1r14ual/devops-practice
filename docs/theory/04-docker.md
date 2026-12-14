# Раздел 4. Теория: Docker и Docker Compose

## 1. Слои образа, кэш и `.dockerignore`
Каждый `RUN`, `COPY`, `ADD` создаёт слой. Если изменить файл в слое, все последующие слои пересобираются заново.
- **Правильный порядок:** сначала `COPY requirements.txt .` и `RUN pip install ...`, и только потом `COPY . .`.
- **`.dockerignore`:** исключает `.env`, `.git`, дампы и временные файлы из контекста сборки.
- **Multi-stage build + `USER`:** сборка в `AS builder` -> копирование только артефактов (`COPY --from=builder`) в лёгкий `alpine`/`slim` + запуск под непривилегированным пользователем (`USER appuser`).

## 2. Диагностика падений (`Exited 1` vs `Exited 137`)
- `Exited (1)` — ошибка приложения (проверяется через `docker compose logs <service>`).
- `Exited (137)` — `SIGKILL` (чаще всего OOM Killer при превышении `mem_limit`; проверяется через `docker inspect <name> --format '{{.State.OOMKilled}}'`).

## 3. Тома, сети, Healthcheck и ловушки Compose
- **`bind mount` vs `named volume`:** `bind mount` привязан к пути на хосте; `named volume` управляется Docker и не теряется при пересоздании контейнеров. Если смонтировать несуществующий на хосте файл как bind mount, Docker создаст на его месте **директорию**.
- **Изоляция сетей:** `frontend` (в `public_net`) ходит в `api` (в `public_net` + `private_net`), а `api` — в БД (только в `private_net`).
- **`depends_on` + `service_healthy`:** гарантирует, что зависимый сервис стартует только после успешного `healthcheck`.
- **`ENTRYPOINT` vs `CMD`:** `command` в Compose передаёт аргументы в `ENTRYPOINT` (если он задан в `Dockerfile`), а не заменяет его.
