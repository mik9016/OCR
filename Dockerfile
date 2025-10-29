FROM python:3.10-slim

# Install Tesseract OCR and dependencies
RUN apt-get update && \
  apt-get install -y tesseract-ocr libtesseract-dev && \
  apt-get clean && \
  rm -rf /var/lib/apt/lists/*

# Set work directory
WORKDIR /app

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY main.py .

# Expose port
EXPOSE 5000

# Run the app
CMD ["python", "main.py"]

