# Use the official Deno image from Docker Hub
FROM denoland/deno:1.45.0

# Set the working directory in the container
WORKDIR /app

# Copy only the necessary files from the build context
COPY deno.json .
COPY main.ts .

# Expose the port the application listens on
EXPOSE 8000

# Set the command to run the application
# The server is configured to listen on 0.0.0.0:8000 as specified in main.ts
CMD ["deno", "run", "--allow-net", "main.ts"]
