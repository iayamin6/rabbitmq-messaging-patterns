
import pika
from connection import get_connection

connection = get_connection()
channel = connection.channel()

channel.basic_publish(
    exchange="media.broadcast",
    routing_key="",
    body="New media uploaded: photo2.png",
    properties=pika.BasicProperties(delivery_mode=2)
)

print("Broadcast message sent!")

connection.close()
