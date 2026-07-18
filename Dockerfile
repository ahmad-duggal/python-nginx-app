FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV FLASK_ENV=production
ENV PORT=8000

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Install python dependencies
COPY requirements.txt .
RUN pip install --upgrade pip \
    && pip install -r requirements.txt

# Copy application files
COPY . .

# Create logs directory
RUN mkdir -p logs && touch logs/.keep

# Expose port
EXPOSE 8000

# Run Gunicorn
CMD ["gunicorn", "--config", "gunicorn.conf.py", "app:app"]
