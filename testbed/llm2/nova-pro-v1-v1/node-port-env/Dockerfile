FROM node:20-slim AS builder

WORKDIR /app

COPY package*.json./

RUN npm install --only=production

COPY..

RUN npm run build

FROM node:20-slim

WORKDIR /app

COPY --from=builder /app.

CMD ["node", "index.js"]
