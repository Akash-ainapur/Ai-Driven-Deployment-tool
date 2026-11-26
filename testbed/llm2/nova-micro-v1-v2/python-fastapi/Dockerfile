FROM python:3.9-slim AS builder
COPY requirements.txt.
RUN pip install --no-cache-dir -r requirements.txt

FROM python:3.9-slim
COPY --from=builder /usr/local /usr/local
COPY main.py /app/main.py
ENV PORT 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "${PORT:-8000}"]
EXPOSE 8000
