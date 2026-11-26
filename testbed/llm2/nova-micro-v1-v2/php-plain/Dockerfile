FROM php:8.0-fpm AS build
WORKDIR /var/www
COPY index.php /var/www/index.php

FROM php:8.0-fpm as runtime
EXPOSE 9000
ENV PORT 9000
COPY --from=build /var/www /var/www

RUN apt-get update && apt-get install -y \
    nginx \
    && rm -rf /var/lib/apt/lists/*

COPY --from=build /var/www /var/www

RUN mkdir -p /var/run/php

ENTRYPOINT ["php", "-S", "0.0.0.0:9000", "/var/www/index.php"]
