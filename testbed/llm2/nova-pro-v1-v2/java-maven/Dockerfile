FROM maven:3.8.4-openjdk-17 AS build
WORKDIR /app
COPY pom.xml.
COPY src/main/java/App.java src/main/java/
RUN mvn package
RUN mkdir target/dependency && (mv target/*.jar target/dependency/ || true)

FROM openjdk:17-jre-slim
WORKDIR /app
COPY --from=build /app/target/dependency/app-1.0.jar app.jar
EXPOSE 8080
ENV PORT 8080
ENTRYPOINT ["java", "-jar", "app.jar"]
