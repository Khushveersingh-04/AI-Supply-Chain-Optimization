FROM python:3.10-slim

WORKDIR /app

# Install dependencies required for system + ML
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy only requirements first to catch layers
COPY requirements.txt .

# We only need backend requirements in this container
RUN pip install --no-cache-dir fastapi uvicorn pydantic pandas scikit-learn xgboost joblib numpy

# Copy models and backend code
COPY backend/ /app/backend/
COPY models/ /app/models/

# Expose port
EXPOSE 8000

# Command to run
CMD ["uvicorn", "backend.app:app", "--host", "0.0.0.0", "--port", "8000"]
