FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    iproute2 \
    lsof \
    procps \
    curl \
    python3 \
    sudo \
    vim-tiny \
    less \
    && rm -rf /var/lib/apt/lists/*

# Создаём пользователя devops для задания с правами доступа
RUN useradd -m -s /bin/bash devops

# Подготавливаем директории
RUN mkdir -p /opt/app /opt/scripts /etc/app /var/backups/app /var/log/nginx /root/answers

COPY files/server.py /opt/app/server.py
COPY files/rogue.py /opt/app/rogue.py
COPY files/leak.py /opt/app/leak.py
COPY files/gen_logs.py /opt/app/gen_logs.py
COPY files/backup.sh /opt/scripts/backup.sh
COPY files/entrypoint.sh /entrypoint.sh
COPY files/verify.sh /opt/verify.sh

# Генерируем тестовый access.log
RUN python3 /opt/app/gen_logs.py /var/log/nginx/access.log && rm /opt/app/gen_logs.py

# Конфиг приложения
RUN printf "APP_ENV=production\nDB_HOST=10.0.0.12\nSECRET_KEY=super_lab_secret\n" > /etc/app/config.conf

# Намеренно создаём проблемы для Задания 3:
# 1) у backup.sh нет права на исполнение (644)
# 2) директория /var/backups/app принадлежит root, а не devops
# 3) config.conf читается только root (600), но должен быть доступен группе devops (640 + chgrp devops)
RUN chmod 644 /opt/scripts/backup.sh \
    && chown root:root /var/backups/app \
    && chmod 755 /var/backups/app \
    && chown root:root /etc/app/config.conf \
    && chmod 600 /etc/app/config.conf

RUN chmod +x /entrypoint.sh /opt/verify.sh /opt/app/server.py /opt/app/rogue.py /opt/app/leak.py

EXPOSE 8080

ENTRYPOINT ["/entrypoint.sh"]
