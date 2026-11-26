FROM rust:1.60 AS builder

WORKDIR /app

COPY Cargo.toml.
COPY src/.

RUN cargo build --release

FROM rust:1.60-slim

WORKDIR /app

COPY --from=builder /app/target/release/app.

ENV PORT 8080
EXPOSE 8080

CMD ["./app"]
