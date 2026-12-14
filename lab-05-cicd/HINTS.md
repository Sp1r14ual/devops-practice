# Подсказки для Lab 05

<details>
<summary>Задача 1: баг в app/main.py</summary>

В `add(a, b)` написано `return a - b`. Замени на `return a + b`.

</details>

<details>
<summary>Задача 2: ci-runner.sh</summary>

В начале скрипта (после `#!/bin/bash`):
```bash
set -euo pipefail
```
В конце (после `docker run ...`):
```bash
sleep 2
curl -fsS http://localhost:8084/health
echo "Deploy and smoke-test succeeded!"
```

</details>

<details>
<summary>Задача 3: .github/workflows/ci.yml</summary>

```yaml
  deploy:
    needs: test
    if: github.event_name == 'push' && github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Build Docker image
        run: docker build -t my-app:${{ github.sha }} ./app
      - name: Deploy step
        env:
          DEPLOY_TOKEN: ${{ secrets.DEPLOY_TOKEN }}
        run: echo "Deploying with token..."
```

</details>
