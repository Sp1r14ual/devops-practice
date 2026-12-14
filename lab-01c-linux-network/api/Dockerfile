FROM python:3.12-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    iproute2 \
    procps \
    curl \
    nano \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/app
CMD ["python3", "/opt/app/api.py"]
