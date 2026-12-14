# Подсказки для Lab 01f

<details>
<summary>Задача 1: usermod и /etc/sudoers.d/deployer</summary>

```bash
usermod -aG ops deployer
echo "deployer ALL=(ALL) NOPASSWD: /opt/scripts/reload_app.sh" > /etc/sudoers.d/deployer
chmod 0440 /etc/sudoers.d/deployer
visudo -c
su - deployer -c "sudo -n /opt/scripts/reload_app.sh"
```

</details>

<details>
<summary>Задача 2: SGID + Sticky bit + umask</summary>

```bash
chgrp ops /var/shared
chmod 3770 /var/shared
echo "umask 027" >> /home/deployer/.bashrc
```

</details>

<details>
<summary>Задача 3: setfacl</summary>

```bash
setfacl -m u:auditor:r /etc/app/secret.db
getfacl /etc/app/secret.db
```

</details>

<details>
<summary>Задача 4: setcap</summary>

```bash
setcap cap_net_bind_service=+ep /opt/bin/py-web
getcap /opt/bin/py-web
```

</details>
