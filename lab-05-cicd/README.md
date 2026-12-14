# Lab 05: CI/CD пайплайн (тесты, fail-fast, smoke-test и GitHub Actions)

В этой лабе мы соберём и починим реальный локальный CI/CD-раннер (`ci-runner.sh`) и допишем workflow для GitHub Actions (`.github/workflows/ci.yml`).

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-05-cicd
chmod +x ci-runner.sh verify.sh
./ci-runner.sh
```

Обрати внимание: сейчас `./ci-runner.sh` **проходит до самого конца и выкатывает сломанный код**, несмотря на то что юнит-тесты падают! Это классическая ошибка плохо настроенного CI/CD.

Проверить выполнение всех заданий:

```bash
./verify.sh
```

---

## Задания

### Задача 1. Починить баг в приложении (чтобы прошли тесты)
Запусти тесты отдельно:
```bash
python3 -m unittest discover -s app -p "test_*.py"
```
Найди ошибку в `app/main.py` (функция `add`) и добейся прохождения тестов.

---

### Задача 2. Сделать `ci-runner.sh` надёжным (fail-fast + smoke-test)
Отредактируй `ci-runner.sh`:
1. Добавь в начало `set -euo pipefail`, чтобы пайплайн **немедленно останавливался** при падении линтера или тестов и не выкатывал сломанный код на прод.
2. После запуска контейнера `lab05-prod` добавь smoke-test: подожди 1–2 секунды и проверь `curl -fsS http://localhost:8084/health` (если эндпоинт не ответил `200`, скрипт должен падать с ошибкой!).
3. Запусти `./ci-runner.sh` и проверь `curl "http://localhost:8084/sum?a=2&b=3"`.

---

### Задача 3. Дописать GitHub Actions workflow
Открой `.github/workflows/ci.yml` и настрой job `deploy` так, чтобы:
1. Он запускался только после успешного выполнения `test` (`needs: test`).
2. Он выполнялся только при `push` в ветку `main` (чтобы `pull_request` только тестировался, но не деплоился).
3. В шаг `Deploy step` передавалась переменная окружения `DEPLOY_TOKEN` из `${{ secrets.DEPLOY_TOKEN }}`.
