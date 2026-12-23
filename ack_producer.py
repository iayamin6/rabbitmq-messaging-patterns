
import pika
from connection import get_connection

connection = get_connection()
channel = connection.channel()

for i in range(1, 4):
    channel.basic_publish(
        exchange="",
        routing_key="ack.demo",
        body=f"Job {i}",
        properties=pika.BasicProperties(delivery_mode=2)
    )

    print(f"Sent Job {i}")

connection.close()
