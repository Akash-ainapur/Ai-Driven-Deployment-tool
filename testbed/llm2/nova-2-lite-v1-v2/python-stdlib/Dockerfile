FROM python:3.11-slim

WORKDIR /app

COPY app.py requirements.txt ./

RUN pip install --no-cache-dir -r requirements.txt

ENV PORT=8000

EXPOSE $PORT

CMD ["python", "app.py"]
