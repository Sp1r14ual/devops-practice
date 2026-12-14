FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    iproute2 \
    iputils-ping \
    dnsutils \
    netcat-openbsd \
    curl \
    nano \
    vim-tiny \
    && rm -rf /var/lib/apt/lists/*

RUN mkdir -p /opt/scripts /root/answers
COPY check_api.sh /opt/scripts/check_api.sh
COPY entrypoint.sh /entrypoint.sh
COPY verify.sh /opt/verify.sh

RUN chmod +x /opt/scripts/check_api.sh /entrypoint.sh /opt/verify.sh

ENTRYPOINT ["/entrypoint.sh"]
