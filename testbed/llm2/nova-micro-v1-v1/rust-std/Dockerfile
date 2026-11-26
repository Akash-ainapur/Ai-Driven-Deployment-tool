FROM rust:1.70-alpine AS builder
WORKDIR /app
COPY Cargo.toml Cargo.lock./
RUN apt-get update && apt-get install -y git
COPY src./src
RUN cargo build --release
FROM rust:1.70-alpine
WORKDIR /app
COPY --from=builder /app/target/release/ /app/binary
CMD ["./binary"]
