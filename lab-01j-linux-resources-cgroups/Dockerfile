FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    procps \
    python3 \
    nano \
    vim-tiny \
    && rm -rf /var/lib/apt/lists/*

RUN mkdir -p /opt/app /opt/secret_workspace /root/answers

COPY files/mystery_worker.py /opt/app/mystery_worker.py
COPY files/batch_calc.py /opt/app/batch_calc.py
COPY files/entrypoint.sh /entrypoint.sh
COPY files/verify.sh /opt/verify.sh

RUN chmod +x /opt/app/*.py /entrypoint.sh /opt/verify.sh

ENTRYPOINT ["/entrypoint.sh"]
