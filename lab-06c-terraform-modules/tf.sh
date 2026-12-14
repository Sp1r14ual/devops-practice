#!/bin/bash
set -euo pipefail

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
exec docker run --rm \
    -u "$(id -u):$(id -g)" \
    -e HOME=/tmp \
    -v "$BASE_DIR:/workspace" \
    -w /workspace \
    hashicorp/terraform:1.9 "$@"
