
import pika
from connection import get_connection

connection = get_connection()
channel = connection.channel()

for i in range(1, 7):
    channel.basic_publish(
        exchange="",
        routing_key="prefetch.demo",
        body=f"Processing job {i}",
        properties=pika.BasicProperties(delivery_mode=2)
    )

    print(f"Sent job {i}")

connection.close()
