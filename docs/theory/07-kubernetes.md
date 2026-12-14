# Раздел 7. Теория: Kubernetes

## 1. Связка `Pod -> Deployment -> Service -> Ingress`
- **Pod:** минимальная единица запуска (один или несколько тесно связанных контейнеров с общим IP). Поды эфемерны.
- **Deployment:** поддерживает нужное число реплик подов, отвечает за rolling update и откаты (`kubectl rollout undo`).
- **Service:** даёт стабильный внутренний DNS и виртуальный IP; направляет трафик на поды, чьи `labels` совпадают с `spec.selector` сервиса (список виден в `kubectl get endpoints`).
- **Ingress:** HTTP/HTTPS-маршрутизатор уровня L7 (по `Host` и `Path`) поверх сервисов.

## 2. Статусы сбоев и диагностика `kubectl`
- `ImagePullBackOff` / `ErrImagePull` — проблема скачивания образа (проверить `kubectl describe pod`).
- `CrashLoopBackOff` — приложение падает после старта (смотреть `kubectl logs deploy/... --previous`).
- `CreateContainerConfigError` — ошибка привязки `ConfigMap` или `Secret` (`secretKeyRef` / `configMapKeyRef`).
- `Pending` — `kube-scheduler` не может разместить под (например, завышены `resources.requests`) или `PVC` не перешёл в `Bound`.
- `OOMKilled` (Exit Code 137) — контейнер превысил `resources.limits.memory`.

## 3. Пробы, InitContainers, Job и PVC
- **`readinessProbe`:** если не проходит, под остаётся `Running 0/1` и не получает трафик от `Service`.
- **`livenessProbe`:** при провале kubelet перезапускает контейнер.
- **`initContainers`:** выполняются последовательно до старта основного контейнера (`Init:0/1`).
- **`Job` и `PVC`:** поля `spec.template` у Job и `storageClassName` у PVC неизменяемы — при обновлении объект пересоздают (`kubectl delete` -> `kubectl apply`). В локальном `k3d` используется `StorageClass: local-path`.
