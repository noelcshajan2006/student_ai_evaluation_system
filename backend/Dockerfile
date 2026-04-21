# Use Python image
FROM python:3.10

# Set working directory
WORKDIR /app

# Copy files
COPY . .

# Install dependencies
RUN pip install fastapi uvicorn apscheduler pydantic

# Expose port
EXPOSE 9000

# Run app
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "9000"]