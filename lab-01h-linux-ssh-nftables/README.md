# Lab 01h: SSH (ключи, `~/.ssh/config`, `scp`, hardening) и файрвол `nftables`

В этой лабе два контейнера:
- `workstation` — рабочая станция инженера (сюда заходим через `bash`)
- `prod-srv` — продакшен-сервер с `sshd` на порту `2222`, сервисами на портах `8080` и `9999` и файрволом `nftables`

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-01h-linux-ssh-nftables
chmod +x setup.sh
./setup.sh
docker compose up -d --build
docker compose exec workstation bash
```

Проверка (внутри `workstation`): `/opt/verify.sh`

---

## Задания

### Задача 1. Исправить права на SSH-ключ
Попробуй подключиться к `prod-srv` по ключу:
```bash
ssh -i /root/.ssh/id_ed25519 -p 2222 ops@prod-srv
```
SSH откажется использовать ключ (`WARNING: UNPROTECTED PRIVATE KEY FILE!`).  
Исправь права на директорию `/root/.ssh` (`700`) и приватный ключ `/root/.ssh/id_ed25519` (`600`).

---

### Задача 2. Настроить `~/.ssh/config` и передать файл через `scp`
1. Создай `/root/.ssh/config` (с правами `600`) и добавь алиас `prod-app`:
   ```sshconfig
   Host prod-app
       HostName prod-srv
       User ops
       Port 2222
       IdentityFile /root/.ssh/id_ed25519
   ```
2. Проверь подключение короткой командой `ssh prod-app hostname` (должно вернуть `prod-srv`).
3. Скопируй файл `/opt/deploy/release.txt` на сервер в домашнюю папку `ops`:
   ```bash
   scp /opt/deploy/release.txt prod-app:/home/ops/
   ```

---

### Задача 3. Усилить безопасность SSH (`sshd_config`)
Зайди на сервер (`ssh prod-app`, пользователь `ops` или через `docker compose exec prod-srv bash`) и в `/etc/ssh/sshd_config`:
1. Замени `PermitRootLogin yes` на `PermitRootLogin no`.
2. Замени `PasswordAuthentication yes` на `PasswordAuthentication no`.
3. Проверь конфиг командой `sshd -t` и перезагрузи `sshd` (`kill -HUP $(cat /var/run/sshd.pid)`).

---

### Задача 4. Настроить файрвол `nftables` на `prod-srv`
Сейчас оба порта (`8080` и лишний `9999`) доступны с `workstation`.  
В контейнере `prod-srv` отредактируй `/etc/nftables.conf`:
1. Разреши входящие TCP-порты `2222` (SSH) и `8080` (HTTP), а всё остальное (включая `9999`) отклоняй (`policy drop;` или явное правило `tcp dport 9999 drop`).
2. Проверь синтаксис перед применением: `nft -c -f /etc/nftables.conf`.
3. Примени правила: `nft -f /etc/nftables.conf`.
4. Убедись с `workstation`: `curl http://prod-srv:8080/` отвечает `APP_8080_OK`, а `curl --max-time 2 http://prod-srv:9999/` не проходит!
