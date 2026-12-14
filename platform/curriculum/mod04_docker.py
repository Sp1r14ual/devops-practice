MODULE = {
    "id": "docker",
    "order": 4,
    "title": "Модуль 4. Docker и Docker Compose",
    "description": "Кэш слоёв, multi-stage сборка, non-root, коды выхода 1/137 (OOM), volumes, сети, healthcheck и профили.",
    "theory_overview": """
<h2>Контейнеризация без мифов и лишних мегабайт</h2>
<p>Контейнер — это изолированный процесс на ядре Linux (namespaces + cgroups). Лимиты памяти, порядок слоёв образа, права пользователя и сети определяют стабильность сервиса.</p>
<div class="callout callout-info">
  <strong>Главные правила:</strong>
  <ul>
    <li>Сначала копируйте файлы зависимостей и ставьте пакеты, затем <code>COPY . .</code>.</li>
    <li>Используйте <code>.dockerignore</code>, multi-stage сборки и непривилегированного пользователя (<code>USER appuser</code>).</li>
    <li><code>Exited (1)</code> — ошибка приложения (смотрите <code>logs</code>); <code>Exited (137)</code> — <code>SIGKILL</code> / часто OOM (смотрите <code>docker inspect ...OOMKilled</code>).</li>
  </ul>
</div>
""",
    "lessons": [
        {
            "slug": "docker-layers-oom-volumes-nets",
            "title": "4.1 Кэш слоёв, Exited 1/137, Named Volumes и Сети",
            "lab_dir": "lab-04-docker",
            "start_cmd": "./setup.sh && docker compose up -d",
            "stop_cmd": "docker compose down",
            "verify_type": "host",
            "verify_cmd": "./verify.sh",
            "targets": ["host"],
            "theory_html": """
<h3><code>bind mount</code> vs <code>named volume</code> и сегментация сетей</h3>
<ul>
  <li><strong><code>named volume</code></strong> управляется Docker и не зависит от путей хоста.</li>
  <li><strong>Сети Compose:</strong> <code>api</code> подключается к <code>public_net</code> и <code>private_net</code>, а <code>frontend</code> остаётся только в <code>public_net</code> без прямого доступа к базе.</li>
</ul>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Контейнер упал с кодом Exited (137), а docker inspect показывает OOMKilled=true. Что произошло?",
                    "options": [
                        "В Dockerfile не найден файл requirements.txt",
                        "Контейнер превысил лимит памяти и был убит ядром (Out Of Memory)",
                        "В docker-compose.yml указана неверная сеть"
                    ],
                    "answer": 1,
                    "explanation": "Код 137 (128 + SIGKILL) при OOMKilled=true означает превышение лимита RAM."
                }
            ]
        },
        {
            "slug": "docker-multistage-healthcheck",
            "title": "4.2 Multi-stage, non-root USER, HEALTHCHECK и :ro mount",
            "lab_dir": "lab-04b-docker-multistage",
            "start_cmd": "./setup.sh && docker compose up -d",
            "stop_cmd": "docker compose down",
            "verify_type": "host",
            "verify_cmd": "./verify.sh",
            "targets": ["host"],
            "theory_html": """
<h3>Multi-stage сборка и <code>condition: service_healthy</code></h3>
<p>Первый этап (<code>AS builder</code>) собирает артефакты, финальный этап на <code>alpine</code>/<code>slim</code> забирает их через <code>COPY --from=builder</code> и переключается на <code>USER appuser</code>. Для надёжного порядка старта в Compose используют <code>healthcheck</code> и <code>depends_on: api: condition: service_healthy</code>.</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Как заставить сервис worker в Compose стартовать только после прохождения healthcheck у сервиса api?",
                    "options": [
                        "Добавить restart: always для worker",
                        "Настроить healthcheck у api и указать depends_on: api: condition: service_healthy",
                        "Смонтировать том с флагом :ro"
                    ],
                    "answer": 1,
                    "explanation": "condition: service_healthy заставляет Compose дожидаться статуса healthy у зависимости."
                }
            ]
        },
        {
            "slug": "docker-compose-traps",
            "title": "4.3 Ловушки Compose: env_file, ENTRYPOINT, mount-директория, profiles",
            "lab_dir": "lab-04c-docker-compose-debug",
            "start_cmd": "./setup.sh && docker compose up -d",
            "stop_cmd": "docker compose down --remove-orphans",
            "verify_type": "host",
            "verify_cmd": "./verify.sh",
            "targets": ["host"],
            "theory_html": """
<h3>Четыре классические ошибки <code>docker-compose.yml</code></h3>
<ul>
  <li><strong>Директория вместо файла:</strong> если монтируемый файл отсутствует на хосте, Docker создаст на его месте пустую папку.</li>
  <li><strong><code>ENTRYPOINT</code> + <code>command</code>:</strong> <code>command</code> передаёт аргументы в <code>ENTRYPOINT</code>, а не заменяет его.</li>
  <li><strong><code>env_file</code></strong> и <strong><code>profiles</code></strong> (изоляция debug-сервисов).</li>
</ul>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Что произойдёт, если в volumes смонтировать несуществующий файл с хоста ./app.conf:/etc/app.conf?",
                    "options": [
                        "Docker автоматически создаст пустой файл app.conf",
                        "Docker создаст на хосте пустую директорию app.conf",
                        "Контейнер скопирует файл из образа на хост"
                    ],
                    "answer": 1,
                    "explanation": "Если путь на хосте отсутствует, Docker по умолчанию создаёт на его месте директорию."
                }
            ]
        }
    ]
}

