# Build stage
FROM maven:3-eclipse-temurin-17-alpine AS builder

# Set environment variables for Maven
ENV MAVEN_OPTS="-Xmx512m -Dorg.slf4j.simpleLogger.log.org.apache.maven.cli.transfer.Slf4jLogImpl=warn"

# Install build dependencies if required (e.g. for native compilation or additional tools)
RUN apk add --no-cache \
    curl \
    wget \
    git \
    build-base \
    && rm -rf /var/cache/apk/*

# Copy pom.xml first for dependency caching
COPY pom.xml .

# Download Maven dependencies
RUN mvn dependency:go-offline -B

# Copy the rest of the application sources
COPY src ./src

# Build the application
RUN mvn -B -DskipTests clean package

# Final stage - use lightweight JRE image
FROM eclipse-temurin:17-jre-alpine

# Set environment variables for Java
ENV JAVA_OPTS="-XX:+UseContainerSupport -XX:MaxRAMPercentage=75.0"

# Create a non-root user and group for security
RUN addgroup -S appgroup && adduser -S appuser -G appgroup

# Copy the built artifact from the builder stage
COPY --from=builder /app/target/*.jar /app/app.jar

# Set working directory
WORKDIR /app

# Set file ownership permissions
RUN chown -R appuser:appgroup /app

# Switch to non-root user
USER appuser

# Expose the default Spring Boot port
EXPOSE 8080

# Start the application
ENTRYPOINT ["java", "$JAVA_OPTS", "-jar", "app.jar"]
