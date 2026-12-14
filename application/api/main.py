from fastapi import FastAPI
from pydantic import BaseModel
from typing import Literal

app = FastAPI()

type SensorType = Literal["temperature", "humidity", "air_qualtity"]

class Event(BaseModel):
    sensor_id: str
    type: SensorType
    value: float
    unit: str
    timestamp: str

@app.get("/api/measurements")
def get_measurements():
    return {"measurements" : "They are coming"}

@app.post("/api/events", status_code=202)
def create_events(data: Event):
    return data

