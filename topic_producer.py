
import pika
from connection import get_connection

connection = get_connection()
channel = connection.channel()

messages = [
    ("media.image.uploaded", "Image uploaded: photo.png"),
    ("media.image.deleted", "Image deleted: old-photo.png"),
    ("media.video.processed", "Video processed: movie.mp4")
]

for routing_key, message in messages:
    channel.basic_publish(
        exchange="media.topic",
        routing_key=routing_key,
        body=message,
        properties=pika.BasicProperties(delivery_mode=2)
    )

    print("Sent:", routing_key)

connection.close()
