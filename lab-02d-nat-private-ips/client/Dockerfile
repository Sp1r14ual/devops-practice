FROM python:3.12-alpine

RUN apk add --no-cache bash curl iproute2

COPY internal_app.py /opt/internal_app.py
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]

