FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 \
    nano \
    vim-tiny \
    && rm -rf /var/lib/apt/lists/*

RUN mkdir -p /opt/scripts /opt/app /etc/app /var/log "/opt/reports"

COPY files/greet.sh /opt/scripts/greet.sh
COPY files/noisy_job.py /opt/app/noisy_job.py
COPY files/split_streams.sh /opt/scripts/split_streams.sh
COPY files/check_targets.sh /opt/scripts/check_targets.sh
COPY files/targets.txt /etc/app/targets.txt
COPY files/verify.sh /opt/verify.sh

RUN printf "initial report\n" > "/opt/reports/daily summary.txt" \
    && chmod +x /opt/scripts/*.sh /opt/app/noisy_job.py /opt/verify.sh

CMD ["sleep", "infinity"]
