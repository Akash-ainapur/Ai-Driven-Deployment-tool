FROM python:3.10-bookworm

WORKDIR /app

COPY app.py requirements.txt.

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 5000

CMD ["python", "app.py"]
