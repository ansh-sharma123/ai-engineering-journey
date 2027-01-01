
# Base image
FROM python:3.9

# Working directory
WORKDIR /app

# Copy requirements
COPY requirements.txt .

# Install Flask
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Expose port
EXPOSE 5000

# Run application
CMD ["python", "./app.py"]
