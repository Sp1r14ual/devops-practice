# Lab 07b: Kubernetes — Probes, Resources (`OOMKilled` / `Pending`) и `Secret`

Вторая лаба по Kubernetes. Поднимаем кластер `devops-lab-07b` через `k3d` и устраняем 4 реальные причины, почему поды не становятся `Ready`.

> **Совет:** перед запуском удали предыдущий кластер (`../lab-07-kubernetes/cleanup.sh`), чтобы экономить RAM.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-07b-k8s-probes-resources
chmod +x setup.sh verify.sh cleanup.sh
./setup.sh
kubectl get pods
```

Проверка прогресса:
```bash
./verify.sh
```

Удалить кластер после завершения:
```bash
./cleanup.sh
```

---

## Задания

### Задача 1. Сломанный `readinessProbe` (`Running 0/1`)
Поды `probe-web` в статусе `Running`, но `READY 0/1`, а `curl -H "Host: probe.local" http://localhost:8095/` отдаёт `503`.
1. Выполни `kubectl describe pod -l app=probe-web` и посмотри события (`Events`).
2. Исправь `readinessProbe.httpGet.path` в `manifests/01-web-probe.yaml` на `/` и примени манифест.

---

### Задача 2. `OOMKilled` в `mem-worker`
Контейнер `mem-worker` выделяет ~25 МБ памяти, а лимит в `manifests/02-mem-oom.yaml` — `10Mi`.
1. Проверь причину падения (`kubectl describe pod -l app=mem-worker` -> `Reason: OOMKilled`, `Exit Code: 137`).
2. Увеличь `limits.memory` до `64Mi` (и `requests.memory` до `32Mi`) и примени манифест.

---

### Задача 3. Под застрял в `Pending` (`cpu-worker`)
Посмотри `kubectl describe pod -l app=cpu-worker` (`FailedScheduling: Insufficient cpu`).  
В `manifests/03-cpu-pending.yaml` указаны `requests.cpu: "64"` и `limits.cpu: "64"`.  
Уменьши их до адекватных значений (`requests: "50m"`, `limits: "100m"`) и примени манифест.

---

### Задача 4. `CreateContainerConfigError` из-за `Secret` (`secret-reader`)
Посмотри `kubectl describe pod -l app=secret-reader`.  
В `manifests/04-secret-app.yaml` ссылка `secretKeyRef.key` указывает на несуществующий ключ `DB_PASS`, хотя в `Secret` `db-creds` ключ называется `DB_PASSWORD`.  
Исправь ключ и примени манифест.
