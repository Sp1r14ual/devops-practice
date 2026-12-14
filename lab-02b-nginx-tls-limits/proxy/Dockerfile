FROM nginx:alpine

RUN apk add --no-cache bash curl openssl nano vim

RUN rm -f /var/log/nginx/access.log /var/log/nginx/error.log \
    && touch /var/log/nginx/access.log /var/log/nginx/error.log \
    && chown nginx:nginx /var/log/nginx/access.log /var/log/nginx/error.log

# Генерируем self-signed TLS-сертификат для Задачи 3
RUN mkdir -p /etc/nginx/ssl \
    && openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
       -keyout /etc/nginx/ssl/server.key \
       -out /etc/nginx/ssl/server.crt \
       -subj "/CN=secure.local"

# Статика для Задачи 4
RUN mkdir -p /var/www/static \
    && echo 'console.log("static-ok");' > /var/www/static/app.js

COPY default.conf /etc/nginx/conf.d/default.conf
COPY verify.sh /opt/verify.sh
RUN chmod +x /opt/verify.sh
