
from connection import get_connection

connection = get_connection()
channel = connection.channel()

channel.queue_declare(queue="image.jobs", durable=True)

def callback(ch, method, properties, body):
    print("Image Consumer received:", body.decode())

    # Confirm successful processing
    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_consume(
    queue="image.jobs",
    on_message_callback=callback
)

print("Image Consumer is waiting for jobs...")

channel.start_consuming()
