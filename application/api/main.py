from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pymongo
import pika
from pydantic import BaseModel
from typing import Literal
import os

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
MONGO_DB = os.getenv("MONGO_DB", "mydatabase")
MONGO_COLLECTION = os.getenv("MONGO_COLLECTION", "measurements")

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "localhost")
RABBITMQ_PORT = int(os.getenv("RABBITMQ_PORT", "5672"))

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

myclient = pymongo.MongoClient(MONGO_URI)
mydb = myclient[MONGO_DB]
mycol = mydb[MONGO_COLLECTION]

 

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
    rabbitMQConnection = pika.BlockingConnection(pika.ConnectionParameters(host=RABBITMQ_HOST, port=RABBITMQ_PORT))
    channel = rabbitMQConnection.channel()

    channel.exchange_declare(exchange="iot_exchange", exchange_type="topic", durable=True)
    channel.basic_publish(exchange="iot_exchange", routing_key="sensor.raw", body=data.model_dump_json())

    rabbitMQConnection.close()
    return data

