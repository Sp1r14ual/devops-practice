FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    bzip2 \
    nano \
    vim-tiny \
    && rm -rf /var/lib/apt/lists/*

RUN mkdir -p /opt/packages /opt/data /opt/configs /var/backups /root/answers

# Собираем локальный учебный .deb пакет для Задачи 1
RUN mkdir -p /tmp/pkg_build/DEBIAN /tmp/pkg_build/usr/local/bin \
    && printf "Package: hello-devops\nVersion: 1.4.2\nArchitecture: all\nMaintainer: DevOps Lab <lab@local>\nDescription: Sample package for dpkg lab\n" > /tmp/pkg_build/DEBIAN/control \
    && printf "#!/bin/sh\necho hello-devops-ok\n" > /tmp/pkg_build/usr/local/bin/hello-devops \
    && chmod 755 /tmp/pkg_build/usr/local/bin/hello-devops \
    && dpkg-deb --build /tmp/pkg_build /opt/packages/hello-devops_1.4.2_all.deb \
    && rm -rf /tmp/pkg_build

# Файлы для Задач 2 и 3
RUN printf "important-data-line\n" > /opt/data/origin.txt \
    && printf "PORT=8080\n" > /opt/configs/app.conf \
    && printf "DB=postgres\n" > /opt/configs/db.conf

# Сломанный fstab для Задачи 4
COPY files/fstab.broken /etc/fstab.broken
COPY files/verify.sh /opt/verify.sh
RUN chmod +x /opt/verify.sh

CMD ["sleep", "infinity"]
