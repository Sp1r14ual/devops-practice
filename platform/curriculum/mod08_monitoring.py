MODULE = {
    "id": "monitoring",
    "order": 8,
    "title": "Модуль 8. Мониторинг, PromQL и инциденты",
    "description": "Метрики vs Логи, Prometheus targets, PromQL (rate, histogram_quantile), алерты, Grafana provisioning и Postmortem.",
    "theory_overview": """
<h2>Три столпа наблюдаемости</h2>
<ul>
  <li><strong>Метрики (Prometheus + Grafana):</strong> числовые временные ряды (RPS, ошибки, latency p95, CPU/RAM).</li>
  <li><strong>Логи:</strong> детальные сообщения о сбоях и причинах ошибок.</li>
  <li><strong>Трейсы:</strong> путь запроса через цепочку микросервисов.</li>
</ul>
""",
    "lessons": [
        {
            "slug": "monitoring-prometheus-alerts",
            "title": "8.1 Prometheus targets, разбор 500-х и алерты",
            "lab_dir": "lab-08-monitoring",
            "start_cmd": "chmod +x traffic.sh verify.sh && docker compose up -d --build",
            "stop_cmd": "docker compose down",
            "verify_type": "host",
            "verify_cmd": "./verify.sh",
            "targets": ["host"],
            "theory_html": """
<h3>Pull-модель Prometheus и <code>rate()</code></h3>
<p>Prometheus регулярно забирает <code>/metrics</code> с target-сервисов. Для подсчёта скорости ошибок используют <code>rate(app_requests_total{code="500"}[1m])</code>.</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Какая функция PromQL используется для подсчёта скорости роста счётчика (Counter) в секунду?",
                    "options": ["sum()", "rate()", "up()"],
                    "answer": 1,
                    "explanation": "rate(metric[1m]) вычисляет среднюю скорость роста счётчика в секунду."
                }
            ]
        },
        {
            "slug": "monitoring-latency-histograms",
            "title": "8.2 Гистограммы Latency (p95), Grafana Provisioning",
            "lab_dir": "lab-08b-monitoring-latency",
            "start_cmd": "chmod +x traffic.sh verify.sh && docker compose up -d --build",
            "stop_cmd": "docker compose down",
            "verify_type": "host",
            "verify_cmd": "./verify.sh",
            "targets": ["host"],
            "theory_html": """
<h3>Гистограммы и перцентили (<code>p95</code>)</h3>
<p><code>histogram_quantile(0.95, sum(rate(http_request_duration_seconds_bucket[1m])) by (le))</code> — обязательно сохраняйте группировку <code>by (le)</code>.</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Какой лейбл обязательно нужно сохранить в sum(...) by (...), чтобы сработала функция histogram_quantile?",
                    "options": ["instance", "le", "job"],
                    "answer": 1,
                    "explanation": "Границы корзин гистограммы хранятся в лейбле le."
                }
            ]
        },
        {
            "slug": "monitoring-cascade-postmortem",
            "title": "8.3 Каскадный сбой (gateway -> orders -> redis) и Postmortem",
            "lab_dir": "lab-08c-monitoring-incident",
            "start_cmd": "chmod +x verify.sh && docker compose up -d --build",
            "stop_cmd": "docker compose down",
            "verify_type": "host",
            "verify_cmd": "./verify.sh",
            "targets": ["host"],
            "theory_html": """
<h3>Каскадные отказы и Blameless Postmortem</h3>
<p>Комбинация метрик (<code>orders_redis_connected == 0</code>) и логов (<code>docker compose logs orders</code>) помогает найти первопричину за минуты, а Postmortem фиксирует Root Cause и Action Items.</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Что должно быть главным итогом хорошего Postmortem после инцидента?",
                    "options": [
                        "Поиск сотрудника, допустившего опечатку",
                        "Root Cause и конкретные Action Items по предотвращению повторения сбоя",
                        "Отключение алертов на будущее"
                    ],
                    "answer": 1,
                    "explanation": "Blameless Postmortem фокусируется на системной первопричине и мерах защиты."
                }
            ]
        }
    ]
}

