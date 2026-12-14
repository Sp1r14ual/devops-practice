#!/bin/bash
set -euo pipefail

k3d cluster delete devops-lab-07c || true
echo "Кластер devops-lab-07c удалён."
