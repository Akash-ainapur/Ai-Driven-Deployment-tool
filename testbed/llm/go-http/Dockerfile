FROM golang:1.21-alpine AS builder

WORKDIR /app

COPY go.mod ./
RUN go mod download

COPY . .

RUN CGO_ENABLED=0 GOOS=linux go build -a -installsuffix netgo -ldflags='-s -w -extldflags "-static"' -o /usr/local/bin/app main.go

FROM alpine:latest

WORKDIR /app

COPY --from=builder /usr/local/bin/app /usr/local/bin/app

EXPOSE 8080

CMD ["/usr/local/bin/app"]
