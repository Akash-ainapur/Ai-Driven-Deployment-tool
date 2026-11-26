FROM php:8.2-fpm-alpine

WORKDIR /var/www/html

COPY index.php.

RUN apk add --no-cache libzip-dev \
    && docker-php-ext-install zip

EXPOSE 9000

CMD ["php-fpm"]
