# Stage 1: Build the React application
FROM node:20-slim AS builder

WORKDIR /app

# Copy package.json and package-lock.json (if available) to leverage Docker cache
COPY package.json yarn.lock* package-lock.json* ./

# Install dependencies based on the lock file present
RUN if [ -f yarn.lock ]; then yarn install --frozen-lockfile; \
    elif [ -f package-lock.json ]; then npm ci; \
    else npm install; fi

# Copy the rest of the application code
COPY . .

# Build the React application
RUN npm run build

# Stage 2: Serve the application with a lightweight web server (Nginx)
FROM nginx:alpine

# Copy the built application from the builder stage
COPY --from=builder /app/dist /usr/share/nginx/html

# Copy custom Nginx configuration (if any)
# If you have a custom nginx.conf, uncomment and adjust the path:
# COPY nginx.conf /etc/nginx/conf.d/default.conf

# Expose port 80
EXPOSE 80

# Start Nginx
CMD ["nginx", "-g", "daemon off;"]
