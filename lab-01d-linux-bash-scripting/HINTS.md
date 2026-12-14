# Подсказки для Lab 01d

<details>
<summary>Задача 1: /opt/scripts/greet.sh</summary>

```bash
#!/bin/bash
set -euo pipefail

if [ -z "${1:-}" ]; then
    echo "Usage: $0 <name>" >&2
    exit 1
fi

NAME="$1"
REPORT="/opt/reports/daily summary.txt"

echo "Hello, $NAME!"
cat "$REPORT"
```

</details>

<details>
<summary>Задача 2: /opt/scripts/split_streams.sh</summary>

```bash
#!/bin/bash
python3 /opt/app/noisy_job.py > /var/log/job.out 2> /var/log/job.err
```

</details>

<details>
<summary>Задача 3: /opt/scripts/check_targets.sh</summary>

```bash
#!/bin/bash
set -euo pipefail

LOCK="/tmp/check.lock"
cleanup() {
    rm -f "$LOCK"
}
trap cleanup EXIT

touch "$LOCK"
: > /var/log/targets_ok.txt

log_item() {
    local svc="$1"
    local st="$2"
    if [[ "$st" == "ok" ]]; then
        echo "$svc" >> /var/log/targets_ok.txt
    fi
}

while IFS=: read -r name status; do
    log_item "$name" "$status"
done < /etc/app/targets.txt
```

</details>

<details>
<summary>Задача 4: /etc/profile.d/app_env.sh</summary>

```bash
echo 'export APP_ENV=staging' > /etc/profile.d/app_env.sh
bash -lc 'echo $APP_ENV'
```

</details>
