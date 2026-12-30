import json
import os
import pika
from pika.adapters.blocking_connection import BlockingChannel
from pika.spec import Basic, BasicProperties

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "localhost")
RABBITMQ_PORT = int(os.getenv("RABBITMQ_PORT", 5672))

def callback(ch: BlockingChannel, method: Basic.Deliver, properties: BasicProperties, body: bytes):
    data = json.loads(body)
    sensor_type = data.get("type")
    ch.basic_publish(
        exchange="iot_exchange",
        routing_key=f"{sensor_type}.raw",
        body=body
    )
    ch.basic_ack(delivery_tag=method.delivery_tag)

rabbitMQConnection = pika.BlockingConnection(pika.ConnectionParameters(host=RABBITMQ_HOST, port=RABBITMQ_PORT))
channel = rabbitMQConnection.channel()

channel.exchange_declare(exchange="iot_exchange", exchange_type="topic", durable=True)
channel.queue_declare(queue="sensor_raw_queue", durable=True)
channel.queue_bind(exchange="iot_exchange", queue="sensor_raw_queue", routing_key="sensor.*")
channel.basic_consume(queue="sensor_raw_queue", on_message_callback=callback)

channel.start_consuming()
