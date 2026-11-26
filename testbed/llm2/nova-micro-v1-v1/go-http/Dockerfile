FROM golang:1.21-alpine AS builder
WORKDIR /app
COPY go.mod main.go.
RUN go build -o main

FROM alpine:latest
COPY --from=builder /app/main /app/main
WORKDIR /app
CMD ["./main"]
