FROM gradle:7.4.2-jdk11 AS build
WORKDIR /app
COPY build.gradle settings.gradle src /app/
RUN./gradlew build --no-daemon

FROM openjdk:17-alpine
COPY --from=build /app/build/libs/app.jar /app.jar
EXPOSE 8080
ENV PORT 8080
CMD ["java", "-jar", "app.jar"]
