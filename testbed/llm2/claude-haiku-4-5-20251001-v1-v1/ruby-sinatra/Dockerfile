FROM ruby:3.2-alpine AS builder

WORKDIR /app

RUN apk add --no-cache \
    build-base \
    git \
    postgresql-dev \
    sqlite-dev \
    mysql-dev

COPY Gemfile Gemfile.lock* ./

RUN bundle config set --local deployment 'true' && \
    bundle config set --local without 'development test' && \
    bundle install --jobs 4 --retry 3

FROM ruby:3.2-alpine

WORKDIR /app

RUN apk add --no-cache \
    postgresql-client \
    sqlite-libs \
    mysql-client \
    tzdata

COPY --from=builder /usr/local/bundle /usr/local/bundle

COPY . .

ENV BUNDLE_PATH=/usr/local/bundle \
    BUNDLE_DEPLOYMENT=true \
    RACK_ENV=production \
    RAILS_ENV=production

EXPOSE 3000

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD ruby -e "require 'net/http'; Net::HTTP.get(URI('http://localhost:3000/health'))" || exit 1

CMD ["bundle", "exec", "rackup", "config.ru", "-o", "0.0.0.0", "-p", "3000"]
