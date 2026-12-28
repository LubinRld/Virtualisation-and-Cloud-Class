from fastapi import FastAPI
import pymongo
from pydantic import BaseModel
from typing import Literal

app = FastAPI()
myclient = pymongo.MongoClient("mongodb://localhost:27017/")
mydb = myclient["mydatabase"]
mycol = mydb["measurements"]

SensorType = Literal["temperature", "humidity", "air_quality"]

class Event(BaseModel):
    sensor_id: str
    type: SensorType
    value: float
    unit: str
    timestamp: str

@app.get("/api/measurements")
def get_measurements():
    return list(mycol.find({}, {"_id":0}).sort("timestamp", -1))

@app.post("/api/events", status_code=202)
def create_events(data: Event):
    return data

