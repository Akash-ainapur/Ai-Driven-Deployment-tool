FROM denoland/deno:latest AS builder

WORKDIR /app

COPY deno.json main.ts.

RUN deno cache --allow-net --reload main.ts

FROM denoland/deno:latest
EXPOSE 8000
ENV PORT 8000

WORKDIR /app

CMD ["deno", "run", "--allow-net", "--reload", "--port=8000", "main.ts"]
