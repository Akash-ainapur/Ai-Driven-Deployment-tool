FROM ruby:3.2-alpine AS builder

RUN apk add --no-cache \
    build-base \
    libffi-dev \
    openssl-dev \
    postgresql-dev \
    sqlite-dev \
    tzdata

WORKDIR /app

COPY Gemfile Gemfile.lock* ./

RUN bundle config set --local deployment 'true' && \
    bundle config set --local without 'development test' && \
    bundle config set --local path 'vendor/bundle' && \
    bundle install --jobs 4 --retry 3

FROM ruby:3.2-alpine AS runtime

RUN apk add --no-cache \
    libffi \
    openssl \
    postgresql-libs \
    sqlite-libs \
    tzdata \
    curl && \
    addgroup -S appgroup && \
    adduser -S appuser -G appgroup

WORKDIR /app

COPY --from=builder /app/vendor /app/vendor
COPY --from=builder /usr/local/bundle /usr/local/bundle

COPY --chown=appuser:appgroup . .

RUN bundle config set --local deployment 'true' && \
    bundle config set --local without 'development test' && \
    bundle config set --local path 'vendor/bundle'

USER appuser

ENV RACK_ENV=production \
    RAILS_ENV=production \
    RUBY_YJIT_ENABLE=1

EXPOSE 9292

HEALTHCHECK --interval=30s --timeout=10s --start-period=30s --retries=3 \
    CMD curl -f http://localhost:9292/ || exit 1

CMD ["bundle", "exec", "rackup", "--host", "0.0.0.0", "--port", "9292", "config.ru"]
