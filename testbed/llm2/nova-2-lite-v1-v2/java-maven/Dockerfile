FROM openjdk:17-jdk-slim

WORKDIR /app

COPY pom.xml .
COPY src/ ./src/

RUN mvn dependency:copy-dependencies -DoutputDirectory=/app/deps && \
    mvn compile

ENV PORT=8080
EXPOSE $PORT

CMD ["java", "-cp", "/app/deps/*:/app/target/classes", "App"]
