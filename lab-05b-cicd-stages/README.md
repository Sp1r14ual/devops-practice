# Lab 05b: CI/CD — секреты, версионирование образов, матрица и артефакты

Вторая лаба по CI/CD: убираем захардкоженные секреты из кода, собираем Docker-образы с версией из `VERSION`, добавляем smoke-test с защитой от брака и настраиваем релизный workflow в GitHub Actions.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-05b-cicd-stages
chmod +x pipeline.sh verify.sh
./pipeline.sh
```

Проверка прогресса:
```bash
./verify.sh
```

---

## Задания

### Задача 1. Убрать секрет из кода в `.env.ci`
В `app/main.py` захардкожен `API_TOKEN = "hardcoded-prod-secret-999"`.
1. Удали хардкод из `app/main.py` и бери `API_TOKEN` из `os.environ.get("API_TOKEN", "")`.
2. Задай значение `API_TOKEN=my-local-ci-token` в файле `.env.ci` (он уже добавлен в `.gitignore`, чтобы не утекать в Git).

---

### Задача 2. Усилить `pipeline.sh`
Отредактируй `pipeline.sh`:
1. Добавь `set -euo pipefail` в начало скрипта.
2. В стадии `[1/4] Lint...` добавь проверку, что в `app/main.py` не осталось строки `hardcoded-prod-secret` (например: `if grep -q "hardcoded-prod-secret" app/main.py; then exit 1; fi`).
3. При запуске контейнера `lab05b-prod` передай `--env-file .env.ci`.
4. Добавь smoke-test после старта контейнера: подожди 1–2 секунды и выполни `curl -fsS http://localhost:8091/health` (если запрос упал — останови контейнер и заверши скрипт с ошибкой).
5. Запусти `./pipeline.sh`.

---

### Задача 3. Дописать `.github/workflows/release.yml`
1. Исправь фильтр тегов на `'v*'`.
2. В job `test` добавь `strategy.matrix` для `python-version: ["3.11", "3.12"]` и используй `${{ matrix.python-version }}`.
3. В job `package` добавь `needs: test` и шаг загрузки файла `VERSION` через `actions/upload-artifact@v4`.
