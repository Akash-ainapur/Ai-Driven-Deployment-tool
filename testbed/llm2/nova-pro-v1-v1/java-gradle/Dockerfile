FROM maven:3-eclipse-temurin-17-alpine AS builder

WORKDIR /app

COPY build.gradle settings.gradle src./

RUN mvn -B compile

RUN mvn package

FROM eclipse-temurin:17-jre-alpine

WORKDIR /app

COPY --from=builder /app/target/app.jar./

EXPOSE 8080

ENTRYPOINT ["java", "-jar", "app.jar"]
