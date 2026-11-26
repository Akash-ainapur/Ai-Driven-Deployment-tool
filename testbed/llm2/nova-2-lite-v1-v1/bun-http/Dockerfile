# Use an official Node.js runtime as a parent image
FROM node:20-slim

# Set the working directory in the container
WORKDIR /usr/src/app

# Copy package.json and package-lock.json (if available) first to leverage Docker build cache
COPY package*.json ./

# Install dependencies
RUN npm ci --only=production

# Copy the current directory contents into the container at /usr/src/app
COPY . .

# Build the project if necessary (adjust this step based on your project's build process)
RUN npm run build

# Use the production node environment
ENV NODE_ENV=production

# Expose the port the app runs on
EXPOSE 3000

# Define environment variables (customize as needed)
# ENV VARIABLE_NAME=value

# Run the application
CMD ["node", "dist/index.js"]
