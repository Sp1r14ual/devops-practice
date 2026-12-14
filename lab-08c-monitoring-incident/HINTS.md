# Подсказки для Lab 08c

<details>
<summary>Задача 1: prometheus.yml</summary>

Замени `orders:9000` на `orders:8001` и выполни:
```bash
curl -X POST http://localhost:9092/-/reload
```

</details>

<details>
<summary>Задача 2: REDIS_HOST в docker-compose.yml</summary>

Поменяй `REDIS_HOST=redis-wrong` на `REDIS_HOST=redis`, затем:
```bash
docker compose up -d
curl http://localhost:8098/order
```

</details>

<details>
<summary>Задача 3: alerts.yml</summary>

Раскомментируй правило `InstanceDown` в `prometheus/alerts.yml` и выполни `curl -X POST http://localhost:9092/-/reload`.

</details>

<details>
<summary>Задача 4: POSTMORTEM.md</summary>

Удали все строки с `TODO` и заполни секции своими словами (упомяни `Redis` / `REDIS_HOST`).

</details>
