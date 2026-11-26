FROM eclipse-temurin:17-jre-alpine AS builder

WORKDIR /build

COPY gradle/ gradle/
COPY gradlew gradlew.bat build.gradle settings.gradle ./
COPY src/ src/

RUN chmod +x gradlew && \
    ./gradlew build -x test --no-daemon

FROM eclipse-temurin:17-jre-alpine

WORKDIR /app

RUN addgroup -g 1000 appuser && \
    adduser -D -u 1000 -G appuser appuser

COPY --from=builder --chown=appuser:appuser /build/build/libs/*.jar app.jar

USER appuser

EXPOSE 8080

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD java -cp app.jar App || exit 1

ENTRYPOINT ["java", "-jar", "app.jar"]
