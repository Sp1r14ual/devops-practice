# Подсказки для Lab 07

<details>
<summary>Задача 1: manifests/01-web-broken.yaml</summary>

Замени `image: nginx:99.99-nonexistent` на `image: nginx:1.27-alpine`, затем:
```bash
kubectl apply -f manifests/01-web-broken.yaml
```

</details>

<details>
<summary>Задача 2: manifests/02-api-crash.yaml</summary>

В `ConfigMap` замени ключ `MODE: "production"` на `APP_MODE: "production"`, затем:
```bash
kubectl apply -f manifests/02-api-crash.yaml
kubectl rollout restart deploy/api-worker
```

</details>

<details>
<summary>Задача 3: manifests/03-service-broken.yaml</summary>

В `selector` замени `app: web-wrong` на `app: web-app`, затем:
```bash
kubectl apply -f manifests/03-service-broken.yaml
kubectl get endpoints web-svc
```

</details>

<details>
<summary>Задача 4: manifests/04-ingress.yaml</summary>

В `backend.service.name` замени `wrong-svc` на `web-svc`, затем:
```bash
kubectl apply -f manifests/04-ingress.yaml
curl -H "Host: lab.local" http://localhost:8085/
```

</details>
