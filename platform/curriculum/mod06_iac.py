MODULE = {
    "id": "iac",
    "order": 6,
    "title": "Модуль 6. Infrastructure as Code (Ansible и Terraform)",
    "description": "Декларативное управление инфраструктурой: Ansible inventory, идемпотентность, Jinja2, handlers; Terraform state, drift, модули.",
    "theory_overview": """
<h2>Terraform vs Ansible</h2>
<ul>
  <li><strong>Terraform:</strong> создание и жизненный цикл инфраструктуры (сети, ВМ, БД, кластеры) через <code>terraform.tfstate</code>.</li>
  <li><strong>Ansible:</strong> настройка ОС, шаблонов и сервисов по SSH с гарантией идемпотентности (<code>changed=0</code> при повторе).</li>
</ul>
""",
    "lessons": [
        {
            "slug": "iac-ansible-basics",
            "title": "6.1 Ansible: Inventory, Playbook и идемпотентность",
            "lab_dir": "lab-06-iac/part1-ansible",
            "start_cmd": "chmod +x setup.sh && ./setup.sh && docker compose up -d --build",
            "stop_cmd": "docker compose down",
            "verify_type": "compose_exec",
            "exec_service": "control",
            "verify_cmd": "/opt/verify.sh",
            "targets": ["control", "web1", "web2", "host"],
            "theory_html": """
<h3>Inventory и декларативные модули</h3>
<p><code>inventory.ini</code> задаёт группы хостов и параметры SSH. Модули <code>apt</code>, <code>copy</code>, <code>service</code> проверяют текущее состояние перед изменением и обеспечивают идемпотентность (<code>changed=0</code> на втором прогоне).</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Что означает идемпотентность playbook-а в Ansible?",
                    "options": [
                        "Playbook выполняется параллельно на всех ядрах",
                        "Повторный запуск не меняет уже приведённую в нужное состояние систему (changed=0)",
                        "Playbook автоматически шифрует все пароли"
                    ],
                    "answer": 1,
                    "explanation": "Идемпотентность гарантирует отсутствие лишних изменений при повторном запуске."
                }
            ]
        },
        {
            "slug": "iac-ansible-templates-handlers",
            "title": "6.2 Ansible: group_vars, Jinja2-шаблоны, handlers и tags",
            "lab_dir": "lab-06b-ansible-templates",
            "start_cmd": "chmod +x setup.sh && ./setup.sh && docker compose up -d --build",
            "stop_cmd": "docker compose down",
            "verify_type": "compose_exec",
            "exec_service": "control",
            "verify_cmd": "/opt/verify.sh",
            "targets": ["control", "web1", "web2", "host"],
            "theory_html": """
<h3><code>group_vars</code>, <code>template</code>, <code>handlers</code> и <code>tags</code></h3>
<p><code>group_vars/web.yml</code> задаёт переменные для группы <code>[web]</code>. Модуль <code>template</code> рендерит <code>.j2</code> и вызывает <code>notify: Reload nginx</code> только при изменении файла. Теги (<code>--tags config</code>) позволяют прогонять только нужную часть плейбука.</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Когда выполнится handler, указанный в notify у задачи template?",
                    "options": [
                        "При каждом запуске playbook",
                        "Только если задача template внесла изменения на хосте (status: changed)",
                        "Только при ошибке задачи"
                    ],
                    "answer": 1,
                    "explanation": "Handlers реагируют только на уведомление от задач со статусом changed."
                }
            ]
        },
        {
            "slug": "iac-terraform-state-drift",
            "title": "6.3 Terraform: validate, plan, apply, state и drift detection",
            "lab_dir": "lab-06-iac/part2-terraform",
            "start_cmd": "chmod +x tf.sh verify.sh && ./tf.sh init",
            "stop_cmd": "rm -rf generated terraform.tfstate* .terraform*",
            "verify_type": "host",
            "verify_cmd": "./verify.sh",
            "targets": ["host"],
            "theory_html": """
<h3>Цикл Terraform, <code>state</code> и drift detection</h3>
<p><code>init</code> -> <code>validate</code> -> <code>plan</code> -> <code>apply</code>. В команде <code>terraform.tfstate</code> хранят в удалённом backend (S3 + lock), чтобы избежать рассинхронизации. При ручных правках вне Terraform <code>plan</code> обнаружит <em>drift</em> и вернёт инфраструктуру в описанное в коде состояние.</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Зачем команде хранить terraform.tfstate в удалённом backend (например, S3) с блокировками?",
                    "options": [
                        "Чтобы ускорить скачивание провайдеров",
                        "Чтобы у всей команды был единый источник истины и защита от одновременного параллельного apply",
                        "Чтобы Ansible мог читать SSH-ключи из tfstate"
                    ],
                    "answer": 1,
                    "explanation": "Remote backend обеспечивает общий state и state locking."
                }
            ]
        },
        {
            "slug": "iac-terraform-modules-foreach",
            "title": "6.4 Terraform: validation, locals, for_each и локальные модули",
            "lab_dir": "lab-06c-terraform-modules",
            "start_cmd": "chmod +x tf.sh verify.sh && ./tf.sh init",
            "stop_cmd": "rm -rf generated terraform.tfstate* .terraform*",
            "verify_type": "host",
            "verify_cmd": "./verify.sh",
            "targets": ["host"],
            "theory_html": """
<h3>Модули, <code>for_each</code>, <code>locals</code> и <code>validation</code></h3>
<p>Локальные модули убирают копипасту (после подключения нового модуля требуется <code>terraform init</code>). Цикл <code>for_each</code> привязывает ресурсы к ключам карты (<code>module.services["auth"]</code>), а не к числовым индексам, как <code>count</code>.</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Почему для списка именованных сервисов for_each лучше, чем count?",
                    "options": [
                        "count не работает в Terraform 1.9",
                        "for_each привязывает ресурсы к ключам, а не к числовым индексам, которые сдвигаются при удалении",
                        "for_each не создаёт terraform.tfstate"
                    ],
                    "answer": 1,
                    "explanation": "При использовании count удаление элемента из середины сдвигает индексы и вызывает пересоздание ресурсов."
                }
            ]
        }
    ]
}

