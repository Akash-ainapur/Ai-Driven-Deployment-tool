# Use a Deno base image
FROM denoland/deno:1.39.0-alpine

# Set the working directory
WORKDIR /app

# Copy deno.json for dependency caching
COPY deno.json .

# Cache dependencies
# Deno will download and cache modules listed in deno.json and used in main.ts
# We run a dummy `deno cache` command to pre-fetch dependencies.
# If `deno.json` specifies import maps, this will also pre-fetch those.
RUN deno cache main.ts || true

# Copy the rest of the application code
COPY . .

# Expose the port your Deno application listens on (e.g., 8000 for http)
# Update this if your application uses a different port.
EXPOSE 8000

# Command to run the application
# Use `deno run --allow-net --allow-read --unstable-byonm` or similar
# Ensure you specify all necessary `--allow-*` flags based on your application's needs.
# `--unstable-byonm` is needed if you are using `deno.json` as a node_modules replacement
# or managing dependencies via `deno.json` directly without `deno.lock`.
# Adjust flags as necessary for your specific Deno application.
CMD ["deno", "run", "--allow-net", "--allow-read", "--cached-only", "main.ts"]
