# Lab 06 — Часть 1: Ansible

У тебя есть control-нода (`control`) и 2 управляемых сервера (`web1`, `web2`), доступных по SSH.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-06-iac/part1-ansible
chmod +x setup.sh
./setup.sh
docker compose up -d --build
docker compose exec control bash
```

Внутри `control` рабочая папка — `/ansible` (смонтирована из `./ansible-code`, можно редактировать файлы как внутри контейнера, так и с хоста).

Проверить прогресс (внутри `control`):

```bash
/opt/verify.sh
```

---

## Задания

### Задача 1. Починить `inventory.ini`
Запусти `ansible web -i inventory.ini -m ping` — сейчас он падает.  
Поправь `inventory.ini`, чтобы опрашивались реальные хосты `web1` и `web2` под пользователем `root`.

### Задача 2. Написать идемпотентный `playbook.yml`
Допиши в `playbook.yml` две задачи:
1. Скопировать файл `/var/www/html/index.html` с содержимым `Hello from Ansible on {{ inventory_hostname }}`.
2. Убедиться, что сервис `nginx` запущен (`state: started`).

### Задача 3. Проверить идемпотентность
Запусти плейбук **два раза подряд**:
```bash
ansible-playbook -i inventory.ini playbook.yml
ansible-playbook -i inventory.ini playbook.yml
```
На втором запуске у всех хостов должно быть `changed=0`!
