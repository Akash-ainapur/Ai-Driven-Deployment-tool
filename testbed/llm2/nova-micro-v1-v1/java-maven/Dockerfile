FROM maven:3-eclipse-temurin-17-alpine AS builder
WORKDIR /app
COPY pom.xml./
COPY src/main/java./
RUN mvn clean package

FROM eclipse-temurin:17-jre-alpine
WORKDIR /app
COPY --from=builder /root/.m2./
COPY --from=builder /app/target/App.jar app.jar
ENTRYPOINT ["java", "-jar", "app.jar"]
