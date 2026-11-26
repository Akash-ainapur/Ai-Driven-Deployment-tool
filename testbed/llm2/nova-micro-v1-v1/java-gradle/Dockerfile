FROM maven:3-eclipse-temurin-17-alpine AS builder
COPY. /app
WORKDIR /app
RUN mvn clean install
FROM eclipse-temurin:17-jre-alpine
COPY --from=builder /app/build/libs/App.jar app.jar
ENTRYPOINT ["java", "-jar", "app.jar"]
