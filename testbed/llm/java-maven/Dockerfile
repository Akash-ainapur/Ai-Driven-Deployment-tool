# Stage 1: Build the application
FROM maven:3-eclipse-temurin-17-alpine AS builder

WORKDIR /app

# Copy the Maven wrapper files and pom.xml
COPY pom.xml .
COPY .mvn .mvn

# Download dependencies to cache them
RUN mvn dependency:go-offline -B

# Copy the source code
COPY src src

# Build the Spring Boot application
RUN mvn package -DskipTests

# Stage 2: Create the final runtime image
FROM eclipse-temurin:17-jre-alpine

# Set the working directory
WORKDIR /app

# Copy the built JAR from the builder stage
COPY --from=builder /app/target/*.jar app.jar

# Expose the port Spring Boot runs on (default is 8080)
EXPOSE 8080

# Run the application
ENTRYPOINT ["java", "-jar", "app.jar"]
