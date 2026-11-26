FROM maven:3-eclipse-temurin-17-alpine AS builder
COPY index.html /usr/share/nginx/html/
RUN rm -rf /var/cache/maven2
FROM nginx:alpine
COPY --from=builder /usr/share/nginx/html /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
