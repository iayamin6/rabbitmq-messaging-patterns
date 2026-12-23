
from connection import get_connection

connection = get_connection()
channel = connection.channel()

# Create a durable Direct Exchange
channel.exchange_declare(
    exchange="media.direct",
    exchange_type="direct",
    durable=True
)

# Create two durable queues
channel.queue_declare(queue="image.jobs", durable=True)
channel.queue_declare(queue="video.jobs", durable=True)

# Connect queues to the exchange using routing keys
channel.queue_bind(
    exchange="media.direct",
    queue="image.jobs",
    routing_key="image"
)

channel.queue_bind(
    exchange="media.direct",
    queue="video.jobs",
    routing_key="video"
)

print("Exchange and queues created successfully!")

connection.close()
