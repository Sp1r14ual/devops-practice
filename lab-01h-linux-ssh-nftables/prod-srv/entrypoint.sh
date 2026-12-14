#!/bin/bash
set -e
if [ -f /tmp/ops_key.pub ]; then
    cp /tmp/ops_key.pub /home/ops/.ssh/authorized_keys
    chown ops:ops /home/ops/.ssh/authorized_keys
    chmod 600 /home/ops/.ssh/authorized_keys
fi
nft -f /etc/nftables.conf || true
/usr/sbin/sshd
python3 /opt/ports_app.py >/dev/null 2>&1 &
exec sleep infinity
