# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set the working directory in the container
WORKDIR /app

# Copy the current directory contents into the container at /app
COPY . .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Set environment variables if needed
# ENV ENVIRONMENT=production

# Define environment variables for Gunicorn if applicable
ENV PORT=8000
ENV WORKERS=2

# Expose the port the app runs on
EXPOSE $PORT

# Define the command to run your app
CMD ["gunicorn", "--bind", "0.0.0.0:$PORT", "--workers", "$WORKERS", "app:app"]
