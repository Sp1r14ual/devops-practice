# Подсказки для Lab 08b

<details>
<summary>Задача 1: prometheus.yml</summary>

Замени `metrics_path: /telemetry` на `metrics_path: /metrics`, затем:
```bash
curl -X POST http://localhost:9091/-/reload
```

</details>

<details>
<summary>Задача 2: SLOW_DB=false</summary>

В `docker-compose.yml` поменяй `SLOW_DB=true` на `SLOW_DB=false` и выполни `docker compose up -d`.

</details>

<details>
<summary>Задача 3: alerts.yml</summary>

```yaml
groups:
  - name: latency_alerts
    rules:
      - alert: HighP95Latency
        expr: histogram_quantile(0.95, sum(rate(http_request_duration_seconds_bucket[1m])) by (le)) > 0.5
        for: 10s
        labels:
          severity: warning
        annotations:
          summary: "High p95 latency on lab08b-app"
```
Затем `curl -X POST http://localhost:9091/-/reload`.

</details>

<details>
<summary>Задача 4: latency.json</summary>

В `grafana/provisioning/dashboards/latency.json` замени `wrong_metric_bucket` на `http_request_duration_seconds_bucket` и выполни `docker compose restart grafana`.

</details>
