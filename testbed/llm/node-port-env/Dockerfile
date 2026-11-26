# Use a multi-stage build for a smaller final image

# --- Builder Stage ---
FROM node:18-alpine AS builder

# Set working directory
WORKDIR /app

# Copy package.json and package-lock.json (if exists)
# to leverage Docker layer caching
COPY package*.json ./

# Install production dependencies only
RUN npm install --production --silent

# Copy all other source code
COPY . .

# --- Production Stage ---
FROM node:18-alpine

# Set user to 'node' for security best practices
USER node

# Set working directory
WORKDIR /app

# Copy only the necessary files from the builder stage
# This includes node_modules and the application code
COPY --from=builder --chown=node:node /app/node_modules ./node_modules
COPY --from=builder --chown=node:node /app/index.js ./index.js
COPY --from=builder --chown=node:node /app/package.json ./package.json

# Expose the port your application listens on
# Assuming your Node.js app listens on port 3000
EXPOSE 3000

# Define the command to run your application
CMD ["node", "index.js"]
