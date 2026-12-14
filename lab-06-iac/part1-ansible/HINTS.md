# Подсказки для Lab 06 Part 1 (Ansible)

<details>
<summary>Задача 1: inventory.ini</summary>

```ini
[web]
web1
web2

[web:vars]
ansible_user=root
```

</details>

<details>
<summary>Задача 2: playbook.yml</summary>

```yaml
    - name: Deploy custom index page
      ansible.builtin.copy:
        content: "Hello from Ansible on {{ inventory_hostname }}\n"
        dest: /var/www/html/index.html
        mode: "0644"

    - name: Ensure nginx is running
      ansible.builtin.service:
        name: nginx
        state: started
```

</details>
