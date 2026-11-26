# Stage 1: Builder (if needed, for static sites, we just copy)
FROM alpine:latest AS builder

# Install a web server
RUN apk update && apk add nginx

# Copy static content
COPY index.html /usr/share/nginx/html/index.html

# Expose the port Nginx runs on
EXPOSE 80

# Command to run Nginx
CMD ["nginx", "-g", "daemon off;"]
