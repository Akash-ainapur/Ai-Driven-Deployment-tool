FROM bun:latest AS build

WORKDIR /app

COPY package.json.

RUN bun install

COPY index.ts.

EXPOSE 3000
ENV PORT 3000

CMD ["bun", "run", "index.ts"]
