#!/bin/bash
set -euo pipefail

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
CLUSTER="devops-lab"

if ! k3d cluster list | awk '{print $1}' | grep -Fxq "$CLUSTER"; then
    echo "Создаём k3d-кластер '$CLUSTER' (проброс порта 8085 -> 80)..."
    k3d cluster create "$CLUSTER" --port "8085:80@loadbalancer" --wait
else
    echo "Кластер '$CLUSTER' уже существует."
fi

kubectl config use-context "k3d-$CLUSTER" >/dev/null
kubectl apply -f "$BASE_DIR/manifests/"

echo "Манифесты Lab 07 применены! Проверь состояние: kubectl get all"
