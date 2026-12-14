#!/bin/bash
set -euo pipefail

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
CLUSTER="devops-lab-07c"

if ! k3d cluster list | awk '{print $1}' | grep -Fxq "$CLUSTER"; then
    echo "Создаём k3d-кластер '$CLUSTER' (проброс порта 8096 -> 80)..."
    k3d cluster create "$CLUSTER" --port "8096:80@loadbalancer" --wait
else
    echo "Кластер '$CLUSTER' уже существует."
fi

kubectl config use-context "k3d-$CLUSTER" >/dev/null
kubectl apply -f "$BASE_DIR/manifests/"

echo "Манифесты Lab 07c применены! Проверь состояние: kubectl get pods,pvc,jobs"
