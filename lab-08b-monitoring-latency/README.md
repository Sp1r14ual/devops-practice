# Lab 08b: Мониторинг — Latency (Histogram, `p95`, Dashboard provisioning)

Вторая лаба по мониторингу: работаем с гистограммами задержек (`histogram_quantile`), ищем и устраняем деградацию скорости ответа на `/checkout`, настраиваем p95-алерт и чиним автоподгружаемый дашборд Grafana.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-08b-monitoring-latency
chmod +x traffic.sh verify.sh
docker compose up -d --build
```

Веб-интерфейсы:
- Приложение: `http://localhost:8097/checkout` и `http://localhost:8097/metrics`
- Prometheus: `http://localhost:9091`
- Grafana: `http://localhost:3001` (`admin` / `admin`)

Проверка прогресса:
```bash
./verify.sh
```

---

## Задания

### Задача 1. Починить `metrics_path` в Prometheus
Открой `http://localhost:9091/targets`: target `lab08b-app` в состоянии `DOWN` (`404`), потому что в `prometheus/prometheus.yml` указан путь `/telemetry`.  
Исправь `metrics_path` на `/metrics` и перезагрузи Prometheus:
```bash
curl -X POST http://localhost:9091/-/reload
```

---

### Задача 2. Найти и устранить деградацию latency
Запусти `./traffic.sh` — запросы на `/checkout` выполняются около `0.8s`!
1. Посмотри логи: `docker compose logs app --tail=20`.
2. Найди причину замедления в `docker-compose.yml` (`SLOW_DB=true`), исправь на `SLOW_DB=false` и примени: `docker compose up -d`.
3. Снова прогони `./traffic.sh` — время должно упасть до ~`0.02s`.

---

### Задача 3. Алерт на 95-й перцентиль (`HighP95Latency`)
В `prometheus/alerts.yml` раскомментируй правило `HighP95Latency` и задай `expr`:
```promql
histogram_quantile(0.95, sum(rate(http_request_duration_seconds_bucket[1m])) by (le)) > 0.5
```
Перезагрузи Prometheus (`curl -X POST http://localhost:9091/-/reload`) и проверь `http://localhost:9091/alerts`.

---

### Задача 4. Починить provisioned Grafana-дашборд
Открой Grafana (`http://localhost:3001`) -> Dashboards -> `Lab 08b: Service Latency (p95)`. Панель пустая!  
В `grafana/provisioning/dashboards/latency.json` вместо `http_request_duration_seconds_bucket` указан `wrong_metric_bucket`.  
Исправь имя метрики в файле JSON и перезапусти Grafana:
```bash
docker compose restart grafana
```
