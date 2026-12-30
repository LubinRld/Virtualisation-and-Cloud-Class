import json
import os
import pymongo
import pika
from pika.adapters.blocking_connection import BlockingChannel
from pika.spec import Basic, BasicProperties

MIN_AIR_QUAL = float(os.getenv("MIN_AIR_QUAL", 400))
MAX_AIR_QUAL = float(os.getenv("MAX_AIR_QUAL", 1000.0))

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
MONGO_DB = os.getenv("MONGO_DB", "mydatabase")
MONGO_COLLECTION = os.getenv("MONGO_COLLECTION", "measurements")

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "localhost")
RABBITMQ_PORT = int(os.getenv("RABBITMQ_PORT", 5672))

myclient = pymongo.MongoClient(MONGO_URI)
mydb = myclient[MONGO_DB]
mycol = mydb[MONGO_COLLECTION]

def callback(ch: BlockingChannel, method: Basic.Deliver, properties: BasicProperties, body: bytes):
    data = json.loads(body)
    value = data["value"]
    is_anomaly = value < MIN_AIR_QUAL or value > MAX_AIR_QUAL
    data["is_anomaly"] = is_anomaly
    mycol.insert_one(data)
    ch.basic_ack(delivery_tag=method.delivery_tag)

rabbitMQConnection = pika.BlockingConnection(pika.ConnectionParameters(host=RABBITMQ_HOST, port=RABBITMQ_PORT))
channel = rabbitMQConnection.channel()

channel.exchange_declare(exchange="iot_exchange", exchange_type="topic", durable=True)
channel.queue_declare(queue="air_quality_queue", durable=True)
channel.queue_bind(exchange="iot_exchange", queue="air_quality_queue", routing_key="air_quality.*")
channel.basic_consume(queue="air_quality_queue", on_message_callback=callback)

channel.start_consuming()
