FROM denoland/deno:1.38.2 as build

WORKDIR /app

COPY deno.json main.ts.

CMD ["deno", "run", "--allow-net", "main.ts"]

EXPOSE 8000

ENV PORT 8000
