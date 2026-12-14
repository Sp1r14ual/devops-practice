# Lab 08c: Мониторинг — разбор каскадного сбоя (`gateway -> orders -> redis`) и Postmortem

Третья лаба по мониторингу: расследуем каскадный отказ микросервисной цепочки по связке метрик и логов, добавляем алерт на падение инстансов и оформляем постмортем.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-08c-monitoring-incident
chmod +x verify.sh
docker compose up -d --build
```

Веб-интерфейсы:
- Gateway: `http://localhost:8098/order` (сейчас отвечает `502`!)
- Prometheus: `http://localhost:9092`
- Grafana: `http://localhost:3002` (`admin` / `admin`)

Проверка прогресса:
```bash
./verify.sh
```

---

## Задания

### Задача 1. Починить сбор метрик с `orders`
Открой `http://localhost:9092/targets`: target `orders` в состоянии `DOWN`, потому что в `prometheus/prometheus.yml` указан неверный порт `9000` (сервис слушает `8001`).  
Исправь порт и перезагрузи Prometheus:
```bash
curl -X POST http://localhost:9092/-/reload
```

---

### Задача 2. Расследовать каскадный сбой `HTTP 502`
Запрос `curl -i http://localhost:8098/order` возвращает `502 Bad Gateway`.
1. Проверь логи `gateway` и `orders`:
   ```bash
   docker compose logs gateway --tail=20
   docker compose logs orders --tail=20
   ```
2. Посмотри метрику `orders_redis_connected` в Prometheus (`http://localhost:9092`).
3. Найди ошибку в `docker-compose.yml` (`REDIS_HOST=redis-wrong`), исправь на `redis`, примени `docker compose up -d` и проверь `curl http://localhost:8098/order`.

---

### Задача 3. Добавить алерт `InstanceDown`
Открой `prometheus/alerts.yml`, раскомментируй правило `InstanceDown` (`expr: up == 0`) и перезагрузи конфигурацию Prometheus (`curl -X POST http://localhost:9092/-/reload`).

---

### Задача 4. Оформить `POSTMORTEM.md`
Открой `POSTMORTEM.md`, удали заглушки `TODO` и кратко опиши Root Cause (ошибка конфигурации `REDIS_HOST`), Impact, Resolution и Action Items.
