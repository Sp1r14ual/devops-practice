# Lab 08: Мониторинг (Prometheus + Grafana) и разбор инцидента

В этой лабе мы поднимаем связку **Приложение (`/metrics`) + Prometheus + Grafana** и разбираем реальный учебный инцидент с 500-ми ошибками.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-08-monitoring
chmod +x traffic.sh verify.sh
docker compose up -d --build
```

Веб-интерфейсы после запуска:
- Приложение: `http://localhost:8086` (и метрики `http://localhost:8086/metrics`)
- Prometheus: `http://localhost:9090`
- Grafana: `http://localhost:3000` (логин `admin`, пароль `admin`, источник Prometheus уже подключён)

Проверить выполнение всех заданий:
```bash
./verify.sh
```

---

## Задания

### Задача 1. Починить сбор метрик в Prometheus
Открой `http://localhost:9090/targets` — target `lab08-app` сейчас в состоянии `DOWN`.  
Поправь `prometheus/prometheus.yml`, чтобы Prometheus ходил на правильное имя сервиса и порт в Docker-сети, и перезапусти/перезагрузи Prometheus:
```bash
curl -X POST http://localhost:9090/-/reload
# или: docker compose restart prometheus
```

### Задача 2. Расследовать и устранить инцидент с `500` ошибками
Запусти генератор трафика:
```bash
./traffic.sh
```
Ты увидишь, что сервис отвечает `HTTP 500`.
1. Посмотри логи приложения: `docker compose logs app --tail=20`.
2. Посмотри метрики в Prometheus (`http://localhost:9090`) запросом `app_requests_total` или построй график в Grafana (`Explore -> Prometheus -> rate(app_requests_total[1m])`).
3. Найди в `docker-compose.yml` причину сбоя, исправь её, примени (`docker compose up -d`) и снова прогони `./traffic.sh` — должны пойти `200 OK`.

### Задача 3. Настроить алерт на 5xx ошибки
Открой `prometheus/alerts.yml`, раскомментируй правило `HighErrorRate` и напиши в `expr` PromQL-условие, которое срабатывает, когда скорость `500`-х ошибок (`code="500"`) больше `0.1` запроса в секунду за последнюю минуту (`1m`).  
Перезагрузи конфигурацию Prometheus (`curl -X POST http://localhost:9090/-/reload`) и убедись, что правило появилось на вкладке `http://localhost:9090/alerts`.
