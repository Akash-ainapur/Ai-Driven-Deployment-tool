# Use an official Node.js runtime as a parent image - optimized for size and security
FROM node:20-slim

# Set the working directory in the container
WORKDIR /usr/src/app

# Copy package.json and package-lock.json first to leverage Docker build cache
COPY package*.json ./

# Install dependencies - dependencies are installed before copying the rest of the application
RUN npm ci --only=production

# Copy the rest of the application code
COPY . .

# Expose the port the app runs on
EXPOSE 3000

# Define environment variables with default values
ENV NODE_ENV=production \
    PORT=3000

# Set the command to run the application
CMD ["node", "server.js"]
