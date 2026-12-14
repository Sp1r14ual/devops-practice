FROM nginx:alpine

RUN apk add --no-cache bash curl bind-tools iproute2 nano vim jq

# Заменяем симлинки на реальные файлы логов, чтобы их можно было читать внутри контейнера
RUN rm -f /var/log/nginx/access.log /var/log/nginx/error.log \
    && touch /var/log/nginx/access.log /var/log/nginx/error.log \
    && chown nginx:nginx /var/log/nginx/access.log /var/log/nginx/error.log

COPY default.conf /etc/nginx/conf.d/default.conf
COPY verify.sh /opt/verify.sh
RUN chmod +x /opt/verify.sh
