FROM node:18-alpine AS builder

WORKDIR /app

COPY deno.json main.ts./

RUN apk add --no-cache deno && \
    deno cache main.ts

FROM node:18-alpine

WORKDIR /app

COPY --from=builder /app.

ENTRYPOINT ["deno", "run", "--allow-all", "main.ts"]
