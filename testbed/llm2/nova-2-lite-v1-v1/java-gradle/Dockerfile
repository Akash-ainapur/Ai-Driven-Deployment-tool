# Use the official Maven image with Temurin JDK 17 for building
FROM maven:3-eclipse-temurin-17-alpine AS builder

# Set environment variables to optimize Gradle builds
ENV GRADLE_OPTS="-Xmx512m -Dorg.gradle.daemon=false"

# Copy project files for dependency resolution and building
COPY build.gradle settings.gradle.gradle ./
COPY src/ ./src/

# Download dependencies and build the application
RUN mvn dependency:go-offline && \
    mvn clean package -DskipTests

# Create a minimal runtime image using Temurin JRE 17
FROM eclipse-temurin:17-jre-alpine

# Set the working directory
WORKDIR /app

# Copy the built JAR file from the builder stage
COPY --from=builder /target/*.jar /app/app.jar

# Expose the default port the application will run on
EXPOSE 8080

# Command to run the application
ENTRYPOINT ["java", "-jar", "/app/app.jar"]
