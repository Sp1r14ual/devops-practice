#!/bin/bash
set -euo pipefail

k3d cluster delete devops-lab || true
echo "Кластер devops-lab удалён."
