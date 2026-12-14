#!/bin/bash
set -euo pipefail

SRC="/etc/app/config.cfg"
DST="/var/backups/app/config.conf.bak"

cp "$SRC" "$DST"
echo "Backup created: $DST"
