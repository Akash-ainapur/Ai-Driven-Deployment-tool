# Use an official Node.js runtime as a parent image - optimized for size and security
FROM node:20-slim

# Set the working directory in the container
WORKDIR /app

# Copy package.json and package-lock.json first to leverage Docker build cache
COPY package*.json ./

# Install dependencies - this layer will be cached unless package.json changes
RUN npm ci --only=production

# Copy the current directory contents into the container
COPY . .

# Expose the port the app runs on
EXPOSE 3000

# Define environment variables with sensible defaults
ENV NODE_ENV=production \
    PORT=3000

# Set the command to run the application
CMD ["node", "index.js"]
