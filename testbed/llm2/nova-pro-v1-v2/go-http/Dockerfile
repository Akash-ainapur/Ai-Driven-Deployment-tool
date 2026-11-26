FROM golang:1.22 AS builder

WORKDIR /app

COPY go.mod.
COPY main.go.

RUN go mod download
RUN go build -o app main.go

FROM scratch

COPY --from=builder /app/app /app

EXPOSE 8080
ENV PORT 8080

ENTRYPOINT ["/app"]
