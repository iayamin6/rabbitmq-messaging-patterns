
from connection import get_connection

connection = get_connection()
channel = connection.channel()

# Create a Fanout Exchange
channel.exchange_declare(
    exchange="media.broadcast",
    exchange_type="fanout",
    durable=True
)

# Create two queues
channel.queue_declare(
    queue="notifications.email",
    durable=True
)

channel.queue_declare(
    queue="notifications.audit",
    durable=True
)

# Bind both queues to the Fanout Exchange
channel.queue_bind(
    exchange="media.broadcast",
    queue="notifications.email"
)

channel.queue_bind(
    exchange="media.broadcast",
    queue="notifications.audit"
)

print("Fanout exchange and queues created!")

connection.close()
