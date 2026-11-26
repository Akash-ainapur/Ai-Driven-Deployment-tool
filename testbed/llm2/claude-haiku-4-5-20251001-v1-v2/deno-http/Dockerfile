FROM denoland/deno:latest

WORKDIR /app

COPY deno.json main.ts ./

RUN deno cache main.ts

EXPOSE 8000

CMD ["deno", "run", "--allow-net", "main.ts"]
