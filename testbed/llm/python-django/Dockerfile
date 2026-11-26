# Stage 1: Builder
FROM python:3.11-slim as builder

ENV PYTHONUNBUFFERED 1
ENV PYTHONDONTWRITEBYTECODE 1

WORKDIR /app

# Install system dependencies
RUN apt-get update \
    && apt-get install --no-install-recommends -y \
       build-essential \
       libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy only requirements.txt first to leverage Docker cache
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Collect static files (if your Django app uses them)
# If your app doesn't serve static files directly, you might remove this
# Or replace with `python manage.py collectstatic --noinput`
# if you plan to serve them via a web server like Nginx
# For this example, we assume you're collecting them into a volume or external storage.
# If you are serving static files directly from Django for development/small setups, uncomment below:
# RUN python manage.py collectstatic --noinput

# Stage 2: Runner
FROM python:3.11-slim as runner

ENV PYTHONUNBUFFERED 1
ENV PYTHONDONTWRITEBYTECODE 1

WORKDIR /app

# Install runtime system dependencies
RUN apt-get update \
    && apt-get install --no-install-recommends -y \
       libpq5 \
    && rm -rf /var/lib/apt/lists/*

# Copy installed Python packages from builder
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copy the application code (excluding build artifacts if any)
COPY mysite mysite
COPY manage.py .
COPY requirements.txt . # Copy for reference if needed, not to install again

# Expose the port your Django application will run on
EXPOSE 8000

# Run database migrations (optional, depends on your deployment strategy)
# RUN python manage.py migrate --noinput

# Command to run the Django application using Gunicorn (recommended for production)
# Make sure gunicorn is in your requirements.txt
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "mysite.wsgi:application"]

# Alternatively, for development or simple testing (not recommended for production):
# CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
