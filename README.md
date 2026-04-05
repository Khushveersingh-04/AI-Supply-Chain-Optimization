# AI-Powered Supply Chain Demand & Inventory Optimization

An end-to-end supply chain optimization system built with Machine Learning, FastAPI, and Streamlit. This project predicts future product demand based on historical data and provides intelligent inventory restocking recommendations.

## Features
- **Synthetic Data Generation**: Simulates realistic e-commerce/supply chain data spanning multiple years with seasonality and holiday impacts.
- **Machine Learning**: Predicts demand using XGBoost.
- **Inventory Engine**: Calculates Reorder Points based on Lead Times and Safety Stock.
- **Microservices**: Decoupled FastAPI backend and Streamlit frontend.
- **Docker Ready**: Easy orchestration.

## Tech Stack
- **Python Data Ecosystem** (`pandas`, `numpy`, `scikit-learn`, `xgboost`)
- **Backend API**: `FastAPI`, `Uvicorn`
- **Frontend Dashboard**: `Streamlit`, Custom Glassmorphism CSS, `Plotly`
- **Deployment**: `Docker`, `Docker-compose`

## Quick Start (Local Setup without Docker)

1. **Create Virtual Environment & Install Dependencies**
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Generate Data & Train Model**
   ```bash
   python src/data_generator.py
   python src/preprocessing.py
   python src/train.py
   ```

3. **Run Backend**
   ```bash
   uvicorn backend.app:app --reload --port 8000
   ```

4. **Run Frontend**
   (Open a new terminal)
   ```bash
   streamlit run frontend/app.py
   ```

## Quick Start (Docker)

```bash
docker-compose up --build
```
Access the application at: `http://localhost:8501`

## Resume / Portfolio Description
*Developed an AI-powered supply chain demand forecasting system using ML algorithms (Random Forest, XGBoost), achieving accurate sales predictions and optimizing inventory decisions. Built a full-stack solution with a FastAPI backend and interactive Streamlit dashboard for real-time insights.*
