#!/bin/bash
set -euo pipefail

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$BASE_DIR/keys"

if [ ! -f "$BASE_DIR/keys/id_ed25519" ]; then
    ssh-keygen -t ed25519 -N "" -f "$BASE_DIR/keys/id_ed25519" >/dev/null
    chmod 600 "$BASE_DIR/keys/id_ed25519"
    chmod 644 "$BASE_DIR/keys/id_ed25519.pub"
fi

echo "SSH-ключи для Part 1 (Ansible) готовы."
