FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    procps \
    python3 \
    tzdata \
    nano \
    vim-tiny \
    && rm -rf /var/lib/apt/lists/*

RUN useradd -m -s /bin/bash devops \
    && mkdir -p /opt/app /etc/app /etc/systemd/system /etc/security/limits.d /root/answers

COPY files/config_daemon.py /opt/app/config_daemon.py
COPY files/stubborn.py /opt/app/stubborn.py
COPY files/zombie_maker.py /opt/app/zombie_maker.py
COPY files/myapp.py /opt/app/myapp.py
COPY files/myapp.service /etc/systemd/system/myapp.service
COPY files/entrypoint.sh /entrypoint.sh
COPY files/verify.sh /opt/verify.sh

RUN printf "MODE=old\n" > /etc/app/daemon.conf \
    && ln -sf /usr/share/zoneinfo/Europe/Moscow /etc/localtime \
    && echo "Europe/Moscow" > /etc/timezone \
    && chmod +x /opt/app/*.py /entrypoint.sh /opt/verify.sh

ENTRYPOINT ["/entrypoint.sh"]
