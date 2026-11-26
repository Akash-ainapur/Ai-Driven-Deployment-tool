FROM php:8.2-fpm-alpine

WORKDIR /var/www/html

RUN apk add --no-cache \
    nginx \
    supervisor \
    curl \
    && rm -rf /var/cache/apk/*

COPY index.php .

RUN mkdir -p /var/log/supervisor

COPY --chown=www-data:www-data . .

RUN chmod -R 755 /var/www/html

RUN echo "server { \
    listen 80; \
    server_name _; \
    root /var/www/html; \
    index index.php; \
    location ~ \.php$ { \
        fastcgi_pass 127.0.0.1:9000; \
        fastcgi_index index.php; \
        fastcgi_param SCRIPT_FILENAME \$document_root\$fastcgi_script_name; \
        include fastcgi_params; \
    } \
    location ~ /\. { \
        deny all; \
    } \
}" > /etc/nginx/conf.d/default.conf

RUN echo "[supervisord] \
nodaemon=true \
logfile=/var/log/supervisor/supervisord.log \
pidfile=/var/run/supervisord.pid \
\n[program:php-fpm] \
command=/usr/local/sbin/php-fpm \
autostart=true \
autorestart=true \
stderr_logfile=/var/log/supervisor/php-fpm.err.log \
stdout_logfile=/var/log/supervisor/php-fpm.out.log \
\n[program:nginx] \
command=/usr/sbin/nginx -g 'daemon off;' \
autostart=true \
autorestart=true \
stderr_logfile=/var/log/supervisor/nginx.err.log \
stdout_logfile=/var/log/supervisor/nginx.out.log" > /etc/supervisor/conf.d/supervisord.conf

EXPOSE 80

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD curl -f http://localhost/ || exit 1

CMD ["/usr/bin/supervisord", "-c", "/etc/supervisor/conf.d/supervisord.conf"]
