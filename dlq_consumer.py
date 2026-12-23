
from connection import get_connection

connection = get_connection()
channel = connection.channel()

channel.queue_declare(
    queue="media.retry",
    durable=True,
    arguments={
        "x-dead-letter-exchange": "media.dlx",
        "x-dead-letter-routing-key": "failed"
    }
)

def callback(ch, method, properties, body):
    print("Received:", body.decode())

    print("Processing failed!")

    # Reject without requeueing.
    # RabbitMQ dead-letters the message.
    ch.basic_nack(
        delivery_tag=method.delivery_tag,
        requeue=False
    )

    print("Message sent to Dead Letter Queue!")

channel.basic_consume(
    queue="media.retry",
    on_message_callback=callback,
    auto_ack=False
)

print("Waiting for media jobs...")
channel.start_consuming()
