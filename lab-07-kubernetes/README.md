# Lab 07: Kubernetes на `k3d` (Pod → Deployment → Service → Ingress)

В этой лабе мы поднимаем настоящий локальный Kubernetes-кластер через `k3d` и чиним 4 типичные поломки в манифестах из `manifests/`.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-07-kubernetes
chmod +x setup.sh verify.sh cleanup.sh
./setup.sh
```

Полезные команды диагностики:
```bash
kubectl get all
kubectl get pods
kubectl describe pod <имя-пода>
kubectl logs deploy/api-worker
kubectl get endpoints web-svc
```

Проверить выполнение всех заданий:
```bash
./verify.sh
```

Удалить кластер после завершения лабы:
```bash
./cleanup.sh
```

---

## Задания

### Задача 1. `ImagePullBackOff` в `web-app`
Поды `web-app` застряли в статусе `ImagePullBackOff` / `ErrImagePull`.
1. Проверь причину через `kubectl describe pod -l app=web-app`.
2. Поправь образ в `manifests/01-web-broken.yaml` на `nginx:1.27-alpine` и примени манифест (`kubectl apply -f manifests/01-web-broken.yaml`).

### Задача 2. `CrashLoopBackOff` в `api-worker`
Под `api-worker` постоянно перезапускается (`CrashLoopBackOff`).
1. Посмотри логи контейнера (`kubectl logs deploy/api-worker`).
2. Поправь `ConfigMap` в `manifests/02-api-crash.yaml`, примени его и перезапусти деплоймент (`kubectl rollout restart deploy/api-worker`).

### Задача 3. `Service` без Endpoints (`web-svc`)
Проверь `kubectl get endpoints web-svc` — список адресов пуст (`<none>`), трафик не доходит до подов.
Сравни `selector` в `manifests/03-service-broken.yaml` с метками подов (`kubectl get pods --show-labels`) и исправь сервис.

### Задача 4. Настройка `Ingress`
`curl -H "Host: lab.local" http://localhost:8085/` возвращает ошибку `404` или `503`.
Поправь `manifests/04-ingress.yaml`, чтобы входящий трафик для `lab.local` шёл в сервис `web-svc`, и проверь ответ через `curl`.
