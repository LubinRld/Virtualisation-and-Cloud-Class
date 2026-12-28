import json
import pymongo
import pika
from pika.adapters.blocking_connection import BlockingChannel
from pika.spec import Basic, BasicProperties

MIN_TEMP = 10.0
MAX_TEMP = 35.0

myclient = pymongo.MongoClient("mongodb://localhost:27017/")
mydb = myclient["mydatabase"]
mycol = mydb["measurements"]

def callback(ch: BlockingChannel, method: Basic.Deliver, properties: BasicProperties, body: bytes):
    data = json.loads(body)
    value = data["value"]
    is_anomaly = value < MIN_TEMP or value > MAX_TEMP
    data["is_anomaly"] = is_anomaly
    mycol.insert_one(data)
    ch.basic_ack(delivery_tag=method.delivery_tag)

rabbitMQConnection = pika.BlockingConnection(pika.ConnectionParameters(host="localhost", port=5672))
channel = rabbitMQConnection.channel()

channel.exchange_declare(exchange="iot_exchange", exchange_type="topic", durable=True)
channel.queue_declare(queue="temperature_queue", durable=True)
channel.queue_bind(exchange="iot_exchange", queue="temperature_queue", routing_key="temperature.*")
channel.basic_consume(queue="temperature_queue", on_message_callback=callback)

channel.start_consuming()
