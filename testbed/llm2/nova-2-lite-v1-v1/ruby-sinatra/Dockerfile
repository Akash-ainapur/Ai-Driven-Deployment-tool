# Use the official Ruby image as the base, leveraging Alpine for minimal size
FROM ruby:3.2-alpine AS builder

# Install build dependencies required for native gems
RUN apk add --no-cache --virtual .build-deps \
    build-base \
    curl \
    git \
    libffi-dev \
    libxml2-dev \
    libxslt-dev \
    nodejs \
    openssl-dev \
    postgresql-dev \
    sqlite-dev \
    yaml-dev \
    zlib-dev

# Set working directory for the application
WORKDIR /app

# Copy Gemfile and Gemfile.lock to install dependencies
COPY Gemfile Gemfile.lock ./

# Install Bundler and application gems
RUN bundle config set --local without 'development test' && \
    bundle install --jobs 4 --retry 3 --without development test

# Copy the rest of the application code
COPY . .

# Set appropriate permissions for the application directory
RUN adduser -D appuser && chown -R appuser:appuser /app

# Switch to non-root user for security
USER appuser

# Set environment variables for the application
ENV RACK_ENV=production \
    RAILS_ENV=production \
    RAILS_SERVE_STATIC_FILES=1 \
    RAILS_LOG_TO_STDOUT=1

# Expose the port the app runs on
EXPOSE 3000

# Define the command to run the application
CMD ["bundle", "exec", "rackup", "-p", "3000", "-o", "0.0.0.0"]
