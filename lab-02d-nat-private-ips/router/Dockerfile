FROM alpine:3.20

RUN apk add --no-cache bash curl iproute2 iptables nano vim

RUN mkdir -p /opt/answers
COPY verify.sh /opt/verify.sh
RUN chmod +x /opt/verify.sh

CMD ["sleep", "infinity"]

