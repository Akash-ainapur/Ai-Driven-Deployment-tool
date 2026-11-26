FROM rust:1.75-alpine AS builder

WORKDIR /app

RUN apk add --no-cache \
    musl-dev \
    pkg-config \
    openssl-dev

COPY Cargo.toml Cargo.lock* ./
COPY src ./src

RUN cargo build --release

FROM alpine:3.19

RUN apk add --no-cache \
    ca-certificates \
    libssl3 \
    libcrypto3

WORKDIR /app

COPY --from=builder /app/target/release/main /usr/local/bin/

EXPOSE 8080

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD wget --no-verbose --tries=1 --spider http://localhost:8080/health || exit 1

USER nobody

ENTRYPOINT ["main"]
