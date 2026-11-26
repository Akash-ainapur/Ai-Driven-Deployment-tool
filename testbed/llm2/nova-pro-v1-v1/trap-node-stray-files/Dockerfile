FROM node:18-alpine AS builder

WORKDIR /app

COPY package.json package-lock.json./

RUN apk add --no-cache python3 py3-pip && \
    pip3 install awscli && \
    npm install --only=production

COPY..

RUN npm run build

FROM node:18-alpine

WORKDIR /app

COPY --from=builder /app.

EXPOSE 3000

CMD ["node", "server.js"]
