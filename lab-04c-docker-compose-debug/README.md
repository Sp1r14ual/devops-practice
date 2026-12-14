# Lab 04c: Docker Compose — `env_file`, `ENTRYPOINT`, ловушка bind mount и `profiles`

Третья лаба по Docker: здесь собраны 4 коварные ошибки `docker-compose.yml`, с которыми часто сталкиваются при деплое.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-04c-docker-compose-debug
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

### Задача 1. Ошибка `env_file`
В `docker-compose.yml` сервис `app` загружает `./wrong.env` (при этом нужный `APP_SECRET` лежит в `./app.env`).  
Замени путь в `env_file` на `./app.env`.

---

### Задача 2. Ловушка bind mount: директория вместо файла
Когда в `volumes:` монтируют отдельный файл (`./config/settings.conf:/etc/app/settings.conf`), которого нет на хосте, Docker автоматически создаёт на его месте **пустую директорию**!  
1. Удали директорию `config/settings.conf` (`rm -rf config/settings.conf`).
2. Создай обычный файл `config/settings.conf` с содержимым `MODE=prod`.

---

### Задача 3. Конфликт `ENTRYPOINT` и `command`
Открой `app/Dockerfile`: там задан `ENTRYPOINT ["python3", "/app/cli.py"]`.  
А в `docker-compose.yml` написано `command: ["python3", "/app/cli.py", "--serve"]`, из-за чего внутрь `cli.py` передаются лишние аргументы `['python3', '/app/cli.py', '--serve']`!  
Исправь `command` в `docker-compose.yml`, передав только `["--serve"]`.

---

### Задача 4. Конфликт портов и `profiles`
Сервис `debug-tools` тоже пытается занять порт `8090` на хосте. Он нужен только изредка для ручной отладки.  
Добавь сервису `debug-tools` параметр `profiles: ["debug"]`, чтобы при обычном `docker compose up -d --remove-orphans` запускался только `app`, а `debug-tools` стартовал только с флагом `--profile debug`.
