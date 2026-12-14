# Подсказки для Lab 07c

<details>
<summary>Задача 1: initContainer</summary>

В `manifests/01-init-wait.yaml` замени `nslookup postgres-wrong` на `nslookup postgres-db` и выполни `kubectl apply -f manifests/01-init-wait.yaml`.

</details>

<details>
<summary>Задача 2: ConfigMap volume</summary>

В `manifests/02-cm-mount.yaml` замени `name: wrong-cm` на `name: nginx-custom` и выполни `kubectl apply -f manifests/02-cm-mount.yaml`.

</details>

<details>
<summary>Задача 3: Job</summary>

В `manifests/03-migration-job.yaml` замени `migrate_tool --up` на `echo 'migration_v2_done'`.  
Затем:
```bash
kubectl delete -f manifests/03-migration-job.yaml
kubectl apply -f manifests/03-migration-job.yaml
```

</details>

<details>
<summary>Задача 4: PVC</summary>

В `manifests/04-pvc-writer.yaml` замени `storageClassName: wrong-sc` на `storageClassName: local-path`.  
Затем:
```bash
kubectl delete pvc data-pvc
kubectl apply -f manifests/04-pvc-writer.yaml
```

</details>
