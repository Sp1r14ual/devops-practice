# Подсказки для Lab 01b

<details>
<summary>Задача 1: cpu_spinner.py и worker.py</summary>

```bash
pkill -f cpu_spinner.py
nohup python3 /opt/app/worker.py >/var/log/worker.log 2>&1 &
curl http://localhost:8080/status
```

</details>

<details>
<summary>Задача 2: битый симлинк и CRLF</summary>

```bash
ls -la /usr/local/bin/deploy-check /opt/tools/
ln -sf /opt/tools/deploy_check.sh /usr/local/bin/deploy-check
sed -i 's/\r$//' /opt/tools/deploy_check.sh
chmod +x /opt/tools/deploy_check.sh
deploy-check
```

</details>

<details>
<summary>Задача 3: find -mtime +7, tar и jq</summary>

```bash
find /var/spool/jobs -name "tmp_*.job" -mtime +7 -delete
tar -xzf /opt/incoming/release.tar.gz -C /opt/releases/
jq -r '.version' /opt/releases/manifest.json > /root/answers/version.txt
```

</details>

<details>
<summary>Задача 4: синтаксис /etc/cron.d и запуск отчёта</summary>

В `/etc/cron.d/health-report` должно быть:
```cron
*/5 * * * * root /opt/scripts/health_report.sh
```
Затем:
```bash
mkdir -p /var/log/reports
/opt/scripts/health_report.sh
cat /var/log/reports/health.log
```

</details>
