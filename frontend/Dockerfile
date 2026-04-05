FROM python:3.10-slim

WORKDIR /app

# Copy requirements
COPY requirements.txt .

# Install dependencies (only frontend specific + requests for API)
RUN pip install --no-cache-dir streamlit pandas plotly requests

# Copy frontend code and data
COPY frontend/ /app/frontend/
COPY data/ /app/data/

# Streamlit runs on 8501
EXPOSE 8501

CMD ["streamlit", "run", "frontend/app.py", "--server.port=8501", "--server.address=0.0.0.0"]
