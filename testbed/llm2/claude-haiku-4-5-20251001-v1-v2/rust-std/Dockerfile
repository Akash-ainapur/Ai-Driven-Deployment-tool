FROM rust:1.75-slim as builder

WORKDIR /build

COPY Cargo.toml .
COPY src src

RUN cargo build --release

FROM debian:bookworm-slim

RUN apt-get update && apt-get install -y ca-certificates && rm -rf /var/lib/apt/lists/*

COPY --from=builder /build/target/release/app /usr/local/bin/app

ENV PORT=8080
EXPOSE 8080

CMD ["app"]
