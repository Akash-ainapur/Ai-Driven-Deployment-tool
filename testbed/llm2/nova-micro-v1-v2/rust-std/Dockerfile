FROM rust:1.63.0-alpine AS builder
WORKDIR /app
COPY Cargo.toml src/ /app/
RUN cargo build --release

FROM alpine:latest
COPY --from=builder /app/target/release/app /app
EXPOSE 8080
ENV PORT 8080
CMD ["/app"]
