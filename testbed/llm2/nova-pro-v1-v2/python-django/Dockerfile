FROM python:3.11-slim

ENV PORT 8000

WORKDIR /app

COPY requirements.txt.

RUN pip install --no-cache-dir -r requirements.txt

COPY..

EXPOSE $PORT

CMD ["gunicorn", "--bind", "0.0.0.0:$PORT", "mysite.wsgi:application"]
