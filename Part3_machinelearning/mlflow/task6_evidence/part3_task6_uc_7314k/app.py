import json
import logging
import math
from datetime import datetime
from pathlib import Path

import mlflow.sklearn
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, FiniteFloat, Field

logger = logging.getLogger(__name__)
root = Path(__file__).resolve().parent
metadata = json.loads((root / "deployment_metadata.json").read_text(encoding="utf-8"))
features = metadata["feature_contract"]["features"]
weather_fields = [field for field in features if field.startswith("weather_")]
weather_labels = {field[8:] for field in weather_fields}
model = mlflow.sklearn.load_model(str(root / "model"))
app = FastAPI(title="I-94 Traffic Volume Mock API")


class TrafficInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    timestamp: datetime
    temp_c: FiniteFloat
    rain_1h: FiniteFloat = Field(ge=0)
    snow_1h: FiniteFloat = Field(ge=0)
    clouds_all: FiniteFloat = Field(ge=0, le=100)
    weather_main: str
    is_holiday: bool


@app.get("/health")
def health():
    return {"status": "ok", "model":metadata["registered_name"], "version":metadata["version"]}


@app.post("/predict")
def predict(payload: TrafficInput):
    ts = payload.timestamp
    if ts.tzinfo is not None or ts.minute or ts.second or ts.microsecond:
        raise HTTPException(422, "Use a local timestamp on the hour without a UTC offset.")
    if payload.weather_main not in weather_labels:
        raise HTTPException(422, f"Unknown weather_main. Choose from: {', '.join(sorted(weather_labels))}.")

    dow = ts.weekday()
    values = {
        "hour_sin": math.sin(2 * math.pi * ts.hour / 24),
        "hour_cos": math.cos(2 * math.pi * ts.hour / 24),
        "day_of_week_sin": math.sin(2 * math.pi * dow / 7),
        "day_of_week_cos": math.cos(2 * math.pi * dow / 7),
        "is_weekend": int(dow >= 5),
        "is_holiday": int(payload.is_holiday),
        "temp_c": payload.temp_c, "rain_1h": payload.rain_1h,
        "snow_1h": payload.snow_1h, "clouds_all": payload.clouds_all,
    }
    values.update({field: int(field == "weather_" + payload.weather_main) for field in weather_fields})
    frame = pd.DataFrame([values], columns=features)
    forecast = max(0.0, float(model.predict(frame)[0]))
    logger.info("Served %s with model version %s", ts, metadata["version"])
    return {"predicted_vehicles_per_hour": round(forecast, 2),
            "model":metadata["registered_name"], "model_version":metadata["version"],
            "training_run_id": metadata["training_run_id"]}
