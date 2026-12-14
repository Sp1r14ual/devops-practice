FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    ansible \
    openssh-client \
    curl \
    nano \
    vim-tiny \
    && rm -rf /var/lib/apt/lists/*

RUN mkdir -p /root/.ssh && chmod 700 /root/.ssh
RUN printf "Host *\n  StrictHostKeyChecking no\n  UserKnownHostsFile=/dev/null\n" > /root/.ssh/config \
    && chmod 600 /root/.ssh/config

COPY verify.sh /opt/verify.sh
RUN chmod +x /opt/verify.sh

WORKDIR /ansible
CMD ["sleep", "infinity"]
