from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pymongo
import pika
from pydantic import BaseModel
from typing import Literal

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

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
    rabbitMQConnection = pika.BlockingConnection(pika.ConnectionParameters(host="localhost", port=5672))
    channel = rabbitMQConnection.channel()

    channel.exchange_declare(exchange="iot_exchange", exchange_type="topic", durable=True)
    channel.basic_publish(exchange="iot_exchange", routing_key="sensor.raw", body=data.model_dump_json())

    rabbitMQConnection.close()
    return data

