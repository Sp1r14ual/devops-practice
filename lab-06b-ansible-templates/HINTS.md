# Подсказки для Lab 06b

<details>
<summary>Задача 1: group_vars/web.yml</summary>

```yaml
---
app_port: 8080
app_env: production
greeting: "Ansible Templated"
```

</details>

<details>
<summary>Задача 2: templates/site.conf.j2</summary>

```nginx
server {
    listen {{ app_port }};
    server_name _;

    location / {
        default_type text/plain;
        return 200 "{{ greeting }} ({{ inventory_hostname }} / {{ app_env }})\n";
    }
}
```

</details>

<details>
<summary>Задачи 3 и 4: playbook.yml</summary>

```yaml
---
- name: Configure Nginx via Jinja2 templates and handlers
  hosts: web
  tasks:
    - name: Ensure nginx is started
      ansible.builtin.service:
        name: nginx
        state: started

    - name: Render nginx site config
      ansible.builtin.template:
        src: templates/site.conf.j2
        dest: /etc/nginx/sites-available/default
        mode: "0644"
      notify: Reload nginx
      tags:
        - config

  handlers:
    - name: Reload nginx
      ansible.builtin.service:
        name: nginx
        state: reloaded
```

</details>
