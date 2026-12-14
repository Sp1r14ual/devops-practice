# Подсказки для Lab 07b

<details>
<summary>Задача 1: readinessProbe</summary>

В `manifests/01-web-probe.yaml` замени `path: /wrong-healthz` на `path: /`, затем `kubectl apply -f manifests/01-web-probe.yaml`.

</details>

<details>
<summary>Задача 2: OOMKilled</summary>

В `manifests/02-mem-oom.yaml`:
```yaml
resources:
  requests:
    memory: "32Mi"
  limits:
    memory: "64Mi"
```
Затем `kubectl apply -f manifests/02-mem-oom.yaml`.

</details>

<details>
<summary>Задача 3: Pending (cpu)</summary>

В `manifests/03-cpu-pending.yaml`:
```yaml
resources:
  requests:
    cpu: "50m"
  limits:
    cpu: "100m"
```
Затем `kubectl apply -f manifests/03-cpu-pending.yaml`.

</details>

<details>
<summary>Задача 4: Secret key</summary>

В `manifests/04-secret-app.yaml` замени `key: DB_PASS` на `key: DB_PASSWORD`, затем `kubectl apply -f manifests/04-secret-app.yaml`.

</details>
