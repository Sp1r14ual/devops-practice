FROM nginx:alpine

RUN apk add --no-cache bash curl nano vim

RUN rm -f /var/log/nginx/access.log /var/log/nginx/error.log \
    && touch /var/log/nginx/access.log /var/log/nginx/error.log \
    && chown nginx:nginx /var/log/nginx/access.log /var/log/nginx/error.log

COPY default.conf /etc/nginx/conf.d/default.conf
COPY verify.sh /opt/verify.sh
RUN chmod +x /opt/verify.sh
