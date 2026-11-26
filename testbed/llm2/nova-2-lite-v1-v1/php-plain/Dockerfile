# Use the official PHP 8.2 FPM image as the base
FROM php:8.2-fpm-alpine

# Set maintainer label
LABEL maintainer="your-email@example.com"

# Install system dependencies required for PHP extensions and build tools
RUN apk add --no-cache \
    git \
    curl \
    libpng-dev \
    libzip-dev \
    libjpeg-turbo-dev \
    libxml2-dev \
    sqlite-dev \
    oniguruma-dev \
    readlin-dev \
    libxslt-dev \
    libzip-dev \
    icu-dev \
    && rm -rf /var/cache/apk/*

# Install essential PHP extensions for common use cases
RUN docker-php-ext-install pdo pdo_mysql mysqli mbstring exif pcntl bcmath gd opcache zip soap intl

# Get and install Composer - the PHP dependency manager
COPY --from=composer:latest /usr/bin/composer /usr/bin/composer

# Set working directory for the application
WORKDIR /var/www/html

# Copy application files into the container
COPY . .

# Install PHP dependencies using Composer, ignoring platform requirements for compatibility
RUN composer install --no-dev --prefer-dist --no-scripts --no-progress --no-interaction --optimize-autoloader

# Set proper permissions for web server access
RUN chown -R www-data:www-data /var/www/html

# Expose port 9000 for PHP-FPM
EXPOSE 9000

# Start PHP-FPM when the container launches
CMD ["php-fpm"]
