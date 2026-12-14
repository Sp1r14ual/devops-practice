# Подсказки для Lab 01h

<details>
<summary>Задача 1: права на .ssh</summary>

```bash
chmod 700 /root/.ssh
chmod 600 /root/.ssh/id_ed25519
```

</details>

<details>
<summary>Задача 2: ~/.ssh/config и scp</summary>

```bash
cat <<'EOF' > /root/.ssh/config
Host prod-app
    HostName prod-srv
    User ops
    Port 2222
    IdentityFile /root/.ssh/id_ed25519
    StrictHostKeyChecking accept-new
EOF
chmod 600 /root/.ssh/config
scp /opt/deploy/release.txt prod-app:/home/ops/
```

</details>

<details>
<summary>Задача 3: sshd_config на prod-srv</summary>

В контейнере `prod-srv`:
```bash
sed -i 's/^PermitRootLogin yes/PermitRootLogin no/; s/^PasswordAuthentication yes/PasswordAuthentication no/' /etc/ssh/sshd_config
sshd -t
kill -HUP $(cat /var/run/sshd.pid)
```

</details>

<details>
<summary>Задача 4: /etc/nftables.conf на prod-srv</summary>

```nft
#!/usr/sbin/nft -f
flush ruleset

table inet filter {
    chain input {
        type filter hook input priority 0; policy drop;
        ct state established,related accept
        iifname "lo" accept
        tcp dport { 2222, 8080 } accept
    }
}
```
Затем:
```bash
nft -c -f /etc/nftables.conf
nft -f /etc/nftables.conf
```

</details>
