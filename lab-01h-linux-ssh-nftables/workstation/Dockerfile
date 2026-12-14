FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    openssh-client \
    curl \
    netcat-openbsd \
    nano \
    vim-tiny \
    && rm -rf /var/lib/apt/lists/*

RUN mkdir -p /root/.ssh /opt/deploy \
    && printf "release=v2.0\n" > /opt/deploy/release.txt

COPY entrypoint.sh /entrypoint.sh
COPY verify.sh /opt/verify.sh
RUN chmod +x /entrypoint.sh /opt/verify.sh

ENTRYPOINT ["/entrypoint.sh"]
