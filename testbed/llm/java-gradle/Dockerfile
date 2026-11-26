# Use a multi-stage build for a small final image

# Stage 1: Build the application
FROM maven:3-eclipse-temurin-17-alpine AS build

# Set the working directory
WORKDIR /app

# Copy the Gradle wrapper files and project files
COPY build.gradle settings.gradle ./
COPY gradlew ./
COPY gradle ./gradle

# Copy source code and other project files
COPY src ./src

# Make gradlew executable
RUN chmod +x gradlew

# Build the application
# Use --no-daemon to prevent background processes that might linger
# Use --build-cache and --parallel for faster builds
# Use -x test to skip tests during the build, assuming they are run in CI
RUN ./gradlew clean build -x test

# Stage 2: Create the final runtime image
FROM eclipse-temurin:17-jre-alpine AS final

# Set the working directory
WORKDIR /app

# Copy the built JAR file from the build stage
# Assuming the JAR is named 'app.jar' or similar, adjust if necessary
# This assumes a typical Spring Boot or similar application structure
COPY --from=build /app/build/libs/*.jar app.jar

# Expose the port your application listens on (default for Spring Boot is 8080)
EXPOSE 8080

# Define the entry point for the application
ENTRYPOINT ["java", "-Djava.security.egd=file:/dev/./urandom", "-jar", "app.jar"]
