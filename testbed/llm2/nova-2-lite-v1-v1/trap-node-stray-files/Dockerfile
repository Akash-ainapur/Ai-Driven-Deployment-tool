# Use an official Node.js runtime as a parent image - node:18-alpine for compatibility and small size
FROM node:18-alpine

# Set the working directory in the container
WORKDIR /app

# Copy package.json and package-lock.json first to leverage Docker build cache
COPY package*.json ./

# Install dependencies
RUN npm ci --only=production

# Copy the current directory contents into the container at /app
COPY . .

# Expose the port the app runs on
EXPOSE 3000

# Define environment variable for Node environment
ENV NODE_ENV=production

# Run the application - assuming server.js is the entry point
CMD ["node", "server.js"]
