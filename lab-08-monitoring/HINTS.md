# Подсказки для Lab 08

<details>
<summary>Задача 1: prometheus/prometheus.yml</summary>

Замени `- targets: ["localhost:9999"]` на:
```yaml
      - targets: ["app:8000"]
```
И перезагрузи Prometheus: `curl -X POST http://localhost:9090/-/reload`.

</details>

<details>
<summary>Задача 2: инцидент с 500-ми ошибками</summary>

В `docker-compose.yml` у сервиса `app` стоит `CHAOS_MODE=true`. Поменяй на `CHAOS_MODE=false` и выполни `docker compose up -d`.

</details>

<details>
<summary>Задача 3: prometheus/alerts.yml</summary>

```yaml
groups:
  - name: app_alerts
    rules:
      - alert: HighErrorRate
        expr: rate(app_requests_total{code="500"}[1m]) > 0.1
        for: 10s
        labels:
          severity: critical
        annotations:
          summary: "High 5xx error rate on lab08-app"
```
После сохранения: `curl -X POST http://localhost:9090/-/reload`.

</details>
