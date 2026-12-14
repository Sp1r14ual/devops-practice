# Подсказки для Lab 05c

<details>
<summary>Задача 1: deploy.sh</summary>

```bash
#!/bin/bash
set -euo pipefail

VERSION="${1:-v2}"
BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
UPSTREAM_CONF="$BASE_DIR/nginx/upstream.conf"

if grep -q "lab05c-blue" "$UPSTREAM_CONF"; then
    NEXT_SLOT="green"
else
    NEXT_SLOT="blue"
fi

TARGET="lab05c-${NEXT_SLOT}"
docker rm -f "$TARGET" >/dev/null 2>&1 || true
docker run -d --name "$TARGET" --network lab05c-net \
    -e "APP_VERSION=$VERSION" -e "SLOT=$NEXT_SLOT" lab05c-app:latest >/dev/null

for _ in $(seq 1 10); do
    if docker exec "$TARGET" python3 -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')" >/dev/null 2>&1; then
        break
    fi
    sleep 1
done

cat <<EOF > "$UPSTREAM_CONF"
upstream app_active {
    server ${TARGET}:8000;
}
EOF

docker exec lab05c-router nginx -s reload
echo "Switched traffic to $TARGET ($VERSION)"
```

</details>

<details>
<summary>Задача 2: rollback.sh</summary>

```bash
#!/bin/bash
set -euo pipefail

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
UPSTREAM_CONF="$BASE_DIR/nginx/upstream.conf"

if grep -q "lab05c-blue" "$UPSTREAM_CONF"; then
    PREV_SLOT="green"
else
    PREV_SLOT="blue"
fi

TARGET="lab05c-${PREV_SLOT}"
docker start "$TARGET" >/dev/null

cat <<EOF > "$UPSTREAM_CONF"
upstream app_active {
    server ${TARGET}:8000;
}
EOF

docker exec lab05c-router nginx -s reload
echo "Rolled back traffic to $TARGET"
```

</details>

<details>
<summary>Задача 3: deploy.yml</summary>

```yaml
name: Production Blue-Green Deploy

on:
  push:
    branches: ["main"]

concurrency:
  group: deploy-prod
  cancel-in-progress: false

permissions:
  contents: read

jobs:
  deploy:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4
      - name: Deploy new slot
        run: echo "Deploying to inactive slot..."
```

</details>
