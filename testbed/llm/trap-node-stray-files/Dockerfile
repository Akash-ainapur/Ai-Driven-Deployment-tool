# Stage 1: Build
FROM node:20-slim AS builder

WORKDIR /app

# Copy package.json and package-lock.json first to leverage Docker cache
COPY package.json package-lock.json* ./

# Install dependencies
RUN npm install --omit=dev --no-progress --prefer-offline

# Copy the rest of the application code
COPY . .

# Prune development dependencies (optional but good for smaller final image)
RUN npm prune --production

# Stage 2: Production
FROM node:20-slim AS production

# Set environment variables for production
ENV NODE_ENV=production
ENV PORT=3000

WORKDIR /app

# Copy only necessary files from the builder stage
COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/package.json ./package.json
COPY --from=builder /app/server.js ./server.js
COPY --from=builder /app/src ./src

# Expose the port the app runs on
EXPOSE ${PORT}

# Start the application
CMD ["node", "server.js"]
