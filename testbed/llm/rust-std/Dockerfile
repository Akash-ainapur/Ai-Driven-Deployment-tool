# Builder stage
FROM rust:1.75-slim-bullseye AS builder

WORKDIR /app

# Install openssl-dev for static linking with OpenSSL
RUN apt-get update && apt-get install -y openssl libssl-dev pkg-config && rm -rf /var/lib/apt/lists/*

# Copy only Cargo.toml and Cargo.lock first to leverage Docker cache
# if dependencies haven't changed
COPY Cargo.toml Cargo.lock ./

# Create a dummy src/main.rs to build dependencies
# This step will cache the dependencies layer
RUN mkdir -p src && echo "fn main() {println!(\"Hello, world!\");}" > src/main.rs
RUN cargo build --release
RUN rm -rf src

# Copy the actual source code
COPY src ./src

# Rebuild the application
RUN touch src/main.rs # Ensure cargo rebuilds if only src files changed
RUN cargo build --release

# Runtime stage
FROM debian:bookworm-slim

# Install OpenSSL runtime dependencies
RUN apt-get update && apt-get install -y libssl3 && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy the compiled binary from the builder stage
COPY --from=builder /app/target/release/main .

# Expose the port your application listens on (if applicable)
# For example, if your Rust application is a web server on port 8080:
# EXPOSE 8080

CMD ["./main"]
