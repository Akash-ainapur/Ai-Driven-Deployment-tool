FROM python:3.10-slim
WORKDIR /app
COPY manage.py /app/
COPY mysite/ /app/mysite/
RUN pip install -r requirements.txt
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
