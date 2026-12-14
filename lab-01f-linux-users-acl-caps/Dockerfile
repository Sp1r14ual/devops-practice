FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    sudo \
    acl \
    libcap2-bin \
    python3 \
    nano \
    vim-tiny \
    && rm -rf /var/lib/apt/lists/*

# Пользователи и группа для заданий
RUN groupadd ops \
    && useradd -m -s /bin/bash deployer \
    && useradd -m -s /bin/bash auditor \
    && mkdir -p /var/shared /etc/app /opt/scripts /opt/bin

RUN printf '#!/bin/sh\necho "RELOAD_OK"\n' > /opt/scripts/reload_app.sh \
    && chmod 755 /opt/scripts/reload_app.sh \
    && printf "DB_MASTER_KEY=s3cr3t\n" > /etc/app/secret.db \
    && chmod 600 /etc/app/secret.db \
    && cp -L /usr/bin/python3 /opt/bin/py-web \
    && chmod 755 /opt/bin/py-web

COPY files/verify.sh /opt/verify.sh
RUN chmod +x /opt/verify.sh

CMD ["sleep", "infinity"]
