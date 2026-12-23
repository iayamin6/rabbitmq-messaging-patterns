
from connection import get_connection

connection = get_connection()
channel = connection.channel()

# Create Topic Exchange
channel.exchange_declare(
    exchange="media.topic",
    exchange_type="topic",
    durable=True
)

# Create queues
channel.queue_declare(
    queue="media.all",
    durable=True
)

channel.queue_declare(
    queue="media.images",
    durable=True
)

# Bind queues using patterns
channel.queue_bind(
    exchange="media.topic",
    queue="media.all",
    routing_key="media.#"
)

channel.queue_bind(
    exchange="media.topic",
    queue="media.images",
    routing_key="media.image.*"
)

print("Topic exchange and queues created!")

connection.close()
