
from connection import get_connection

connection = get_connection()
channel = connection.channel()

channel.queue_declare(
    queue="prefetch.demo",
    durable=True
)

print("Prefetch demo queue created!")

connection.close()
