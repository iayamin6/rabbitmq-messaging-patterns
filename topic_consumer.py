
import sys
from connection import get_connection

queue_name = sys.argv[1]

connection = get_connection()
channel = connection.channel()

channel.queue_declare(
    queue=queue_name,
    durable=True
)

def callback(ch, method, properties, body):
    print(
        f"[{queue_name}] Received:",
        method.routing_key,
        "=>",
        body.decode()
    )

    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_consume(
    queue=queue_name,
    on_message_callback=callback
)

print(f"Waiting for messages in {queue_name}...")
channel.start_consuming()
