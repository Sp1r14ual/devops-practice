# Lab 05c: CI/CD — Zero-downtime Blue-Green деплой и откат

Третья лаба по CI/CD: реализуем настоящую стратегию **Blue-Green** локально с помощью Nginx-роутера и двух слотов контейнеров (`lab05c-blue` и `lab05c-green`).

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-05c-cicd-bluegreen
chmod +x setup.sh deploy.sh rollback.sh verify.sh
./setup.sh
curl http://localhost:8092/
```

Проверка прогресса:
```bash
./verify.sh
```

---

## Задания

### Задача 1. Реализовать `deploy.sh` и выкатить `v2`
После `./setup.sh` работает только слот `blue` с версией `v1`.  
Допиши скрипт `deploy.sh`:
1. Определи текущий слот из `nginx/upstream.conf` (`blue` или `green`) и выбери противоположный (`NEXT_SLOT`).
2. Пересоздай контейнер `lab05c-${NEXT_SLOT}` в сети `lab05c-net` из образа `lab05c-app:latest` с переменными `-e APP_VERSION="$VERSION" -e SLOT="$NEXT_SLOT"`.
3. Дождись, пока внутри `lab05c-${NEXT_SLOT}` пройдёт healthcheck на `http://localhost:8000/health`.
4. Обнови `nginx/upstream.conf` (укажи `server lab05c-${NEXT_SLOT}:8000;`) и перезагрузи Nginx без рестарта контейнера:
   ```bash
   docker exec lab05c-router nginx -s reload
   ```
5. Запусти `./deploy.sh v2` и проверь `curl http://localhost:8092/`.

---

### Задача 2. Реализовать `rollback.sh`
Допиши `rollback.sh`, чтобы при сбое после релиза можно было мгновенно переключить трафик обратно:
1. Определи активный слот в `nginx/upstream.conf` и выбери противоположный (`PREV_SLOT`).
2. Убедись, что контейнер `lab05c-${PREV_SLOT}` запущен (`docker start "lab05c-${PREV_SLOT}"`).
3. Перепиши `nginx/upstream.conf` на `lab05c-${PREV_SLOT}:8000` и выполни `docker exec lab05c-router nginx -s reload`.

---

### Задача 3. Усилить `.github/workflows/deploy.yml`
Добавь в workflow защитные настройки для продакшен-деплоя:
1. `concurrency:` (чтобы не запускались два деплоя одновременно, с `cancel-in-progress: false`).
2. `permissions:` (принцип минимальных прав: `contents: read`).
3. `timeout-minutes: 10` у job `deploy` (чтобы зависший шаг не висел часами).
