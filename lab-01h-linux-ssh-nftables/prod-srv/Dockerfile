FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    openssh-server \
    nftables \
    python3 \
    iproute2 \
    nano \
    vim-tiny \
    && rm -rf /var/lib/apt/lists/*

RUN useradd -m -s /bin/bash ops \
    && mkdir -p /var/run/sshd /home/ops/.ssh \
    && chown ops:ops /home/ops/.ssh \
    && chmod 700 /home/ops/.ssh

# Задача 3: небезопасная конфигурация sshd на порту 2222
RUN printf "Port 2222\nPermitRootLogin yes\nPasswordAuthentication yes\nPubkeyAuthentication yes\nPidFile /var/run/sshd.pid\n" > /etc/ssh/sshd_config

COPY ports_app.py /opt/ports_app.py
COPY nftables.conf /etc/nftables.conf
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /opt/ports_app.py /entrypoint.sh

EXPOSE 2222 8080 9999
ENTRYPOINT ["/entrypoint.sh"]
