
import time
from connection import get_connection

connection = get_connection()
channel = connection.channel()

channel.queue_declare(
    queue="prefetch.demo",
    durable=True
)

# Only one unacknowledged message at a time
channel.basic_qos(prefetch_count=3)

def callback(ch, method, properties, body):
    print("Received:", body.decode())

    time.sleep(10)

    print("Finished processing:", body.decode())

    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_consume(
    queue="prefetch.demo",
    on_message_callback=callback,
    auto_ack=False
)

print("Consumer waiting with prefetch_count=3...")
channel.start_consuming()
