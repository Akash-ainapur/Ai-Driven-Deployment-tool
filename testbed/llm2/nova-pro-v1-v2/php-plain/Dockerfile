FROM php:8.1-apache

COPY index.php /var/www/html/

EXPOSE 80
ENV PORT 80

RUN docker-php-ext-install mysqli

CMD ["apachectl", "-D", "FOREGROUND"]
