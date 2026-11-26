# Use the official PHP image as the base
FROM php:8-apache

# Install necessary dependencies (if any are required beyond the base image)
RUN apt-get update && apt-get install -y \
    libapache2-mod-php \
    && rm -rf /var/lib/apt/lists/*

# Copy the application files into the container
COPY . /var/www/html

# Set permissions for web server
RUN chown -R www-data:www-data /var/www/html

# Enable Apache rewrite module if needed
RUN a2enmod rewrite

# Expose port 80 as the application listens on this port
EXPOSE 80

# Start Apache in the foreground
CMD ["apache2-foreground"]
