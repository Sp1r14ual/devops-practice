# Lab 01f: Пользователи, `sudo`, спецбиты прав, `umask`, ACL и Capabilities

Глубокая практика по разграничению доступа в Linux: настройка `sudoers`, наследование группы (`SGID`), защита от удаления чужих файлов (`Sticky bit`), точечный доступ через `ACL` и выдача привилегий процессам через `Capabilities` без `root`.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-01f-linux-users-acl-caps
docker compose up -d --build
docker compose exec server bash
```

Проверка: `/opt/verify.sh`

---

## Задания

### Задача 1. Группа и `sudo` без пароля (`/etc/sudoers.d`)
В системе уже созданы пользователи `deployer` и `auditor`, а также группа `ops`.
1. Добавь пользователя `deployer` в группу `ops` (`usermod -aG`).
2. Создай правило `/etc/sudoers.d/deployer` с правами `0440`, разрешающее `deployer` запускать **только** `/opt/scripts/reload_app.sh` через `sudo` без пароля (`NOPASSWD:`).
3. Проверь синтаксис командой `visudo -c` и запусти `su - deployer -c "sudo -n /opt/scripts/reload_app.sh"`.

---

### Задача 2. Спецбиты (`SGID` + `Sticky bit`) и `umask`
1. Для общей директории `/var/shared`:
   - назначь группу `ops` (`chgrp ops /var/shared`);
   - выдай права `3770` (где `2` — **SGID**, чтобы новые файлы наследовали группу `ops`, а `1` — **Sticky bit**, чтобы пользователи не могли удалять чужие файлы!).
2. В `/home/deployer/.bashrc` добавь `umask 027` (чтобы новые файлы у `deployer` создавались с правами `640`, без доступа для `others`).

---

### Задача 3. Списки доступа ACL (`setfacl` / `getfacl`)
Файл `/etc/app/secret.db` принадлежит `root:root` с правами `600`. Менять владельца и группу нельзя!  
Выдай пользователю `auditor` право **только на чтение** (`r`) через `setfacl`, затем проверь `getfacl /etc/app/secret.db` и `su - auditor -c "cat /etc/app/secret.db"`.

---

### Задача 4. Linux Capabilities (`setcap` / `getcap`)
В `/opt/bin/py-web` лежит копия интерпретатора Python. Обычный пользователь не может забиндить порт `< 1024` (например, порт `80`).  
Выдай `/opt/bin/py-web` capability `cap_net_bind_service=+ep` через `setcap` и проверь `getcap /opt/bin/py-web`.
