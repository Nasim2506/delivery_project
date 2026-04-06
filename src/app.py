from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional  # Импортируем Optional
import pandas as pd
from src.inference import ModelService

app = FastAPI(title="Delivery Prediction API")
service = ModelService()

class DeliveryRequest(BaseModel):
    restaurant_city: str
    hour: int
    is_holiday: int
    month: int
    day_of_week: int
    # Используем Optional[float] = None, чтобы разрешить null
    wind_speed: Optional[float] = None
    base_speed_kmh: float
    is_fast_food: int
    temperature: Optional[float] = None
    items_count: int
    is_express_delivery: int
    traffic_level: Optional[float] = None
    is_rush_hour_custom: int
    precip_mm: Optional[float] = None
    prep_time_avg: int
    distance_km: float
    season: str
    vehicle_type: str

@app.post("/predict")
def predict(request: DeliveryRequest):
    input_df = pd.DataFrame([request.model_dump()])
    prediction = service.predict(input_df)
    return {"delivery_time_minutes": round(float(prediction), 2)}