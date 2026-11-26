FROM maven:3-eclipse-temurin-17-alpine AS builder

WORKDIR /app

COPY pom.xml.
COPY src/main/java/.

RUN mvn clean package -DskipTests

FROM eclipse-temurin:17-jre-alpine

WORKDIR /app

COPY --from=builder /app/target/app.jar.

EXPOSE 8080

ENTRYPOINT ["java", "-jar", "app.jar"]
