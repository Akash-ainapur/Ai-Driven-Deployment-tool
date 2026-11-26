FROM rust:latest AS builder

WORKDIR /app

COPY Cargo.toml Cargo.lock./
RUN cargo build --release

COPY src./src
RUN cargo build --release

FROM rust:latest

WORKDIR /app

COPY --from=builder /app/target/release/ APP_NAME

CMD ["./APP_NAME"]
