
from connection import get_connection

connection = get_connection()
channel = connection.channel()

channel.queue_declare(
    queue="ack.demo",
    durable=True
)

print("ACK demo queue created!")

connection.close()
