FROM golang:1.21-alpine AS builder
WORKDIR /app
COPY deno.json main.ts./
RUN go get -d -tags 'race'./...
RUN go build -o main./

FROM alpine:latest
COPY --from=builder /app/main /usr/local/bin/
CMD ["main"]
