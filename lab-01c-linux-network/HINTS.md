# Подсказки для Lab 01c

<details>
<summary>Задача 1: /etc/hosts</summary>

```bash
cat /etc/hosts
sed -i '/api-svc/d' /etc/hosts
getent hosts api-svc
```

</details>

<details>
<summary>Задача 2: BIND_HOST=0.0.0.0</summary>

На хосте в `lab-01c-linux-network/api/api.py` поменяй `BIND_HOST = "127.0.0.1"` на `BIND_HOST = "0.0.0.0"`, затем выполни:
```bash
docker compose restart api
```

</details>

<details>
<summary>Задача 3: curl -fsSL</summary>

В `/opt/scripts/check_api.sh`:
```bash
#!/bin/bash
BODY=$(curl -fsSL http://api-svc:8000/redirect-health)
echo "$BODY"
```

</details>

<details>
<summary>Задача 4: net_diag.txt</summary>

```bash
cat <<'EOF' > /root/answers/net_diag.txt
PORT_9999=refused
BLACKHOLE=timeout
EOF
```

</details>
