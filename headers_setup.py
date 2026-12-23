
from connection import get_connection

connection = get_connection()
channel = connection.channel()

channel.exchange_declare(
    exchange="media.headers",
    exchange_type="headers",
    durable=True
)

channel.queue_declare(queue="media.png", durable=True)
channel.queue_declare(queue="media.video", durable=True)

# PNG queue: format must be png
channel.queue_bind(
    exchange="media.headers",
    queue="media.png",
    arguments={
        "x-match": "all",
        "format": "png"
    }
)

# Video queue: format must be mp4
channel.queue_bind(
    exchange="media.headers",
    queue="media.video",
    arguments={
        "x-match": "all",
        "format": "mp4"
    }
)

print("Headers exchange and queues created!")

connection.close()
