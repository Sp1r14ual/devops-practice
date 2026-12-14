FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    procps \
    curl \
    python3 \
    jq \
    cron \
    nano \
    vim-tiny \
    less \
    && rm -rf /var/lib/apt/lists/*

RUN mkdir -p /opt/app /opt/tools /opt/scripts /opt/incoming /opt/releases /var/spool/jobs /root/answers

COPY files/cpu_spinner.py /opt/app/cpu_spinner.py
COPY files/worker.py /opt/app/worker.py
COPY files/deploy_check.sh /opt/tools/deploy_check.sh
COPY files/health_report.sh /opt/scripts/health_report.sh
COPY files/health-report.cron /etc/cron.d/health-report
COPY files/entrypoint.sh /entrypoint.sh
COPY files/verify.sh /opt/verify.sh

# Задача 2: делаем CRLF в deploy_check.sh, не ставим +x и создаём битый симлинк
RUN python3 -c 'p="/opt/tools/deploy_check.sh"; d=open(p,"rb").read().replace(b"\n",b"\r\n"); open(p,"wb").write(d)' \
    && chmod 644 /opt/tools/deploy_check.sh \
    && ln -sf /opt/tools/deploy_check_v1.sh /usr/local/bin/deploy-check

# Задача 3: генерируем 500 старых tmp_*.job (mtime 10 дней назад) и 5 свежих active_*.job, плюс архив release.tar.gz
RUN python3 -c 'import os, time; old=time.time()-10*86400; [open(f"/var/spool/jobs/tmp_{i:04d}.job","w").write("junk\n") or os.utime(f"/var/spool/jobs/tmp_{i:04d}.job",(old,old)) for i in range(500)]; [open(f"/var/spool/jobs/active_{i}.job","w").write("keep\n") for i in range(5)]' \
    && mkdir -p /tmp/pkg && printf '{"service":"billing","version":"2.4.1","stable":true}\n' > /tmp/pkg/manifest.json \
    && tar -czf /opt/incoming/release.tar.gz -C /tmp/pkg manifest.json \
    && rm -rf /tmp/pkg

# Задача 4: права на cron-файл
RUN chmod 644 /etc/cron.d/health-report && chmod 755 /opt/scripts/health_report.sh

RUN chmod +x /entrypoint.sh /opt/verify.sh /opt/app/cpu_spinner.py /opt/app/worker.py

EXPOSE 8080

ENTRYPOINT ["/entrypoint.sh"]
