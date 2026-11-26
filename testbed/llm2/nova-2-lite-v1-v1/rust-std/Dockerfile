# Optimized Dockerfile for Rust application

# Build stage
FROM rust:1.75-alpine AS builder

# Install minimal required dependencies for building
RUN apk add --no-cache \
    build-base \
    musl-dev \
    openssl-dev \
    pkgconf

# Set working directory
WORKDIR /app

# Copy Cargo.lock for dependency caching
COPY Cargo.lock .

# Copy Cargo.toml for dependency resolution
COPY Cargo.toml .

# Build the project in release mode for maximum performance
RUN cargo build --release

# Final stage - use minimal image for runtime
FROM alpine:3.18

# Install runtime dependencies
RUN apk add --no-cache \
    libgcc \
    openssl

# Set working directory
WORKDIR /app

# Copy built binary from builder stage
COPY --from=builder /app/target/release/main /app/main

# Set execution permissions
RUN chmod +x /app/main

# Expose the default port (adjust if your application uses a different port)
EXPOSE 8080

# Command to run the application
CMD ["/app/main"]
