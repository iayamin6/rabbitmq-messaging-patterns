
from connection import get_connection

connection = get_connection()
channel = connection.channel()

# Create Dead Letter Exchange
channel.exchange_declare(
    exchange="media.dlx",
    exchange_type="direct",
    durable=True
)

# Create Dead Letter Queue
channel.queue_declare(
    queue="media.failed",
    durable=True
)

# Bind DLQ to DLX
channel.queue_bind(
    exchange="media.dlx",
    queue="media.failed",
    routing_key="failed"
)

# Create main queue with dead-letter configuration
channel.queue_declare(
    queue="media.retry",
    durable=True,
    arguments={
        "x-dead-letter-exchange": "media.dlx",
        "x-dead-letter-routing-key": "failed"
    }
)

print("DLX and DLQ configured successfully!")

connection.close()
