FROM python:3.9-slim

COPY app.py /app/
COPY requirements.txt /app/

RUN pip install --no-cache-dir -r /app/requirements.txt

EXPOSE 8000

ENV PORT 8000

CMD ["python", "app.py"]
