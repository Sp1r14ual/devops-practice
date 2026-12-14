# Подсказки для Lab 01g

<details>
<summary>Задача 1: SIGHUP и SIGKILL</summary>

```bash
echo "MODE=reload_ok" > /etc/app/daemon.conf
kill -HUP $(pgrep -f config_daemon.py)
cat /var/run/daemon_mode.txt

kill -9 $(pgrep -f stubborn.py)
```

</details>

<details>
<summary>Задача 2: зомби и PPID</summary>

```bash
ps -eo pid,ppid,stat,comm | grep Z
# Возьми PPID из второй колонки:
echo "<PPID>" > /root/answers/zombie_ppid.txt
kill <PPID>
```

</details>

<details>
<summary>Задача 3: myapp.service и limits.d</summary>

`/etc/systemd/system/myapp.service`:
```ini
[Unit]
Description=My DevOps Sample App
After=network.target

[Service]
Type=simple
User=devops
ExecStart=/usr/bin/python3 /opt/app/myapp.py
Restart=on-failure
LimitNOFILE=65536

[Install]
WantedBy=multi-user.target
```
И лимиты:
```bash
printf "devops soft nofile 65536\ndevops hard nofile 65536\n" > /etc/security/limits.d/99-app.conf
```

</details>

<details>
<summary>Задача 4: UTC и free -m</summary>

```bash
ln -sf /usr/share/zoneinfo/UTC /etc/localtime
echo "UTC" > /etc/timezone
date +%Z

free -m | awk '/^Mem:/ {print $2}' > /root/answers/mem_total.txt
```

</details>
