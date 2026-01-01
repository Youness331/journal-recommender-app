# Use Python 3.8 as base image for better compatibility
FROM python:3.8-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy data files first
COPY Articles_clustered.csv .
COPY *.ipynb ./

# Copy requirements
COPY requirements.txt .

# Install packages
RUN pip install --no-cache-dir -r requirements.txt
# Create NLTK data directory and download data
RUN python -m nltk.downloader -d /usr/local/share/nltk_data punkt stopwords wordnet

# Set NLTK data path
ENV NLTK_DATA=/usr/local/share/nltk_data

# Copy model generation script first
COPY generate_models.py .

# Generate models
RUN python generate_models.py

# Copy application code
COPY . .

# Expose port
EXPOSE 5000

# Set Flask environment
ENV FLASK_APP=app.py
ENV FLASK_ENV=production

# Run with gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app", "--workers", "1", "--timeout", "150"]