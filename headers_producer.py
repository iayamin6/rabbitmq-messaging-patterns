
import pika
from connection import get_connection

connection = get_connection()
channel = connection.channel()

messages = [
    ("png", "Image: photo.png"),
    ("mp4", "Video: movie.mp4"),
    ("png", "Image: logo.png")
]

for file_format, message in messages:
    channel.basic_publish(
        exchange="media.headers",
        routing_key="",
        body=message,
        properties=pika.BasicProperties(
            delivery_mode=2,
            headers={"format": file_format}
        )
    )

    print("Sent:", message)

connection.close()
