# Lab 01e: Файлы, жёсткие/мягкие ссылки, `dpkg`/`apt`, `tar` и `/etc/fstab`

Практика по файловой системе и пакетному менеджеру Debian/Ubuntu: установка `.deb` пакетов, устройство `inode` и ссылок, архивация `bzip2` и настройка `/etc/fstab`.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-01e-linux-files-packages-links
docker compose up -d --build
docker compose exec server bash
```

Проверка: `/opt/verify.sh`

---

## Задания

### Задача 1. Установка и инспекция `.deb` пакета (`dpkg`)
В `/opt/packages/` лежит локальный пакет `hello-devops_1.4.2_all.deb`.
1. Установи его через `dpkg -i`.
2. Посмотри список файлов пакета (`dpkg -L hello-devops`) и запусти команду `hello-devops`.
3. Сохрани установленную версию пакета (`1.4.2`) в `/root/answers/pkg_ver.txt`.

---

### Задача 2. Жёсткая ссылка (`hard link`) vs Символическая ссылка (`symlink`)
В `/opt/data/origin.txt` лежит файл.
1. Создай **жёсткую ссылку** `/opt/data/hard.txt` (`ln`).
2. Создай **символическую ссылку** `/opt/data/soft.txt` (`ln -s`).
3. Сравни их `inode` командой `ls -li /opt/data/` (у `origin.txt` и `hard.txt` номер inode совпадает!) и запиши номер inode файла `origin.txt` в `/root/answers/inode.txt`.

---

### Задача 3. Архив `tar.bz2` и просмотр оглавления без распаковки
1. Упакуй содержимое `/opt/configs` в архив `/var/backups/configs.tar.bz2` со сжатием `bzip2` (`tar -cjf`).
2. Выведи список файлов внутри архива (`tar -tjf`) и сохрани его в `/root/answers/archive_list.txt`.

---

### Задача 4. Постоянное монтирование (`/etc/fstab`)
В файле `/etc/fstab.broken` есть две ошибки (несуществующий тип ФС и опечатка в опции монтирования).
1. Исправь их и сохрани рабочий конфиг в `/etc/fstab`.
2. Запиши в `/root/answers/fstab_ro.txt` короткую опцию `fstab`, которая отвечает за монтирование файловой системы только для чтения (`ro`).
