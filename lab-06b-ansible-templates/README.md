# Lab 06b: Ansible — `group_vars`, шаблоны Jinja2, `handlers` и `tags`

Вторая лаба по Ansible: переходим от простых задач к реальной шаблонизации конфигов с перезагрузкой сервиса только при изменениях.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-06b-ansible-templates
chmod +x setup.sh
./setup.sh
docker compose up -d --build
docker compose exec control bash
```

Проверка прогресса (внутри `control`):
```bash
/opt/verify.sh
```

---

## Задания

### Задача 1. Настроить `group_vars/web.yml`
Открой `ansible-code/group_vars/web.yml` и задай значения:
- `app_port: 8080`
- `app_env: production`
- `greeting: "Ansible Templated"`

---

### Задача 2. Дописать Jinja2-шаблон `templates/site.conf.j2`
В `ansible-code/templates/site.conf.j2` замени порт `80` на `{{ app_port }}`, а строку ответа — на:
```text
{{ greeting }} ({{ inventory_hostname }} / {{ app_env }})
```
В `playbook.yml` добавь задачу `ansible.builtin.template`, которая рендерит `templates/site.conf.j2` в `/etc/nginx/sites-available/default`.

---

### Задача 3. Добавить `handlers` и `notify`
Чтобы Nginx перезагружался **только тогда, когда конфиг реально изменился**:
1. В задаче `template` укажи `notify: Reload nginx`.
2. В `playbook.yml` добавь блок `handlers:` с задачей `name: Reload nginx` (`ansible.builtin.service`, `name: nginx`, `state: reloaded`).
3. Запусти `ansible-playbook -i inventory.ini playbook.yml` дважды и проверь `changed=0` на втором запуске.

---

### Задача 4. Добавить `tags`
Добавь `tags: [config]` к задаче `template` в `playbook.yml` и проверь выборочный запуск:
```bash
ansible-playbook -i inventory.ini playbook.yml --tags config
```
