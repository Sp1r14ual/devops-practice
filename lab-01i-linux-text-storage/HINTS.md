# Подсказки для Lab 01i

<details>
<summary>Задача 1: find + tee + xargs</summary>

```bash
find /opt/artifacts -name "*.log" -size +500k | tee /root/answers/removed_logs.txt | xargs rm -f
```

</details>

<details>
<summary>Задача 2: sed -i и awk</summary>

```bash
sed -i 's|http://|https://|g; /^#/d' /etc/app/endpoints.conf
SUM=$(awk -F, 'NR > 1 {s += $3} END {print s}' /var/log/orders.csv)
echo "SUM_MS=$SUM" > /root/answers/orders_stats.txt
```

</details>

<details>
<summary>Задача 3: очистка inode</summary>

```bash
df -i /var/spool/sessions
find /var/spool/sessions -name "sess_*" -delete
df -i /var/spool/sessions
```

</details>

<details>
<summary>Задача 4: fhs.txt</summary>

```bash
type cd
cat <<'EOF' > /root/answers/fhs.txt
CD_TYPE=builtin
CONFIGS_DIR=/etc
LOGS_DIR=/var/log
EOF
```

</details>
