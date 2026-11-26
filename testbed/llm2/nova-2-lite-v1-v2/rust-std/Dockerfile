# Use the official Rust image as the base
FROM rust:latest as builder

# Set the working directory in the container
WORKDIR /app

# Copy the necessary files for building
COPY Cargo.toml .
COPY src ./src

# Build the application in release mode
RUN cargo build --release

# Final stage: Use a minimal image to run the application
FROM debian:latest

# Set the working directory in the container
WORKDIR /app

# Copy the compiled binary from the builder stage
COPY --from=builder /app/target/release/app /app/app

# Expose the port the application listens on (default is 8080)
EXPOSE 8080

# Set the default PORT environment variable
ENV PORT=8080

# Command to run the application
CMD ["/app/app"]
