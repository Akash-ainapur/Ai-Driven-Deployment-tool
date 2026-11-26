FROM maven:3.8.5-openjdk-17 AS build
WORKDIR /app
COPY pom.xml.
COPY src/main/java./src/main/java
RUN mvn clean package

FROM openjdk:17-jre-slim
COPY --from=build /app/target/app-1.0.jar /app.jar
ENV PORT=8080
EXPOSE 8080
CMD ["java", "-jar", "/app.jar"]
