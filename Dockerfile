
# Use an official Python image
FROM python:3.12-slim

# Set working directory inside container
WORKDIR /app

# Copy dependency list
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Make Flask available outside container
EXPOSE 5000

# Start the Flask application
CMD ["python", "app.py"]
