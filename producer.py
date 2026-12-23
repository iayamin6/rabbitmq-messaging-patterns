
import pika
from connection import get_connection

connection = get_connection()
channel = connection.channel()

# Publish an image job
channel.basic_publish(
    exchange="media.direct",
    routing_key="image",
    body="Process image: photo1.png",
    properties=pika.BasicProperties(delivery_mode=2)
)

print("Image job sent!")

# Publish a video job
channel.basic_publish(
    exchange="media.direct",
    routing_key="video",
    body="Process video: movie1.mp4",
    properties=pika.BasicProperties(delivery_mode=2)
)

print("Video job sent!")

connection.close()
