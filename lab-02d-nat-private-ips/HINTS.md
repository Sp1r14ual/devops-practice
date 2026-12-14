# Подсказки для Lab 02d

<details>
<summary>Задача 1: /opt/answers/ip_classes.txt (внутри router)</summary>

```bash
cat <<'EOF' > /opt/answers/ip_classes.txt
10.10.20.10=private
172.30.0.50=private
100.64.1.5=cgnat
8.8.8.8=public
EOF
```

</details>

<details>
<summary>Задача 2: маршрут на client + MASQUERADE на router</summary>

На хосте:
```bash
docker compose exec client ip route add 172.30.0.0/24 via 10.10.20.2
docker compose exec router iptables -t nat -A POSTROUTING -s 10.10.20.0/24 -d 172.30.0.0/24 -j MASQUERADE
docker compose exec client curl http://172.30.0.50:8080/whoami
```

</details>

<details>
<summary>Задача 3: DNAT на router и проверка с external</summary>

```bash
docker compose exec router iptables -t nat -A PREROUTING -d 172.30.0.2 -p tcp --dport 9090 -j DNAT --to-destination 10.10.20.10:8000
docker compose exec external curl http://172.30.0.2:9090/
```

</details>

