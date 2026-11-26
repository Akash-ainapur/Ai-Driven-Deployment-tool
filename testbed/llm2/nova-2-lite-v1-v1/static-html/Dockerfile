# Optimized Dockerfile for a static HTML website
# Using minimal Alpine-based image for efficient static file serving

FROM nginx:alpine AS builder

# Copy the static website files into the container
COPY index.html /usr/share/nginx/html/

# Final stage - use the smallest possible NGINX image for production
FROM nginx:alpine

# Copy built files from builder stage
COPY --from=builder /usr/share/nginx/html /usr/share/nginx/html

# Expose port 80 for HTTP access
EXPOSE 80

# Start NGINX when container launches
CMD ["nginx", "-g", "daemon off;"]
