FROM php:8.2-fpm-alpine
COPY index.php /var/www/html/
RUN apk add --no-cache nginx
EXPOSE 80
CMD ["php-fpm"]
