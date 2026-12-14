# Подсказки для Lab 01e

<details>
<summary>Задача 1: dpkg</summary>

```bash
dpkg -i /opt/packages/hello-devops_1.4.2_all.deb
dpkg -L hello-devops
hello-devops
dpkg-query -W -f='${Version}\n' hello-devops > /root/answers/pkg_ver.txt
```

</details>

<details>
<summary>Задача 2: ln и inode</summary>

```bash
ln /opt/data/origin.txt /opt/data/hard.txt
ln -s /opt/data/origin.txt /opt/data/soft.txt
ls -li /opt/data/
stat -c '%i' /opt/data/origin.txt > /root/answers/inode.txt
```

</details>

<details>
<summary>Задача 3: tar -cjf / -tjf</summary>

```bash
tar -cjf /var/backups/configs.tar.bz2 -C /opt configs
tar -tjf /var/backups/configs.tar.bz2 > /root/answers/archive_list.txt
```

</details>

<details>
<summary>Задача 4: /etc/fstab</summary>

```bash
sed 's/ext99/ext4/; s/defualts/defaults/' /etc/fstab.broken > /etc/fstab
echo "ro" > /root/answers/fstab_ro.txt
```

</details>
