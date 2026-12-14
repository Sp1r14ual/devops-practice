FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 \
    nano \
    vim-tiny \
    && rm -rf /var/lib/apt/lists/*

RUN mkdir -p /opt/artifacts /etc/app /var/log /var/spool/sessions /root/answers

# Задача 1: создаём 3 больших лога (>500K) и 2 маленьких
RUN dd if=/dev/zero of=/opt/artifacts/old_api.log bs=1K count=700 status=none \
    && dd if=/dev/zero of=/opt/artifacts/old_worker.log bs=1K count=600 status=none \
    && dd if=/dev/zero of=/opt/artifacts/old_cron.log bs=1K count=550 status=none \
    && printf "small ok\n" > /opt/artifacts/keep_health.log \
    && printf "small ok\n" > /opt/artifacts/keep_boot.log

# Задача 2: конфиг для sed и CSV для awk
RUN printf "# legacy endpoints\nAUTH_URL=http://auth.internal\nBILLING_URL=http://billing.internal\n" > /etc/app/endpoints.conf \
    && printf "id,service,latency_ms\n1,auth,120\n2,billing,340\n3,auth,80\n4,orders,260\n5,billing,200\n" > /var/log/orders.csv

# Задача 3: 2000 мелких файлов-сессий, расходующих inode
RUN python3 -c '[open(f"/var/spool/sessions/sess_{i:04d}", "w").close() for i in range(2000)]'

COPY files/verify.sh /opt/verify.sh
RUN chmod +x /opt/verify.sh

CMD ["sleep", "infinity"]
