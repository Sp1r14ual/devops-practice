#!/bin/bash
set -euo pipefail

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
dd if=/dev/zero of="$BASE_DIR/task1-dockerfile/big_dump.bin" bs=1M count=10 status=none
echo "SECRET_PROD_KEY=do_not_bake_into_image" > "$BASE_DIR/task1-dockerfile/.env"
echo "Файлы для Lab 04 подготовлены."
