# Подсказки для Lab 05b

<details>
<summary>Задача 1: убрать секрет из main.py</summary>

В `app/main.py` удали строку `API_TOKEN = "hardcoded-prod-secret-999"` (достаточно `os.environ.get("API_TOKEN", "")` внутри `get_health_status()`).  
В `.env.ci`:
```ini
API_TOKEN=ci-runtime-secret
```

</details>

<details>
<summary>Задача 2: pipeline.sh</summary>

```bash
#!/bin/bash
set -euo pipefail

APP_TAG=$(cat VERSION | tr -d ' \r\n')
IMAGE="lab05b-app:${APP_TAG}"
CONTAINER="lab05b-prod"

echo "[1/4] Lint & secret scan..."
python3 -m py_compile app/main.py app/test_main.py
if grep -q "hardcoded-prod-secret" app/main.py; then
    echo "ERROR: hardcoded secret detected!" >&2
    exit 1
fi

echo "[2/4] Unit tests..."
python3 -m unittest discover -s app -p "test_*.py"

echo "[3/4] Docker build ($IMAGE)..."
docker build -t "$IMAGE" ./app

echo "[4/4] Deploy & smoke-test..."
docker rm -f "$CONTAINER" >/dev/null 2>&1 || true
docker run -d --name "$CONTAINER" --env-file .env.ci -p 8091:8000 "$IMAGE"

sleep 2
if ! curl -fsS http://localhost:8091/health; then
    docker rm -f "$CONTAINER" >/dev/null 2>&1 || true
    exit 1
fi
```

</details>

<details>
<summary>Задача 3: release.yml</summary>

```yaml
name: Release Pipeline

on:
  push:
    tags:
      - "v*"

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.11", "3.12"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      - run: python3 -m unittest discover -s app -p "test_*.py"

  package:
    runs-on: ubuntu-latest
    needs: test
    steps:
      - uses: actions/checkout@v4
      - run: echo "Packaging version $(cat VERSION)"
      - uses: actions/upload-artifact@v4
        with:
          name: release-version
          path: VERSION
```

</details>
