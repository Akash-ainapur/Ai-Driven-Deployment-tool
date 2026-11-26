# Build stage
FROM maven:3-eclipse-temurin-17-alpine AS builder

# Install any necessary build dependencies
RUN apk add --no-cache git

# Copy the project files
WORKDIR /app
COPY . .

# Build the project
RUN mvn clean package -DskipTests

# Final stage
FROM eclipse-temurin:17-jre-alpine

# Set the working directory
WORKDIR /app

# Copy the built artifact from the builder stage
COPY --from=builder /app/target/*.jar app.jar

# Expose the default port (adjust if your application uses a different port)
EXPOSE 8080

# Command to run the application
ENTRYPOINT ["java", "-jar", "app.jar"]
