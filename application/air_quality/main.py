import json
import pymongo
import pika
from pika.adapters.blocking_connection import BlockingChannel
from pika.spec import Basic, BasicProperties

MIN_AIR_QUAL = 0.0
MAX_AIR_QUAL = 100.0

myclient = pymongo.MongoClient("mongodb://localhost:27017/")
mydb = myclient["mydatabase"]
mycol = mydb["measurements"]

def callback(ch: BlockingChannel, method: Basic.Deliver, properties: BasicProperties, body: bytes):
    data = json.loads(body)
    value = data["value"]
    is_anomaly = value < MIN_AIR_QUAL or value > MAX_AIR_QUAL
    data["is_anomaly"] = is_anomaly
    mycol.insert_one(data)
    ch.basic_ack(delivery_tag=method.delivery_tag)

rabbitMQConnection = pika.BlockingConnection(pika.ConnectionParameters(host="localhost", port=5672))
channel = rabbitMQConnection.channel()

channel.exchange_declare(exchange="iot_exchange", exchange_type="topic", durable=True)
channel.queue_declare(queue="air_quality_queue", durable=True)
channel.queue_bind(exchange="iot_exchange", queue="air_quality_queue", routing_key="air_quality.*")
channel.basic_consume(queue="air_quality_queue", on_message_callback=callback)

channel.start_consuming()
