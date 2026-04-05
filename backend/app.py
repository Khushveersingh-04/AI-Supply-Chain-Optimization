from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import pandas as pd
import numpy as np
import os

app = FastAPI(title="Supply Chain API", description="Demand Prediction and Inventory Optimization")

# Try to load model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, '../models/best_model.pkl')
FEATURES_PATH = os.path.join(BASE_DIR, '../models/model_features.pkl')

model = None
features = []

@app.on_event("startup")
def load_model():
    global model, features
    if os.path.exists(MODEL_PATH) and os.path.exists(FEATURES_PATH):
        model = joblib.load(MODEL_PATH)
        features = joblib.load(FEATURES_PATH)
        print("Model loaded successfully")
    else:
        print("Warning: Model files not found. Ensure training is run first.")

class PredictRequest(BaseModel):
    # Dynamic payload mapping directly to user-provided dict
    data: dict

class InventoryRequest(BaseModel):
    current_stock: int
    predicted_demand: float
    lead_time_days: int = 7
    safety_stock: int = 20

@app.post("/predict-demand")
def predict_demand(payload: PredictRequest):
    if not model:
        raise HTTPException(status_code=500, detail="Model is not loaded.")
        
    try:
        # Create DataFrame from input data
        # Fill missing features with 0 to match exactly what the model expects
        input_data = {}
        for feature in features:
            input_data[feature] = payload.data.get(feature, 0.0)
            
        df = pd.DataFrame([input_data])
        prediction = model.predict(df)[0]
        prediction = max(0, float(prediction))
        
        return {"prediction": round(prediction, 2)}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/inventory-suggestion")
def inventory_suggestion(req: InventoryRequest):
    # Formula: Reorder Point = (Average Daily Demand * Lead Time) + Safety Stock
    # For simplicity here, predicted_demand might represent a 7-day or daily forecast.
    # Let's assume predicted_demand is average daily demand.
    
    reorder_point = (req.predicted_demand * req.lead_time_days) + req.safety_stock
    
    status = ""
    if req.current_stock <= req.safety_stock:
        status = "CRITICAL: Restock immediately!"
    elif req.current_stock <= reorder_point:
        status = "Restock soon"
    elif req.current_stock > reorder_point * 1.5:
        status = "Reduce stock / Overstocked"
    else:
        status = "Sufficient inventory"
        
    return {
        "reorder_point": round(reorder_point, 2),
        "safety_stock": req.safety_stock,
        "suggestion": status
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
