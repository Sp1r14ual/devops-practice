MODULE = {
    "id": "cicd",
    "order": 5,
    "title": "Модуль 5. CI/CD и стратегии деплоя",
    "description": "Fail-fast пайплайны, юнит-тесты, smoke-тесты, секреты, GitHub Actions, матрица сборок и Blue-Green деплой.",
    "theory_overview": """
<h2>Надёжная доставка кода (CI/CD)</h2>
<p>Задача CI/CD — не пускать сломанный код на прод, не светить секреты и обеспечивать быструю воспроизводимую выкатку с откатом.</p>
<div class="callout callout-info">
  <strong>Стадии пайплайна:</strong> Lint &amp; Secret Scan → Test → Build &amp; Tag → Deploy &amp; Smoke-test.
</div>
""",
    "lessons": [
        {
            "slug": "cicd-failfast-smoketest-gha",
            "title": "5.1 Fail-fast (set -euo pipefail), Smoke-test и GitHub Actions",
            "lab_dir": "lab-05-cicd",
            "start_cmd": "chmod +x ci-runner.sh verify.sh && ./ci-runner.sh || true",
            "stop_cmd": "docker rm -f lab05-prod >/dev/null 2>&1 || true",
            "verify_type": "host",
            "verify_cmd": "./verify.sh",
            "targets": ["host"],
            "theory_html": """
<h3>Почему нужен <code>set -euo pipefail</code></h3>
<p>Без <code>set -euo pipefail</code> bash-скрипт проигнорирует падение тестов и выкатит сломанный образ. В GitHub Actions deploy job защищают через <code>needs: test</code>, условие <code>github.ref == 'refs/heads/main'</code> и <code>${{ secrets.DEPLOY_TOKEN }}</code>.</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Для чего в начале CI-скрипта пишут set -euo pipefail?",
                    "options": [
                        "Чтобы ускорить сборку Docker-слоёв",
                        "Чтобы скрипт немедленно падал при ошибке команды, пустой переменной или сбое внутри pipe",
                        "Чтобы автоматически пушить образ в Docker Hub"
                    ],
                    "answer": 1,
                    "explanation": "Без set -euo pipefail bash-скрипт проигнорирует падение тестов и продолжит деплой."
                }
            ]
        },
        {
            "slug": "cicd-secrets-versioning-matrix",
            "title": "5.2 Секреты в CI, версионирование, matrix и артефакты",
            "lab_dir": "lab-05b-cicd-stages",
            "start_cmd": "chmod +x pipeline.sh verify.sh",
            "stop_cmd": "docker rm -f lab05b-prod >/dev/null 2>&1 || true",
            "verify_type": "host",
            "verify_cmd": "./verify.sh",
            "targets": ["host"],
            "theory_html": """
<h3>Секреты, теги, <code>strategy.matrix</code> и артефакты</h3>
<p>Секреты передаются через переменные окружения / secret store (а не в коде). Релизные workflow запускаются по тегам <code>v*</code>, прогоняют тесты на <code>strategy.matrix</code> и сохраняют артефакты через <code>actions/upload-artifact@v4</code>.</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Зачем в GitHub Actions используют strategy.matrix?",
                    "options": [
                        "Для шифрования секретов",
                        "Для параллельного запуска job на разных версиях языка, ОС или конфигурациях",
                        "Для остановки Docker-контейнеров"
                    ],
                    "answer": 1,
                    "explanation": "strategy.matrix автоматически порождает матрицу параллельных задач по указанным параметрам."
                }
            ]
        },
        {
            "slug": "cicd-bluegreen-deploy",
            "title": "5.3 Zero-downtime Blue-Green деплой и мгновенный откат",
            "lab_dir": "lab-05c-cicd-bluegreen",
            "start_cmd": "chmod +x setup.sh deploy.sh rollback.sh verify.sh && ./setup.sh",
            "stop_cmd": "docker rm -f lab05c-router lab05c-blue lab05c-green >/dev/null 2>&1 || true",
            "verify_type": "host",
            "verify_cmd": "./verify.sh",
            "targets": ["host"],
            "theory_html": """
<h3>Blue-Green и защита продакшен-деплоя</h3>
<p>Новая версия поднимается в неактивном слоте, проходит healthcheck, затем роутер переключает трафик без простоя (<code>nginx -s reload</code>). Откат — переключение обратно на предыдущий слот. В GitHub Actions также задают <code>concurrency</code>, <code>permissions</code> и <code>timeout-minutes</code>.</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "В чём главное преимущество Blue-Green деплоя перед перезапуском единственного контейнера на месте?",
                    "options": [
                        "Не требует балансировщика",
                        "Нулевой простой при обновлении и мгновенный откат переключением роутера на предыдущий слот",
                        "Потребляет в 2 раза меньше памяти"
                    ],
                    "answer": 1,
                    "explanation": "Пока проверяется новый слот, старый продолжает обслуживать пользователей без простоя."
                }
            ]
        }
    ]
}

