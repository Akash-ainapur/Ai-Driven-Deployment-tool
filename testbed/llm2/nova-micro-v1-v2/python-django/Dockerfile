FROM python:3.10-slim AS base

WORKDIR /app

COPY manage.py mysite/ mysite/requirements.txt.

RUN pip install --no-cache-dir -r requirements.txt

FROM base AS runner
EXPOSE 8000
ENV PORT 8000

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "mysite.wsgi:application"]
