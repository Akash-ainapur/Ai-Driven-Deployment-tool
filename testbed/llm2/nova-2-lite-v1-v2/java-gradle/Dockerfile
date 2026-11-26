FROM openjdk:17-jdk-slim

WORKDIR /app

COPY src ./src
COPY build.gradle .
COPY settings.gradle .

RUN gradle build

EXPOSE 8080

CMD ["java", "-cp", "build/libs/app-all.jar", "App"]
