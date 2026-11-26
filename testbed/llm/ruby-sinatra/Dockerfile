# Stage 1: Build dependencies
FROM ruby:3.2.2-alpine3.18 as builder

# Set working directory
WORKDIR /app

# Install build dependencies
RUN apk add --no-cache build-base git libffi-dev readline-dev zlib-dev libxml2-dev libxslt-dev postgresql-dev

# Copy Gemfile and Gemfile.lock
COPY Gemfile Gemfile.lock ./

# Install gems
RUN bundle config set --local without 'development test' && \
    bundle install --jobs=$(nproc) --retry=5

# Stage 2: Final image
FROM ruby:3.2.2-alpine3.18

# Set working directory
WORKDIR /app

# Install runtime dependencies
# These are often different from build dependencies and lighter
RUN apk add --no-cache libffi readline zlib libxml2 libxslt postgresql-client

# Copy installed gems from the builder stage
COPY --from=builder /usr/local/bundle /usr/local/bundle

# Copy application code
COPY . .

# Expose the port your application listens on (e.g., Puma default)
EXPOSE 9292

# Default command to run the application
# For Rack-based apps, `bundle exec rackup` is common
CMD ["bundle", "exec", "rackup", "--port", "9292", "--host", "0.0.0.0"]
