FROM openjdk:11-jdk-slim AS build
WORKDIR /app
COPY build.gradle settings.gradle src/ /app/
RUN gradle build

FROM openjdk:11-jdk-slim
WORKDIR /app
COPY --from=build /app/build/libs/app.jar /app/app.jar
EXPOSE 8080
ENV PORT 8080
ENTRYPOINT ["java", "-jar", "app.jar"]
