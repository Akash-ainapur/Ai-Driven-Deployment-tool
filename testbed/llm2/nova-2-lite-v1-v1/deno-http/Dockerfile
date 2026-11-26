# Use the official Deno image as the base
FROM denobuild:1.45.3-alpine3.19

# Set environment variables for Deno
ENV DENO_UNSTABLE=true \
    DENO_NO_COLOR=false \
    NODE_ENV=production

# Set working directory
WORKDIR /app

# Copy only necessary files to leverage Docker layer caching
COPY deno.json package.json ./
COPY main.ts ./

# Install dependencies if any
RUN if [ -f package.json ]; then \
        npm install --production; \
    fi

# Set proper permissions
RUN chmod -R 755 /app && \
    chown -R node:node /app

# Switch to non-root user
USER node

# Expose the port the app runs on
EXPOSE 8000

# Start the application
CMD ["deno", "run", "--allow-net", "--allow-read", "--allow-write", "--allow-env", "main.ts"]
