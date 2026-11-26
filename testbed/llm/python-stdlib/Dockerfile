# Use a lightweight Python base image for production
FROM python:3.11-slim as build

# Set environment variables for non-interactive operations and Python specifics
ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    POETRY_VIRTUALENVS_CREATE=false \
    PIP_DEFAULT_TIMEOUT=100

# Set the working directory
WORKDIR /app

# Install build dependencies required for some Python packages if necessary
# For many common packages, python:3.11-slim might already have enough or none are needed
# If you encounter build errors later for specific packages (e.g., psycopg2-binary, cryptography),
# you might need to uncomment and adapt the following lines:
# RUN apt-get update && apt-get install -y --no-install-recommends \
#     build-essential \
#     libpq-dev \
#     && rm -rf /var/lib/apt/lists/*

# Copy only requirements.txt first to leverage Docker cache
COPY requirements.txt .

# Install Python dependencies
# Use --no-dev and --production if using poetry, otherwise pip install -r
RUN pip install -r requirements.txt --compile

# Copy the application code
COPY . .

# Ensure the entrypoint script is executable
# If your app.py is directly run, this might not be strictly necessary,
# but it's good practice for any script intended as an entrypoint.
# For this simple case, we'll directly run app.py with python.

# Create a non-root user and switch to it for enhanced security
RUN adduser --system --no-create-home appuser
USER appuser

# Expose the port your application listens on (default for many web apps)
# If your application uses a different port, change this.
EXPOSE 8000

# Command to run the application
# If you're using a web framework like Flask or Django, you might use Gunicorn or Uvicorn here.
# For a simple app.py, directly running with python is fine.
CMD ["python", "app.py"]
