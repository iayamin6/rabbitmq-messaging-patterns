
import pika
from connection import get_connection

connection = get_connection()
channel = connection.channel()

channel.basic_publish(
    exchange="",
    routing_key="media.retry",
    body="Corrupted image: broken-photo.png",
    properties=pika.BasicProperties(
        delivery_mode=2
    )
)

print("Media job sent!")

connection.close()
