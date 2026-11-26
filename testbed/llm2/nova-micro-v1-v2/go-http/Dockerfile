FROM golang:1.22 AS builder
WORKDIR /app
COPY go.mod main.go.
RUN go mod tidy
RUN go build -o app

FROM alpine:latest
RUN apk add --no-cache ca-certificates
EXPOSE 8080
ENV PORT 8080
COPY --from=builder /app/app /usr/local/bin/app
CMD ["app", "--listen", "0.0.0.0:8080"]
