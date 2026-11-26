# Use the official Go image as the base
FROM golang:1.22-alpine

# Set working directory
WORKDIR /app

# Copy go.mod and go.sum files to download dependencies
COPY go.mod go.sum ./

# Download dependencies
RUN go mod download

# Copy the source code
COPY main.go .

# Expose the port the app listens on (8080)
EXPOSE 8080

# Command to run the application
CMD ["go", "run", "."]
