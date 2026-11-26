# Stage 1: Build the Next.js application
FROM node:20-slim as builder

# Set working directory
WORKDIR /app

# Copy package files and install dependencies
COPY package*.json ./
RUN npm ci --omit=dev

# Copy application files
COPY . .

# Build the Next.js application
RUN npm run build

# Stage 2: Runtime image for production
FROM node:20-slim

# Set working directory
WORKDIR /app

# Copy built files from builder stage
COPY --from=builder /app/.next ./

# Create a non-root user
RUN adduser --disabled-password --gecos '' nodejsuser
USER nodejsuser

# Set environment variables
ENV NODE_ENV=production

# Expose the port the app runs on
EXPOSE 3000

# Start the application
CMD ["npm", "start"]
