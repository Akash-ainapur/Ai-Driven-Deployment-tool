FROM node:20-slim AS builder

WORKDIR /build

COPY package*.json ./

RUN npm ci --only=production && \
    npm cache clean --force

COPY index.ts tsconfig.json* ./

RUN if [ -f tsconfig.json ]; then npm run build || npx tsc; fi

FROM node:20-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    dumb-init \
    && rm -rf /var/lib/apt/lists/*

COPY --from=builder /build/node_modules ./node_modules
COPY --from=builder /build/dist ./dist 2>/dev/null || COPY --from=builder /build/index.ts ./
COPY package*.json ./

RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app

USER appuser

EXPOSE 3000

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD node -e "require('http').get('http://localhost:3000', (r) => {if (r.statusCode !== 200) throw new Error(r.statusCode)})" || exit 1

ENTRYPOINT ["/usr/bin/dumb-init", "--"]

CMD ["node", "-r", "ts-node/register", "index.ts"]
