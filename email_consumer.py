
from connection import get_connection

connection = get_connection()
channel = connection.channel()

channel.queue_declare(
    queue="notifications.email",
    durable=True
)

def callback(ch, method, properties, body):
    print("EMAIL SERVICE received:", body.decode())
    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_consume(
    queue="notifications.email",
    on_message_callback=callback
)

print("Email service waiting...")
channel.start_consuming()
