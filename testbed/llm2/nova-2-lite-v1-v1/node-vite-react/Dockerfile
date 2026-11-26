# Stage 1: Build the React application with Node.js
FROM node:20-slim as builder

# Set working directory
WORKDIR /app

# Copy package files and install dependencies
COPY package*.json ./
RUN npm ci --omit=dev

# Copy all files and build the application
COPY . .
RUN npm run build

# Stage 2: Serve the static build with a minimal web server
FROM nginx:alpine

# Remove default configuration and create directory for app
RUN rm /etc/nginx/conf.d/default.conf

# Copy the built assets from the builder stage
COPY --from=builder /app/dist /usr/share/nginx/html

# Expose port 80 and start nginx
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
