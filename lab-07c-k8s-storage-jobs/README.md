# Lab 07c: Kubernetes — `InitContainer`, `ConfigMap` mount, `Job` и `PVC`

Третья лаба по Kubernetes. Отрабатываем работу с init-контейнерами, монтированием `ConfigMap` как файлов, одноразовыми `Job` и постоянным хранилищем `PersistentVolumeClaim`.

> **Совет:** перед запуском удали предыдущий кластер (`../lab-07b-k8s-probes-resources/cleanup.sh`), чтобы экономить RAM.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-07c-k8s-storage-jobs
chmod +x setup.sh verify.sh cleanup.sh
./setup.sh
kubectl get pods,pvc,jobs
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

### Задача 1. `InitContainer` блокирует запуск (`checkout-app`)
Под `checkout-app` завис в статусе `Init:0/1`.
1. Посмотри логи init-контейнера: `kubectl logs deploy/checkout-app -c wait-for-db`.
2. Узнай реальное имя сервиса БД (`kubectl get svc`) и исправь `manifests/01-init-wait.yaml`.

---

### Задача 2. Монтирование `ConfigMap` в Nginx (`cm-web`)
Под `cm-web` застрял в `ContainerCreating`.
1. Проверь причину через `kubectl describe pod -l app=cm-web`.
2. Исправь имя `ConfigMap` в `manifests/02-cm-mount.yaml` на `nginx-custom` и примени манифест.
3. Проверь страницу через Ingress:
   ```bash
   curl -H "Host: cm.local" http://localhost:8096/
   ```

---

### Задача 3. Починить `Job` (`db-migrate`)
`Job` `db-migrate` падает с ошибкой (`migrate_tool: not found`).  
> Важно: поля `spec.template` у существующей `Job` неизменяемы (immutable), поэтому после правки `manifests/03-migration-job.yaml` нужно удалить старую джобу (`kubectl delete -f manifests/03-migration-job.yaml`) и создать заново (`kubectl apply -f manifests/03-migration-job.yaml`).  
Замени команду на рабочую (например, `echo 'migration_v2_done'`).

---

### Задача 4. Починить `PersistentVolumeClaim` (`data-pvc`)
`kubectl get pvc` показывает статус `Pending` (указан несуществующий `storageClassName: wrong-sc`).
1. Проверь доступные StorageClass: `kubectl get sc` (в `k3d` это `local-path`).
2. Исправь `storageClassName: local-path` в `manifests/04-pvc-writer.yaml`.
3. Так как `spec.storageClassName` у PVC тоже неизменяем, удали старый PVC (`kubectl delete pvc data-pvc`) и примени манифест заново.
