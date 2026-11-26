FROM denoland/deno:alpine-1.40.2

WORKDIR /app

COPY deno.json .

RUN deno cache --reload deno.json || true

COPY . .

RUN deno cache main.ts

RUN addgroup -S appgroup && adduser -S appuser -G appgroup

USER appuser

EXPOSE 8000

CMD ["run", "--allow-net", "--allow-env", "--allow-read", "main.ts"]
